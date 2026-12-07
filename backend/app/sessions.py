"""The sole process-local session authority. No history, persistence or client clock.

All transitions use one lock. Ending/expiry invalidates before cancellation; a
workspace continues to occupy capacity while any owned attempt task is unreleased.
Only explicit client contacts renew the sliding lease. Work completion never does.
"""
import asyncio
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
import math
import secrets
import time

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


async def saved_candidate(language: str, detail: str, *, document: DemoDocument):
    # This bounded local read has no executor/thread that could outlive its task.
    await asyncio.sleep(0)
    return load_candidate(language, detail, document=document)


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
    tasks: dict[str, asyncio.Task] = field(default_factory=dict)


class SessionStore:
    def __init__(self, *, clock: Callable[[], float] = time.monotonic,
                 document_loader: Callable[[], DemoDocument] = load_document,
                 candidate_loader: Callable[[str, str], Awaitable[object]] | None = None,
                 quiz_candidate_loader: Callable[[str, str], Awaitable[object]] | None = None,
                 flashcard_candidate_loader: Callable[[str, str], Awaitable[object]] | None = None):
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

    async def start(self):
        if self._maintenance is None and not self._closing:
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
            if not workspace.active and not workspace.tasks:
                del self._workspaces[handle]

    def _live(self, handle: str | None, *, renew: bool = False) -> _Workspace | None:
        workspace = self._workspaces.get(handle) if handle is not None else None
        if workspace is None or not workspace.active or self._closing:
            return None
        now = self._clock()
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
            documentId="strategisk-ledelse-v2", documentInstanceId=workspace.document_instance,
            language=workspace.language, detail=workspace.detail, acknowledged=True,
            lease=self._lease(workspace),
            attempt=workspace.attempt.model_copy(deep=True) if workspace.attempt else None,
            summary=workspace.summary.model_copy(deep=True) if workspace.summary else None,
            quizAttempt=workspace.quiz_attempt.model_copy(deep=True) if workspace.quiz_attempt else None,
            quiz=workspace.quiz.model_copy(deep=True) if workspace.quiz else None,
            flashcardAttempt=workspace.flashcard_attempt.model_copy(deep=True) if workspace.flashcard_attempt else None,
            flashcards=workspace.flashcards.model_copy(deep=True) if workspace.flashcards else None,
        )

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
            if len(self._workspaces) >= CAPACITY:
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
            return SessionActive(session=self._view(workspace)) if workspace else SessionFailure(code="unavailable")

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

    async def start_summary(self, handle: str | None):
        async with self._lock:
            self._reap()
            workspace = self._live(handle)
            if workspace is None:
                return SessionFailure(code="unavailable")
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

    async def start_quiz(self, handle: str | None):
        async with self._lock:
            self._reap()
            workspace = self._live(handle)
            if workspace is None:
                return SessionFailure(code="unavailable")
            if workspace.summary is None:
                return SessionFailure(code="invalid-request")
            # Repeated requests resume the same admitted/published function.
            if workspace.quiz_attempt and workspace.quiz_attempt.status in ("loading", "accepted"):
                workspace.last_contact = self._clock()
                return QuizStarted(attemptId=workspace.quiz_attempt.id, lease=self._lease(workspace))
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

    async def start_flashcard(self, handle: str | None):
        async with self._lock:
            self._reap()
            workspace = self._live(handle)
            if workspace is None:
                return SessionFailure(code="unavailable")
            # Repeated requests resume the same admitted/published function.
            if workspace.flashcard_attempt and workspace.flashcard_attempt.status in ("loading", "accepted"):
                workspace.last_contact = self._clock()
                return FlashcardStarted(attemptId=workspace.flashcard_attempt.id, lease=self._lease(workspace))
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
        async with self._lock:
            self._workspaces.clear()
            self._maintenance = None
