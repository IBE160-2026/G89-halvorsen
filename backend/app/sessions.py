"""The sole process-local session authority. No history, persistence or client clock.

All transitions use one lock. Ending/expiry invalidates before cancellation; a
workspace continues to occupy capacity while any owned attempt task is unreleased.
Only explicit client contacts renew the sliding lease. Work completion never does.
"""
import asyncio
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
import math
from hashlib import sha256
import secrets
import time
from pathlib import Path

from backend.app.pdf_ipc import PdfFailure, PdfRequest, PdfResult, LIFETIME_SECONDS, parse_result, encode
from backend.app.source_policy import assess_source, SourceScope
from backend.app.pdf_jobs import extract_pdf, finish_cleanup
from backend.app.pdf_scratch import PdfScratch, copy_input
from backend.app.preparation import UploadRejected, content_length, receive_pdf
from backend.app.contracts import (PreparationRegistration, PreparationRegistered, PreparationStatus, PreparationFailure, GenerationIntent)

from backend.app.contracts import (
    AcceptedSummary, AttemptState, CreateSessionRequest, Lease, SessionActive,
    SessionCreated, SessionEnded, SessionFailure, SessionRenewed, SessionView,
    SummaryStarted, AcceptedQuiz, QuizAttemptState, QuizStarted, AcceptedFlashcards, FlashcardAttemptState, FlashcardStarted,
)
from backend.app.demo_assets import DemoDocument, load_candidate, load_document
from backend.app.summary_validation import accept_summary
from backend.app.quiz_validation import accept_quiz, QuizRejected
from backend.app.quiz_assets import load_quiz_candidate, QuizAssetUnavailable
from backend.app.demo_assets import AssetRejected
from backend.app.flashcard_assets import load_flashcard_candidate, FlashcardAssetUnavailable
from backend.app.flashcard_validation import accept_flashcards, FlashcardRejected

LEASE_SECONDS = 30 * 60
SWEEP_SECONDS = 30
RELEASE_TARGET_SECONDS = 5
CAPACITY = 2
MAX_OWNED_ATTEMPTS = 2
PDF_REGISTRATION_SECONDS = 30


async def saved_candidate(language: str, detail: str, *, document: DemoDocument):
    # This bounded local read has no executor/thread that could outlive its task.
    await asyncio.sleep(0)
    return load_candidate(language, detail, document=document)


@dataclass
class _Preparation:
    request: PdfRequest
    state: str = "registered"
    started: bool = False
    registered_at: float = 0
    expiry: asyncio.Task | None = None
    registration: PreparationRegistration | None = None
    candidate: PdfResult | None = None
    received_bytes: int = 0
    code: str | None = None
    completed: bool = False
    owner_task: asyncio.Task | None = None
    scope: SourceScope | None = None
    pending_scope: SourceScope | None = None
    transport_released: bool = False
    deadline: float | None = None


@dataclass
class _Workspace:
    document_instance: str
    language: str
    detail: str
    last_contact: float
    document: DemoDocument | None
    active: bool = True
    attempt: AttemptState | None = None
    summary: AcceptedSummary | None = None
    quiz_attempt: QuizAttemptState | None = None
    quiz: AcceptedQuiz | None = None
    flashcard_attempt: FlashcardAttemptState | None = None
    flashcards: AcceptedFlashcards | None = None
    preparation: _Preparation | None = None
    tasks: dict[str, asyncio.Task] = field(default_factory=dict)
    study_plan: tuple | None = field(default=None, repr=False)
    generation_intents: dict = field(default_factory=dict)
    generation_runs: dict = field(default_factory=dict)
    pending_generation: dict = field(default_factory=dict, repr=False)


class SessionStore:
    def __init__(self, *, clock: Callable[[], float] = time.monotonic,
                 document_loader: Callable[[], DemoDocument] = load_document,
                 candidate_loader: Callable[[str, str], Awaitable[object]] | None = None,
                 quiz_candidate_loader: Callable[[str, str], Awaitable[object]] | None = None,
                 flashcard_candidate_loader: Callable[[str, str], Awaitable[object]] | None = None,
                 pdf_scratch: Path | None = None, generation_service=None):
        self._generation_service = generation_service
        self._clock = clock
        self._document_loader = document_loader
        self._candidate_loader = candidate_loader
        self._quiz_candidate_loader = quiz_candidate_loader
        self._flashcard_candidate_loader = flashcard_candidate_loader
        self._lock = asyncio.Lock()
        self._workspaces: dict[str, _Workspace] = {}
        self._changed = asyncio.Event()
        self._maintenance: asyncio.Task | None = None
        self._closing = False
        self._heavy: PdfRequest | None = None
        self._pdf_scratch = PdfScratch(pdf_scratch)
        self._pdf_pending: dict[PdfRequest, Path] = {}

    def startup_capability(self):
        # Explicit composition only. Never inspect environment, keys or accounting.
        return {"startup": "own-pdf" if self._generation_service is not None else "saved"}

    async def start(self):
        if self._maintenance is None and not self._closing:
            self._pdf_scratch.start()
            self._maintenance = asyncio.create_task(self._maintain())

    async def _maintain(self):
        while True:
            try:
                await asyncio.wait_for(self._changed.wait(), timeout=SWEEP_SECONDS)
            except TimeoutError:
                pass
            self._changed.clear()
            await self.sweep()

    def _invalidate(self, workspace: _Workspace):
        workspace.active = False  # first: no completion can publish after this point
        workspace.pending_generation.clear()
        workspace.study_plan = None
        if workspace.preparation:
            workspace.preparation.candidate = None
            workspace.preparation.scope = workspace.preparation.pending_scope = None
            workspace.preparation.state = "invalidated"
            if workspace.preparation.expiry:
                workspace.preparation.expiry.cancel()
            if (workspace.preparation.request == self._heavy and self._heavy not in self._pdf_pending
                    and not workspace.tasks.get(self._heavy.attempt)):
                self._heavy = None
        for task in workspace.tasks.values():
            if not task.done() and not task.cancelling():
                task.cancel()
        workspace.flashcards = None
        workspace.flashcard_attempt = None
        workspace.quiz = None
        workspace.quiz_attempt = None
        workspace.summary = None
        workspace.document = None
        workspace.attempt = None

    def _reap(self):
        for handle, workspace in list(self._workspaces.items()):
            workspace.tasks = {key: task for key, task in workspace.tasks.items() if not task.done()}
            pending = any(request.session == handle for request in self._pdf_pending)
            if not workspace.active and not workspace.tasks and not pending:
                del self._workspaces[handle]

    def _live(self, handle: str | None, *, renew: bool = False) -> _Workspace | None:
        workspace = self._workspaces.get(handle) if handle is not None else None
        if workspace is None or not workspace.active or self._closing:
            return None
        now = self._clock()
        if workspace.study_plan is not None:
            # Keep saved paths independent of preflight/accounting imports. Only
            # primitive slot expiry metadata is needed for observed cleanup.
            try:
                slot = workspace.study_plan
                deadline, valid_until = slot[1].deadline, slot[5]
                if (type(slot) is not tuple or len(slot) != 6
                        or any(type(t) not in (int, float) or not math.isfinite(t)
                               for t in (deadline, valid_until))
                        or now >= min(deadline, valid_until)):
                    workspace.study_plan = None
            except (AttributeError, IndexError, TypeError, ValueError, OverflowError):
                workspace.study_plan = None
        if now >= workspace.last_contact + LEASE_SECONDS:
            self._invalidate(workspace)
            self._changed.set()
            return None
        if renew:
            workspace.last_contact = now
        return workspace

    def _lease(self, workspace: _Workspace) -> Lease:
        remaining = max(0, min(1800000, math.floor((workspace.last_contact + LEASE_SECONDS - self._clock()) * 1000)))
        return Lease(remainingMs=remaining)

    def _view(self, workspace: _Workspace) -> SessionView:
        return SessionView(
            documentId=("strategisk-ledelse-v2" if workspace.document else "own-pdf-" + sha256(workspace.preparation.scope.original.session.encode("ascii")).hexdigest()),
            generationIntents=workspace.generation_intents, documentInstanceId=workspace.document_instance,
            language=workspace.language, detail=workspace.detail, acknowledged=True,
            lease=self._lease(workspace),
            attempt=workspace.attempt.model_copy(deep=True) if workspace.attempt else None,
            summary=workspace.summary.model_copy(deep=True) if workspace.summary else None,
            quizAttempt=workspace.quiz_attempt.model_copy(deep=True) if workspace.quiz_attempt else None,
            quiz=workspace.quiz.model_copy(deep=True) if workspace.quiz else None,
            flashcardAttempt=workspace.flashcard_attempt.model_copy(deep=True) if workspace.flashcard_attempt else None,
            flashcards=workspace.flashcards.model_copy(deep=True) if workspace.flashcards else None,
        )

    def _startup_orphans(self):
        # Verified leftovers still own raw resources until actual deletion. A
        # current pending directory already counts through its workspace/slot.
        return self._pdf_scratch.orphans.difference(self._pdf_pending.values())

    def _heavy_blocked(self):
        return self._heavy is not None or bool(self._startup_orphans())

    async def create(self, request: CreateSessionRequest):
        # Revalidate even internal DTO callers: frozen models can contain mutable data.
        try:
            request = CreateSessionRequest.model_validate(request.model_dump())
        except (ValueError, AttributeError):
            return SessionFailure(code="invalid-request")
        async with self._lock:
            self._expire_all()
            self._reap()
            if self._closing:
                return SessionFailure(code="unavailable")
            if len(self._workspaces) + len(self._startup_orphans()) >= CAPACITY:
                return SessionFailure(code="capacity")
            try:
                document = self._document_loader()
                # Own both nested model trees; the injected adapter cannot retain authority.
                document = DemoDocument(document.manifest.model_copy(deep=True), document.snapshot.model_copy(deep=True))
            except Exception:
                return SessionFailure(code="saved-unavailable")
            handle = secrets.token_urlsafe(32)
            workspace = _Workspace(secrets.token_urlsafe(32), request.language, request.detail,
                                   self._clock(), document)
            self._workspaces[handle] = workspace
            return SessionCreated(sessionHandle=handle, session=self._view(workspace))

    async def read(self, handle: str | None):
        async with self._lock:
            workspace = self._live(handle, renew=True)
            if workspace and workspace.document is None and workspace.preparation and workspace.preparation.state == "source-ready":
                for function in ("summary", "quiz", "flashcards"):
                    workspace.generation_intents.setdefault(function, secrets.token_urlsafe(32))
            return SessionActive(session=self._view(workspace)) if workspace and (workspace.document is not None or (workspace.preparation and workspace.preparation.state == "source-ready")) else SessionFailure(code="unavailable")

    async def heartbeat(self, handle: str | None):
        async with self._lock:
            workspace = self._live(handle, renew=True)
            return SessionRenewed(lease=self._lease(workspace)) if workspace else SessionFailure(code="unavailable")

    async def end(self, handle: str | None):
        async with self._lock:
            workspace = self._workspaces.get(handle) if handle else None
            if workspace:
                self._invalidate(workspace)
            self._reap()
            self._changed.set()
            # Unknown, ended and expired handles share the same idempotent safe result.
            return SessionEnded()

    async def register_pdf(self, handle: str | None = None, *, registration=None) -> PdfRequest:
        """Internal preparation admission; no HTTP/student action or SourceReady.

        A caller can hand this same reservation to run_pdf after a future upload.
        Registered work counts against workspace and shared heavy capacity now.
        """
        async with self._lock:
            self._expire_all()
            self._reap()
            if self._closing:
                raise PdfFailure("unavailable")
            if self._heavy_blocked() or any(w.tasks for w in self._workspaces.values()):
                raise PdfFailure("busy")
            workspace = self._live(handle) if handle is not None else None
            if handle is not None and workspace is None:
                raise PdfFailure("unavailable")
            if workspace is None:
                if len(self._workspaces) + len(self._startup_orphans()) >= CAPACITY:
                    raise PdfFailure("capacity")
                handle = secrets.token_urlsafe(32)
                workspace = _Workspace(secrets.token_urlsafe(32), registration.language if registration else "nb",
                                       registration.detail if registration else "brief", self._clock(), None)
                self._workspaces[handle] = workspace
            elif workspace.preparation and workspace.preparation.state in ("registered", "uploading", "running", "assessing"):
                raise PdfFailure("busy")
            if registration is not None and (workspace.document is not None or
                    (workspace.preparation and (workspace.preparation.registration != registration or
                                               workspace.preparation.completed))):
                raise PdfFailure("unavailable")
            request = PdfRequest(handle, secrets.token_urlsafe(32))
            workspace.study_plan = None
            workspace.preparation = _Preparation(request, registered_at=self._clock(), registration=registration)
            workspace.preparation.expiry = asyncio.create_task(self._expire_pdf_registration(request))
            self._heavy = request
            workspace.last_contact = self._clock()
            return request

    async def _expire_pdf_registration(self, request):
        await asyncio.sleep(PDF_REGISTRATION_SECONDS)
        async with self._lock:
            workspace = self._workspaces.get(request.session)
            if (workspace and workspace.preparation and workspace.preparation.request == request
                    and workspace.preparation.state in ("registered", "uploading")):
                preparation = workspace.preparation
                unused_protocol_workspace = preparation.registration is not None and preparation.state == "registered"
                preparation.state, preparation.code = "invalidated", "timeout"
                task = workspace.tasks.get(request.attempt)
                if task and not task.done():
                    task.cancel()
                elif self._heavy == request and request not in self._pdf_pending:
                    self._heavy = None
                if unused_protocol_workspace:
                    self._invalidate(workspace)
                self._changed.set()

    async def run_pdf(self, request: PdfRequest, source: Path) -> PdfResult:
        """Trusted harness/upload handoff of an original path, never an HTTP path.

        The bounded owned copy and child belong to the registered task. Awaiting
        caller cancellation cannot detach it or free its reservation prematurely.
        """
        async with self._lock:
            workspace = self._live(request.session)
            preparation = workspace.preparation if workspace else None
            if (not preparation or preparation.request != request or self._heavy != request
                    or preparation.state != "registered"):
                raise PdfFailure("unavailable")
            if self._clock() >= preparation.registered_at + PDF_REGISTRATION_SECONDS:
                preparation.state = "invalidated"
                preparation.expiry.cancel()
                self._heavy = None
                raise PdfFailure("unavailable")
            preparation.expiry.cancel()
            preparation.state = "running"
            task = asyncio.create_task(self._run_pdf_owned(request, source))
            workspace.tasks[request.attempt] = task
            preparation.owner_task = task
            task.add_done_callback(lambda done: asyncio.create_task(self._pdf_done(request, preparation, done)))
        try:
            return await asyncio.shield(task)
        except asyncio.CancelledError:
            await finish_cleanup(self._cancel_and_join_pdf(request, task))
            raise

    async def _cancel_and_join_pdf(self, request, task):
        await self.cancel_pdf(request)
        await asyncio.gather(task, return_exceptions=True)

    async def cancel_pdf(self, request: PdfRequest):
        async with self._lock:
            workspace = self._workspaces.get(request.session)
            if not workspace or not workspace.preparation or workspace.preparation.request != request:
                return
            workspace.study_plan = None
            workspace.pending_generation.clear()
            for _, generation_attempt in workspace.generation_runs.values():
                generation_task = workspace.tasks.get(generation_attempt)
                if generation_task and not generation_task.done():
                    generation_task.cancel()
            workspace.preparation.candidate = None
            workspace.preparation.scope = workspace.preparation.pending_scope = None
            workspace.preparation.code = "cancelled"
            workspace.preparation.state = "invalidated"  # before task cancellation
            if workspace.preparation.expiry:
                workspace.preparation.expiry.cancel()
            task = workspace.tasks.get(request.attempt)
            if task and not task.done():
                if not task.cancelling():
                    task.cancel()
            elif self._heavy == request and request not in self._pdf_pending:
                self._heavy = None

    async def _pdf_done(self, request, preparation, task):
        async with self._lock:
            # A task cancelled before its first instruction never owned resources.
            if not preparation.started and self._heavy == request:
                self._heavy = None
            workspace = self._workspaces.get(request.session)
            if (workspace and workspace.preparation is preparation
                    and preparation.owner_task is task and task.cancelled()):
                preparation.candidate = None
                preparation.state = "invalidated"
                preparation.code = preparation.code or "cancelled"
                if preparation.expiry:
                    preparation.expiry.cancel()
            if (workspace and workspace.preparation is preparation and preparation.owner_task is task
                    and preparation.pending_scope is not None):
                # The owner returned without a result copy. Child/IPC/raw/request
                # cleanup and all identity/lease/settings checks precede publication.
                live = self._live(request.session)
                registration = preparation.registration
                if (live is workspace and preparation.state == "assessing"
                        and request not in self._pdf_pending and self._heavy == request
                        and preparation.transport_released and registration is not None
                        and (workspace.language, workspace.detail) == (registration.language, registration.detail)
                        and self._clock() < preparation.deadline):
                    preparation.scope = preparation.pending_scope
                    preparation.state = "source-ready"
                    preparation.completed = True
                else:
                    preparation.state = "invalidated"
                    preparation.code = ("timeout" if preparation.deadline is not None
                                        and self._clock() >= preparation.deadline else "unavailable")
                preparation.pending_scope = None
            if preparation.owner_task is task:
                preparation.owner_task = None
                if request not in self._pdf_pending and self._heavy == request:
                    self._heavy = None
            if (workspace and request not in self._pdf_pending
                    and workspace.tasks.get(request.attempt) is task):
                workspace.tasks.pop(request.attempt, None)
            self._changed.set()

    async def _invalidate_pdf(self, request):
        async with self._lock:
            workspace = self._workspaces.get(request.session)
            if workspace and workspace.preparation and workspace.preparation.request == request:
                workspace.study_plan = None
                workspace.preparation.candidate = None
                workspace.preparation.scope = workspace.preparation.pending_scope = None
                workspace.preparation.state = "invalidated"
                workspace.preparation.code = workspace.preparation.code or "worker"

    async def _run_pdf_owned(self, request, source):
        try:
            return await self._run_pdf_owned_inner(request, source)
        except BaseException as error:
            cancelled = isinstance(error, asyncio.CancelledError)
            code = error.code if isinstance(error, PdfFailure) else "worker"
        finally:
            source = None
        # Do not attach the underlying copy/parser/cleanup traceback to the
        # task result: its frames may contain abandoned source data.
        if cancelled:
            raise asyncio.CancelledError()
        raise PdfFailure(code)

    async def _run_pdf_owned_inner(self, request, source, owned_directory=None):
        directory, result = owned_directory, None
        self._workspaces[request.session].preparation.started = True
        try:
            if directory is None:
                directory = self._pdf_scratch.allocate()
                self._pdf_pending[request] = directory
                self._pdf_scratch.write_owner(directory)
                await copy_input(source, directory)
            # Dropping the private original path before parser launch avoids child exposure.
            source = None
            preparation = self._workspaces[request.session].preparation
            preparation.deadline = self._clock() + LIFETIME_SECONDS
            result = await extract_pdf(directory, request, invalidate=lambda: self._invalidate_pdf(request))
            if owned_directory is not None:
                # Recheck complete current identity at the policy boundary too.
                result = parse_result(encode(result.payload()), request)
                async with self._lock:
                    workspace = self._live(request.session)
                    if (not workspace or workspace.preparation is not preparation
                            or preparation.state != "running" or self._heavy != request):
                        raise PdfFailure("unavailable")
                    preparation.state = "assessing"
                async with asyncio.timeout(max(0, preparation.deadline - self._clock())):
                    outcome = await assess_source(result)
                if outcome.scope is None:
                    raise PdfFailure(outcome.code)
                preparation.pending_scope = outcome.scope
                outcome = None
        except BaseException as error:
            await self._invalidate_pdf(request)
            if isinstance(error, TimeoutError):
                raise PdfFailure("timeout") from None
            if isinstance(error, (PdfFailure, asyncio.CancelledError)):
                raise
            raise PdfFailure("worker") from None
        finally:
            source = None
            # Supervisor has stopped/reaped/released every pipe before scratch/slot release.
            if directory is not None:
                try:
                    self._pdf_scratch.release(directory)
                    del self._pdf_pending[request]
                except OSError:
                    await self._invalidate_pdf(request)
                    self._changed.set()
                    raise PdfFailure("cleanup") from None
            async with self._lock:
                if self._heavy == request and owned_directory is None:
                    self._heavy = None
        async with self._lock:
            workspace = self._live(request.session)
            if (not workspace or not workspace.preparation or workspace.preparation.request != request
                    or workspace.preparation.state != ("assessing" if owned_directory is not None else "running")):
                result = None
                raise PdfFailure("unavailable")
            if owned_directory is None:
                workspace.preparation.state = "complete"
                workspace.preparation.completed = True
            # Original-page map only. No accepted-source state, demo mutation or AI call.
            return result

    def _study_source(self, handle, attempt):
        """Lock-held current-upload acknowledgement and immutable scope check."""
        workspace = self._live(handle)  # local work never renews the lease
        preparation = workspace.preparation if workspace else None
        if not preparation or preparation.request.attempt != attempt:
            return None  # stale callers cannot discard current owned work
        if (preparation.state != "source-ready" or not preparation.completed
                or preparation.scope is None or preparation.registration is None
                or preparation.registration.acknowledged is not True
                or preparation.scope.original.session != handle
                or preparation.scope.original.attempt != attempt
                or (workspace.language, workspace.detail) !=
                   (preparation.registration.language, preparation.registration.detail)):
            if workspace:
                workspace.study_plan = None
            return None
        return workspace

    async def prepare_study_request(self, handle, attempt, function, configuration=None,
                                    evidence=None, *, admitted_at, deadline, generation_attempt=None):
        """Internal local-only owner operation. No HTTP route or generation admission.

        The later generation owner supplies its original admission/deadline. The
        opaque ticket has no request content and can only recheck this owner slot.
        """
        from dataclasses import asdict
        from backend.app.preflight import Configuration, Outcome, build, check, canonical, digest, valid_evidence
        async with self._lock:
            workspace = self._study_source(handle, attempt)
            if workspace is None:
                return Outcome("stale")
            workspace.study_plan = None  # supersede even when this check fails
            configuration = configuration if configuration is not None else Configuration()
            preparation = workspace.preparation
            try:
                plan = build(preparation.scope, function, workspace.language, workspace.detail,
                             configuration, admitted_at=admitted_at, deadline=deadline, generation_attempt=generation_attempt)
                if not valid_evidence(evidence):
                    return Outcome("setup-required")
                evidence_hash = digest(canonical(asdict(evidence)))
                acknowledgement = preparation.registration.model_dump_json()
                result = check(plan, configuration, evidence, now=self._clock())
                if result.code != "eligible":
                    return result
                # Expensive construction, validation, serialization and hashing
                # precede the final current-owner and time sample.
                if (self._study_source(handle, attempt) is not workspace
                        or workspace.preparation is not preparation or workspace.study_plan is not None):
                    return Outcome("stale")
                now = self._clock()
                if now >= workspace.last_contact + LEASE_SECONDS:
                    self._invalidate(workspace)
                    return Outcome("stale")
                if not plan.admitted_at <= now < min(plan.deadline, evidence.valid_until):
                    return Outcome("stale")
                ticket = object()
                workspace.study_plan = (ticket, plan, evidence_hash, preparation.scope,
                                        acknowledgement, evidence.valid_until)
                return Outcome("eligible", ticket=ticket, bound=result.bound, synthetic=result.synthetic)
            except (ValueError, TypeError, AttributeError, OverflowError, PdfFailure, RecursionError):
                return Outcome("setup-required")

    async def recheck_study_request(self, handle, attempt, ticket, configuration, evidence):
        """Necessary later-owner recheck; still grants no transfer or reservation.

        Later transport must hold the shared admission lock and atomically reserve
        numeric funds immediately before sending the exact retained body. No such
        transport or accounting operation is implemented here.
        """
        from dataclasses import asdict
        from backend.app.preflight import Outcome, build, check, canonical, digest, valid_evidence
        async with self._lock:
            workspace = self._study_source(handle, attempt)
            if workspace is None or workspace.study_plan is None:
                return Outcome("stale")
            owned_slot = workspace.study_plan
            owned_ticket, plan, evidence_hash, scope, acknowledgement, valid_until = owned_slot
            if ticket is not owned_ticket:
                return Outcome("stale")
            try:
                if (not valid_evidence(evidence) or scope is not workspace.preparation.scope
                        or acknowledgement != workspace.preparation.registration.model_dump_json()
                        or evidence_hash != digest(canonical(asdict(evidence)))
                        or plan != build(scope, plan.function, workspace.language, workspace.detail,
                                         configuration, admitted_at=plan.admitted_at, deadline=plan.deadline, generation_attempt=plan.generation_attempt)):
                    if workspace.study_plan is owned_slot:
                        workspace.study_plan = None
                    return Outcome("stale")
                result = check(plan, configuration, evidence, now=self._clock())
                if self._study_source(handle, attempt) is not workspace:
                    return Outcome("stale")
                now = self._clock()
                if now >= workspace.last_contact + LEASE_SECONDS:
                    self._invalidate(workspace)
                    return Outcome("stale")
                if (workspace.study_plan is not owned_slot
                        or not plan.admitted_at <= now < min(plan.deadline, evidence.valid_until)):
                    if workspace.study_plan is owned_slot:
                        workspace.study_plan = None
                    return Outcome("stale")
                if result.code != "eligible":
                    workspace.study_plan = None
                return result
            except (ValueError, TypeError, AttributeError, OverflowError, PdfFailure, RecursionError):
                if workspace.study_plan is owned_slot:
                    workspace.study_plan = None
                return Outcome("stale")

    async def invalidate_study_requests(self):
        """Called by the server configuration owner before applying revisions."""
        async with self._lock:
            for workspace in self._workspaces.values():
                workspace.study_plan = None
                workspace.pending_generation.clear()
                for _, attempt in workspace.generation_runs.values():
                    task = workspace.tasks.get(attempt)
                    if task and not task.done():
                        task.cancel()

    async def register_preparation(self, registration, handle=None):
        try:
            registration = PreparationRegistration.model_validate(registration.model_dump())
            request = await self.register_pdf(handle, registration=registration)
        except (ValueError, AttributeError):
            return PreparationFailure(code="invalid-request")
        except PdfFailure as error:
            return PreparationFailure(code=error.code)
        async with self._lock:
            workspace = self._live(request.session)
            if not workspace or not workspace.preparation or workspace.preparation.request != request:
                return PreparationFailure(code="unavailable")
            preparation = workspace.preparation
            return PreparationRegistered(sessionHandle=request.session, attemptId=request.attempt,
                documentInstanceId=workspace.document_instance, lease=self._lease(workspace),
                uploadRemainingMs=max(0, min(30000, int((preparation.registered_at + PDF_REGISTRATION_SECONDS - self._clock()) * 1000))))

    def _preparation_status(self, workspace):
        preparation = workspace.preparation
        phase = {"registered": "registered", "uploading": "checking", "running": "extracting",
                 "assessing": "assessing", "source-ready": "source-ready", "complete": "complete", "invalidated": "cancelled" if preparation.code == "cancelled" else "failed"}[preparation.state]
        return PreparationStatus(attemptId=preparation.request.attempt, phase=phase,
            receivedBytes=preparation.received_bytes,
            pageCount=len(preparation.scope.pages) if preparation.scope else len(preparation.candidate.pages) if preparation.candidate else None,
            notices=[{"code": n.code, "pages": list(n.pages), "text": n.text} for n in preparation.scope.notices] if preparation.scope else [],
            recovery=({
                "insufficient-text": "The remaining text contains no usable ordinary source material. ",
                "unreliable-text": "An unreliable text problem could not be safely isolated. ",
                "retained-limit": "The retained text exceeds the 100,000 character limit. ",
                "timeout": "Source preparation exceeded its time limit. ",
            }.get(preparation.code, "") + "Try again manually, or choose another PDF through New session.") if phase == "failed" else None,
            code=preparation.code if phase in ("failed", "cancelled") else None,
            lease=self._lease(workspace))

    async def preparation_status(self, handle, attempt, *, cancel=False):
        async with self._lock:
            workspace = self._live(handle)
            if not workspace or not workspace.preparation or workspace.preparation.request.attempt != attempt:
                return PreparationFailure(code="unavailable")
            preparation = workspace.preparation
            # Check upload expiry before accepting contact/renewing a session.
            if (preparation.state in ("registered", "uploading") and
                    self._clock() >= preparation.registered_at + PDF_REGISTRATION_SECONDS):
                unused_protocol_workspace = preparation.registration is not None and preparation.state == "registered"
                preparation.state, preparation.code = "invalidated", "timeout"
                task = workspace.tasks.get(attempt)
                if task and not task.done():
                    task.cancel()
                elif self._heavy == preparation.request and preparation.request not in self._pdf_pending:
                    self._heavy = None
                if unused_protocol_workspace:
                    self._invalidate(workspace)
                    self._changed.set()
                    return PreparationFailure(code="unavailable")
            workspace.last_contact = self._clock()
            request = preparation.request
        if cancel:
            await self.cancel_pdf(request)
        async with self._lock:
            workspace = self._live(handle)
            if not workspace or not workspace.preparation or workspace.preparation.request != request:
                return PreparationFailure(code="unavailable")
            return self._preparation_status(workspace)

    async def upload_preparation(self, handle, attempt, headers, receive):
        # Validate ownership/current identity before reading even one body frame.
        async with self._lock:
            workspace = self._live(handle)
            preparation = workspace.preparation if workspace else None
            if (not preparation or not preparation.registration or preparation.request.attempt != attempt
                    or preparation.state != "registered" or self._heavy != preparation.request):
                return PreparationFailure(code="unavailable")
            if self._clock() >= preparation.registered_at + PDF_REGISTRATION_SECONDS:
                preparation.state, preparation.code = "invalidated", "timeout"
                preparation.expiry.cancel()
                self._heavy = None
                self._invalidate(workspace)
                self._changed.set()
                return PreparationFailure(code="timeout")
            try:
                length = content_length(headers)
            except UploadRejected as error:
                preparation.state, preparation.code = "invalidated", error.code
                preparation.expiry.cancel()
                self._heavy = None
                return PreparationFailure(code=error.code)
            request = preparation.request
            preparation.state = "uploading"
            task = asyncio.create_task(self._receive_preparation(request, preparation, length, receive))
            workspace.tasks[attempt] = task
            preparation.owner_task = task
            task.add_done_callback(lambda done: asyncio.create_task(self._pdf_done(request, preparation, done)))
        try:
            return await asyncio.shield(task)
        except asyncio.CancelledError:
            # A fully owned body has already transferred to the independent parent.
            await finish_cleanup(self._cancel_upload_if_incomplete(request, preparation, task))
            raise
        finally:
            receive = None

    async def _cancel_upload_if_incomplete(self, request, preparation, task):
        async with self._lock:
            workspace = self._workspaces.get(request.session)
            incomplete = (workspace is not None and workspace.preparation is preparation
                          and preparation.state == "uploading" and preparation.owner_task is task)
            if incomplete:
                # The conditional check and invalidation share the handoff lock.
                preparation.candidate = None
                preparation.code = "cancelled"
                preparation.state = "invalidated"
                preparation.expiry.cancel()
                if not task.done() and not task.cancelling():
                    task.cancel()
        if incomplete:
            await asyncio.gather(task, return_exceptions=True)

    async def _release_upload(self, request, directory):
        if directory is not None:
            try:
                self._pdf_scratch.release(directory)
                self._pdf_pending.pop(request, None)
            except OSError:
                self._changed.set()
                return False
        async with self._lock:
            if self._heavy == request:
                self._heavy = None
        return True

    async def _receive_preparation(self, request, preparation, length, receive):
        directory, transferred, code = None, False, None
        preparation.started = True
        try:
            directory = self._pdf_scratch.allocate()
            self._pdf_pending[request] = directory
            self._pdf_scratch.write_owner(directory)
            remaining = preparation.registered_at + PDF_REGISTRATION_SECONDS - self._clock()
            async with asyncio.timeout(max(0, remaining)):
                with (directory / "input.pdf").open("xb") as output:
                    await receive_pdf(receive, output, expected_length=length,
                        expected_digest=preparation.registration.source_sha256,
                        progress=lambda total: setattr(preparation, "received_bytes", total))
            async with self._lock:
                workspace = self._live(request.session)
                if (not workspace or workspace.preparation is not preparation or preparation.state != "uploading"
                        or self._clock() >= preparation.registered_at + PDF_REGISTRATION_SECONDS):
                    raise UploadRejected("unavailable")
                preparation.state = "running"
                preparation.expiry.cancel()
                parent = asyncio.create_task(self._extract_preparation(request, preparation, directory))
                workspace.tasks[request.attempt] = parent
                preparation.owner_task = parent
                parent.add_done_callback(lambda done: asyncio.create_task(self._pdf_done(request, preparation, done)))
                transferred = True
                return self._preparation_status(workspace)
        except BaseException as error:
            code = (error.code if isinstance(error, UploadRejected) else
                    "timeout" if isinstance(error, TimeoutError) else
                    preparation.code or "cancelled" if isinstance(error, asyncio.CancelledError) else "worker")
            await finish_cleanup(self._invalidate_pdf(request))
            preparation.code = code
        finally:
            receive = output = None
            preparation.transport_released = True
            if not transferred:
                preparation.expiry.cancel()
                released = await finish_cleanup(self._release_upload(request, directory))
                if not released:
                    code = preparation.code = "cleanup"
        return PreparationFailure(code=code or "worker")

    async def _extract_preparation(self, request, preparation, directory):
        result = None
        try:
            # The inner owner publishes candidate + completion under one lock,
            # after child, pipe and scratch cleanup have actually completed.
            result = await self._run_pdf_owned_inner(request, None, owned_directory=directory)
        except BaseException as error:
            await finish_cleanup(self._invalidate_pdf(request))
            preparation.code = error.code if isinstance(error, PdfFailure) else preparation.code or "cancelled" if isinstance(error, asyncio.CancelledError) else "worker"
        finally:
            result = directory = None

    async def start_generation(self, handle, function, intent):
        """Atomic current source/intent/function admission to the existing slot."""
        try:
            intent = GenerationIntent.model_validate(intent.model_dump())
        except (ValueError, AttributeError):
            return SessionFailure(code="invalid-request")
        states = {"summary": ("attempt", AttemptState, SummaryStarted),
                  "quiz": ("quiz_attempt", QuizAttemptState, QuizStarted),
                  "flashcards": ("flashcard_attempt", FlashcardAttemptState, FlashcardStarted)}
        if function not in states:
            return SessionFailure(code="invalid-request")
        attribute, state_type, started = states[function]
        async with self._lock:
            self._reap()
            workspace = self._study_source(handle, intent.source_attempt_id)
            if workspace is None or workspace.document is not None:
                return SessionFailure(code="unavailable")
            previous = workspace.generation_runs.get(function)
            if previous and previous[0] == intent.intent_id:
                # Status-only replay never dispatches again, including after failure.
                return started(attemptId=previous[1], lease=self._lease(workspace))
            if workspace.generation_intents.get(function) != intent.intent_id:
                return SessionFailure(code="invalid-request")
            if self._heavy_blocked() or len(workspace.tasks) >= MAX_OWNED_ATTEMPTS:
                return SessionFailure(code="busy")
            service = self._generation_service
            if service is None or service.accounting_blocked:
                return SessionFailure(code="setup-required")
            attempt = secrets.token_urlsafe(32)
            admitted = self._clock()
            request = PdfRequest(handle, attempt)
            self._heavy = request
            workspace.last_contact = admitted
            workspace.generation_runs[function] = (intent.intent_id, attempt)
            workspace.generation_intents[function] = secrets.token_urlsafe(32)
            setattr(workspace, attribute, state_type(id=attempt, status="loading"))
            task = asyncio.create_task(self._run_generation(request, intent.source_attempt_id,
                function, attribute, state_type, service, admitted, admitted + 120))
            workspace.tasks[attempt] = task
            task.add_done_callback(lambda done: asyncio.create_task(self._generation_done(request, done)))
            return started(attemptId=attempt, lease=self._lease(workspace))

    async def _generation_done(self, request, task):
        # Includes tasks cancelled before entering their first instruction.
        async with self._lock:
            if task.done() and self._heavy == request:
                self._heavy = None
            workspace = self._live(request.session)
            if workspace and task.cancelled():
                for attribute, state_type in (("attempt", AttemptState), ("quiz_attempt", QuizAttemptState),
                                               ("flashcard_attempt", FlashcardAttemptState)):
                    state = getattr(workspace, attribute)
                    if state and state.id == request.attempt and state.status == "loading":
                        setattr(workspace, attribute, state_type(id=request.attempt, status="rejected", code="cancelled"))
            self._changed.set()

    async def _run_generation(self, request, source_attempt, function, attribute,
                              state_type, service, admitted, deadline):
        from backend.app import preflight
        from backend.app.generation import GenerationFailure, Receipt, owned_thread
        from backend.app.budget import BudgetError, CONDITIONAL_SEED
        from dataclasses import replace
        receipt, reservation, accepted, plan, scope, candidate = Receipt(), None, None, None, None, None
        code, ticket, evidence = "stale", None, None
        configuration = service.configuration
        try:
            async with asyncio.timeout(max(0, deadline - self._clock())):
                async with self._lock:
                    workspace = self._study_source(request.session, source_attempt)
                    if workspace is None:
                        raise GenerationFailure("stale")
                    scope = workspace.preparation.scope
                    language, detail = workspace.language, workspace.detail
                plan = await owned_thread(preflight.build, scope, function, language, detail,
                    configuration, admitted_at=admitted, deadline=deadline, generation_attempt=request.attempt)
                if service.budget is None or not service.adapter.available(configuration) or not callable(service.evidence):
                    raise GenerationFailure("setup-required")
                evidence = await owned_thread(service.evidence, plan)
                outcome = await self.prepare_study_request(request.session, source_attempt,
                    function, configuration, evidence, admitted_at=admitted, deadline=deadline, generation_attempt=request.attempt)
                if outcome.code != "eligible":
                    raise GenerationFailure(outcome.code)
                ticket = outcome.ticket
                # Numeric work is outside the session lock and joined on cancellation.
                # Preserve returned capability even when cancellation lands during fsync.
                reserve_task = asyncio.create_task(asyncio.to_thread(service.budget.reserve, outcome.bound))
                try:
                    reservation = await asyncio.shield(reserve_task)
                except asyncio.CancelledError:
                    await finish_cleanup(asyncio.gather(reserve_task, return_exceptions=True))
                    if not reserve_task.cancelled() and reserve_task.exception() is None:
                        reservation = reserve_task.result()
                    raise
                outcome = await self.recheck_study_request(request.session, source_attempt,
                    ticket, service.configuration, evidence)
                if outcome.code != "eligible" or service.configuration != configuration:
                    raise GenerationFailure("stale")
                # Final recheck and dispatch entry have no intervening await. A
                # control task cannot invalidate between permission and first send.
                candidate = await service.adapter.dispatch(plan, configuration, receipt, clock=self._clock)
                validator = {"summary": accept_summary, "quiz": accept_quiz, "flashcards": accept_flashcards}[function]
                kwargs = {"file_name": "Uploaded PDF", "language": language}
                if function == "summary":
                    kwargs["detail"] = detail
                try:
                    accepted = await owned_thread(validator, candidate, scope, **kwargs)
                except (ValueError, TypeError):
                    raise GenerationFailure("invalid-result") from None
                if self._clock() >= deadline:
                    raise GenerationFailure("timeout")
                code = None
        except asyncio.CancelledError:
            code = "cancelled"
        except TimeoutError:
            code = "timeout"
        except GenerationFailure as error:
            code = error.code if error.code in ("setup-required", "context-limit", "cost-limit", "stale", "timeout", "invalid-result", "service-failed") else "service-failed"
        except BudgetError:
            service.accounting_blocked = True
            code = "accounting"
        except Exception:
            code = "service-failed"
        finally:
            # Drop untrusted/request copies before numeric reconciliation. The
            # current workspace alone owns a pending validated result so ending
            # can erase it immediately even while a numeric fsync is in flight.
            candidate = plan = scope = evidence = None
            async with self._lock:
                workspace = self._study_source(request.session, source_attempt)
                state = getattr(workspace, attribute) if workspace else None
                if workspace and workspace.study_plan is not None and workspace.study_plan[0] is ticket:
                    workspace.study_plan = None
                if (code is None and accepted is not None and workspace and state
                        and state.id == request.attempt and state.status == "loading"
                        and self._clock() < deadline and service.configuration == configuration):
                    workspace.pending_generation[request.attempt] = accepted
                accepted = workspace = state = ticket = None
            # Settlement is numeric only, including ended/stale/invalid results.
            # Unknown potentially billed usage keeps its durable hold.
            if reservation is not None:
                try:
                    actual = receipt.actual if receipt.sent else 0
                    await finish_cleanup(owned_thread(service.budget.settle, reservation, actual,
                                                       verified=actual is not None))
                    if actual is not None and actual > CONDITIONAL_SEED:
                        service.accounting_blocked = True
                        code = "accounting"
                except Exception:
                    service.accounting_blocked = True
                    code = "accounting"
            candidate = plan = scope = evidence = ticket = reservation = None
            async with self._lock:
                workspace = self._study_source(request.session, source_attempt)
                state = getattr(workspace, attribute) if workspace else None
                accepted = workspace.pending_generation.pop(request.attempt, None) if workspace else None
                if workspace and state and state.id == request.attempt and state.status == "loading":
                    if self._clock() >= deadline and code is None:
                        code = "timeout"
                    if service.configuration != configuration and code is None:
                        code = "stale"
                    if code is None and accepted is None:
                        code = "stale"
                    if code is None and accepted is not None:
                        setattr(workspace, {"summary": "summary", "quiz": "quiz", "flashcards": "flashcards"}[function], accepted)
                        setattr(workspace, attribute, state_type(id=request.attempt, status="accepted"))
                    else:
                        setattr(workspace, attribute, state_type(id=request.attempt, status="rejected", code=code or "invalid-result"))
                    workspace.study_plan = None
                accepted = workspace = state = None
                if self._heavy == request:
                    self._heavy = None
                self._changed.set()

    async def start_summary(self, handle: str | None, *, intent=None):
        if intent is not None:
            return await self.start_generation(handle, "summary", intent)
        async with self._lock:
            self._reap()
            if self._heavy_blocked():
                return SessionFailure(code="capacity")
            workspace = self._live(handle)
            if workspace is None:
                return SessionFailure(code="unavailable")
            if workspace.document is None:
                return SessionFailure(code="invalid-request")
            # One current and at most one superseded task may still own material.
            # Do not queue or keep cancelling/replacing while release is delayed.
            if len(workspace.tasks) >= MAX_OWNED_ATTEMPTS:
                return SessionFailure(code="capacity")
            workspace.last_contact = self._clock()
            task = workspace.tasks.get(workspace.attempt.id) if workspace.attempt else None
            if task and not task.done() and not task.cancelling():
                task.cancel()
            attempt_id = secrets.token_urlsafe(32)
            workspace.attempt = AttemptState(id=attempt_id, status="loading")
            task = asyncio.create_task(self._run_attempt(handle, attempt_id, workspace.language, workspace.detail,
                                                         workspace.document))
            workspace.tasks[attempt_id] = task
            task.add_done_callback(lambda _task: self._changed.set())
            return SummaryStarted(attemptId=attempt_id, lease=self._lease(workspace))

    async def _run_attempt(self, handle: str, attempt_id: str, language: str, detail: str,
                           document: DemoDocument):
        try:
            candidate = await (self._candidate_loader(language, detail) if self._candidate_loader is not None
                               else saved_candidate(language, detail, document=document))
            await self.publish(handle, attempt_id, candidate)
        except asyncio.CancelledError:
            raise
        except Exception:
            # Never log adapter errors or expose exception/input/path content.
            await self._reject(handle, attempt_id)

    async def _reject(self, handle: str, attempt_id: str):
        async with self._lock:
            workspace = self._live(handle)
            if workspace and workspace.attempt and workspace.attempt.id == attempt_id and workspace.attempt.status == "loading":
                workspace.attempt = AttemptState(id=attempt_id, status="rejected")

    async def publish(self, handle: str, attempt_id: str, candidate: object) -> bool:
        """Internal task completion only; never an HTTP/body completion operation."""
        async with self._lock:
            workspace = self._live(handle)
            if (workspace is None or workspace.document is None or workspace.attempt is None
                    or workspace.attempt.id != attempt_id or workspace.attempt.status != "loading"):
                return False
            try:
                accepted = accept_summary(candidate, workspace.document.snapshot,
                                          file_name=workspace.document.manifest.file_name,
                                          language=workspace.language, detail=workspace.detail)
                # Validation and the full atomic replacement share ownership/lease lock.
                if accepted.document_id != "strategisk-ledelse-v2":
                    raise ValueError("Document rejected")
            except Exception:
                workspace.attempt = AttemptState(id=attempt_id, status="rejected")
                return False
            # Server validation/work cannot extend the lease, even if it took time.
            if self._live(handle) is None:
                return False
            workspace.summary = accepted.model_copy(deep=True)
            workspace.attempt = AttemptState(id=attempt_id, status="accepted")
            return True

    async def start_quiz(self, handle: str | None, *, intent=None):
        if intent is not None:
            return await self.start_generation(handle, "quiz", intent)
        async with self._lock:
            self._reap()
            workspace = self._live(handle)
            if workspace is None:
                return SessionFailure(code="unavailable")
            if workspace.summary is None:
                return SessionFailure(code="invalid-request")
            if workspace.document is None:
                return SessionFailure(code="invalid-request")
            # Repeated requests resume the same admitted/published function.
            if workspace.quiz_attempt and workspace.quiz_attempt.status in ("loading", "accepted"):
                workspace.last_contact = self._clock()
                return QuizStarted(attemptId=workspace.quiz_attempt.id, lease=self._lease(workspace))
            if self._heavy_blocked():
                return SessionFailure(code="capacity")
            if len(workspace.tasks) >= MAX_OWNED_ATTEMPTS:
                return SessionFailure(code="capacity")
            workspace.last_contact = self._clock()
            attempt_id = secrets.token_urlsafe(32)
            workspace.quiz_attempt = QuizAttemptState(id=attempt_id, status="loading")
            task = asyncio.create_task(self._run_quiz(handle, attempt_id, workspace.language,
                                                       workspace.detail, workspace.document))
            workspace.tasks[attempt_id] = task
            task.add_done_callback(lambda _task: self._changed.set())
            return QuizStarted(attemptId=attempt_id, lease=self._lease(workspace))

    async def _run_quiz(self, handle, attempt_id, language, detail, document):
        try:
            try:
                if self._quiz_candidate_loader is not None:
                    candidate = await self._quiz_candidate_loader(language, detail)
                else:
                    await asyncio.sleep(0)
                    candidate, _ = load_quiz_candidate(language, detail, document=document)
            except QuizAssetUnavailable:
                await self._reject_quiz(handle, attempt_id, "saved-unavailable")
                return
            except (AssetRejected, ValueError, OSError, StopIteration, RecursionError):
                await self._reject_quiz(handle, attempt_id, "saved-invalid")
                return
            await self.publish_quiz(handle, attempt_id, candidate)
        except asyncio.CancelledError:
            raise
        except Exception:
            await self._reject_quiz(handle, attempt_id, "operation-failed")

    async def _reject_quiz(self, handle, attempt_id, code):
        async with self._lock:
            workspace = self._live(handle)
            if (workspace and workspace.quiz_attempt and workspace.quiz_attempt.id == attempt_id
                    and workspace.quiz_attempt.status == "loading"):
                workspace.quiz_attempt = QuizAttemptState(id=attempt_id, status="rejected", code=code)

    async def publish_quiz(self, handle: str, attempt_id: str, candidate: object) -> bool:
        """Raw shape/source revalidation and atomic publication under the lease lock."""
        async with self._lock:
            workspace = self._live(handle)
            if (workspace is None or workspace.document is None or workspace.quiz_attempt is None
                    or workspace.quiz_attempt.id != attempt_id or workspace.quiz_attempt.status != "loading"):
                return False
            try:
                accepted = accept_quiz(candidate, workspace.document.snapshot,
                                       file_name=workspace.document.manifest.file_name, language=workspace.language)
                if accepted.document_id != "strategisk-ledelse-v2":
                    raise QuizRejected("Document rejected")
            except QuizRejected:
                if self._live(handle) is None:
                    return False
                workspace.quiz_attempt = QuizAttemptState(id=attempt_id, status="rejected", code="saved-invalid")
                return False
            if self._live(handle) is None:
                return False
            workspace.quiz = accepted.model_copy(deep=True)
            workspace.quiz_attempt = QuizAttemptState(id=attempt_id, status="accepted")
            return True

    async def start_flashcard(self, handle: str | None, *, intent=None):
        if intent is not None:
            return await self.start_generation(handle, "flashcards", intent)
        async with self._lock:
            self._reap()
            workspace = self._live(handle)
            if workspace is None:
                return SessionFailure(code="unavailable")
            if workspace.document is None:
                return SessionFailure(code="invalid-request")
            # Repeated requests resume the same admitted/published function.
            if workspace.flashcard_attempt and workspace.flashcard_attempt.status in ("loading", "accepted"):
                workspace.last_contact = self._clock()
                return FlashcardStarted(attemptId=workspace.flashcard_attempt.id, lease=self._lease(workspace))
            if self._heavy_blocked():
                return SessionFailure(code="capacity")
            if len(workspace.tasks) >= MAX_OWNED_ATTEMPTS:
                return SessionFailure(code="capacity")
            workspace.last_contact = self._clock()
            attempt_id = secrets.token_urlsafe(32)
            workspace.flashcard_attempt = FlashcardAttemptState(id=attempt_id, status="loading")
            task = asyncio.create_task(self._run_flashcard(handle, attempt_id, workspace.language,
                                                       workspace.detail, workspace.document))
            workspace.tasks[attempt_id] = task
            task.add_done_callback(lambda _task: self._changed.set())
            return FlashcardStarted(attemptId=attempt_id, lease=self._lease(workspace))

    async def _run_flashcard(self, handle, attempt_id, language, detail, document):
        try:
            try:
                if self._flashcard_candidate_loader is not None:
                    candidate = await self._flashcard_candidate_loader(language, detail)
                else:
                    await asyncio.sleep(0)
                    candidate, _ = load_flashcard_candidate(language, detail)
            except FlashcardAssetUnavailable:
                await self._reject_flashcard(handle, attempt_id, "saved-unavailable")
                return
            except (AssetRejected, ValueError, OSError, StopIteration, RecursionError):
                await self._reject_flashcard(handle, attempt_id, "saved-invalid")
                return
            await self.publish_flashcard(handle, attempt_id, candidate)
        except asyncio.CancelledError:
            raise
        except Exception:
            await self._reject_flashcard(handle, attempt_id, "operation-failed")

    async def _reject_flashcard(self, handle, attempt_id, code):
        async with self._lock:
            workspace = self._live(handle)
            if (workspace and workspace.flashcard_attempt and workspace.flashcard_attempt.id == attempt_id
                    and workspace.flashcard_attempt.status == "loading"):
                workspace.flashcard_attempt = FlashcardAttemptState(id=attempt_id, status="rejected", code=code)

    async def publish_flashcard(self, handle: str, attempt_id: str, candidate: object) -> bool:
        """Raw shape/source revalidation and atomic publication under the lease lock."""
        async with self._lock:
            workspace = self._live(handle)
            if (workspace is None or workspace.document is None or workspace.flashcard_attempt is None
                    or workspace.flashcard_attempt.id != attempt_id or workspace.flashcard_attempt.status != "loading"):
                return False
            try:
                accepted = accept_flashcards(candidate, workspace.document.snapshot,
                                       file_name=workspace.document.manifest.file_name, language=workspace.language)
                if accepted.document_id != "strategisk-ledelse-v2":
                    raise FlashcardRejected("Document rejected")
            except FlashcardRejected:
                if self._live(handle) is None:
                    return False
                workspace.flashcard_attempt = FlashcardAttemptState(id=attempt_id, status="rejected", code="saved-invalid")
                return False
            if self._live(handle) is None:
                return False
            workspace.flashcards = accepted.model_copy(deep=True)
            workspace.flashcard_attempt = FlashcardAttemptState(id=attempt_id, status="accepted")
            return True

    def _expire_all(self):
        for handle in list(self._workspaces):
            self._live(handle)

    async def sweep(self):
        self._pdf_scratch.retry_orphans()
        # Failed filesystem release keeps both admission and workspace capacity.
        # Retry only resources whose supervisor task is actually finished.
        for request, directory in list(self._pdf_pending.items()):
            workspace = self._workspaces.get(request.session)
            task = workspace.tasks.get(request.attempt) if workspace else None
            if task is not None and not task.done():
                continue
            try:
                self._pdf_scratch.release(directory)
            except OSError:
                continue
            del self._pdf_pending[request]
            if self._heavy == request:
                self._heavy = None
        async with self._lock:
            self._expire_all()
            self._reap()

    async def shutdown(self):
        async with self._lock:
            self._closing = True
            for workspace in self._workspaces.values():
                self._invalidate(workspace)
            tasks = [task for workspace in self._workspaces.values() for task in workspace.tasks.values()]
            maintenance = self._maintenance
            if maintenance:
                maintenance.cancel()
        await asyncio.gather(*tasks, *([maintenance] if maintenance else []), return_exceptions=True)
        await self.sweep()
        async with self._lock:
            self._reap()
            self._maintenance = None
