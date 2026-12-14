"""One loopback API process, serving only the built Home shell and its assets."""
import argparse
from contextlib import asynccontextmanager
from pathlib import Path
import re
import socket
from typing import Annotated

from fastapi import FastAPI, Header, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from starlette.exceptions import HTTPException
import uvicorn

from backend.app.contracts import (
    StartupCapability, PreparationRegistration, PreparationRegistrationOutcome, PreparationControlOutcome, PreparationFailure,
    CreateSessionOutcome, CreateSessionRequest, EmptySessionRequest, GenerationIntent,
    EndSessionOutcome, HealthResponse, HeartbeatOutcome, OpaqueHandle,
    ReadSessionOutcome, SessionFailure, SummaryAttemptOutcome, QuizAttemptOutcome, FlashcardAttemptOutcome,
)
from backend.app.sessions import SessionStore

BUILD = Path(__file__).resolve().parents[2] / "frontend" / "dist"
ASSET = re.compile(r"[A-Za-z0-9_-]+\.(?:js|css|svg)")
MAX_STUDY_BODY_BYTES = 4096
# Bound server drain before lifespan can invalidate/stop owned work on shutdown.
SHUTDOWN_DRAIN_SECONDS = 1
RAW_UPLOAD = re.compile(r"/api/study/preparations/[A-Za-z0-9_-]{43}/pdf\Z")


def control_failure(path, code):
    failure = PreparationFailure if path == "/api/study/preparations" or path.startswith("/api/study/preparations/") else SessionFailure
    return failure(code=code).model_dump()


class StudyBodyLimit:
    """Bound the complete study-control body before FastAPI attempts JSON parsing."""
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or not scope["path"].startswith("/api/study/"):
            return await self.app(scope, receive, send)
        if scope.get("method") == "PUT" and RAW_UPLOAD.fullmatch(scope["path"]):
            return await self.app(scope, receive, send)
        lengths = [value for key, value in scope["headers"] if key.lower() == b"content-length"]
        try:
            if len(lengths) > 1 or (lengths and int(lengths[0]) < 0):
                raise ValueError
            too_large = bool(lengths and int(lengths[0]) > MAX_STUDY_BODY_BYTES)
        except ValueError:
            return await JSONResponse(control_failure(scope["path"], "invalid-request"), status_code=400)(scope, receive, send)
        if too_large:
            return await JSONResponse(control_failure(scope["path"], "invalid-request"), status_code=413)(scope, receive, send)
        chunks, size = [], 0
        while True:
            message = await receive()
            if message["type"] == "http.disconnect":
                return
            chunk = message.get("body", b"")
            size += len(chunk)
            if size > MAX_STUDY_BODY_BYTES:
                return await JSONResponse(control_failure(scope["path"], "invalid-request"), status_code=413)(scope, receive, send)
            chunks.append(chunk)
            if not message.get("more_body", False):
                break
        body, delivered = b"".join(chunks), False

        async def bounded_receive():
            nonlocal delivered
            if delivered:
                return await receive()
            delivered = True
            return {"type": "http.request", "body": body, "more_body": False}

        await self.app(scope, bounded_receive, send)


def safe_file(root: Path, relative: str) -> Path | None:
    candidate = root / relative
    if any(part.is_symlink() for part in [root, *candidate.parents, candidate]):
        return None
    resolved = candidate.resolve()
    return resolved if resolved.is_relative_to(root.resolve()) and resolved.is_file() else None


def create_app(build: Path = BUILD, *, development: bool = False, port: int = 8000,
               session_factory=SessionStore) -> FastAPI:
    @asynccontextmanager
    async def lifespan(app):
        app.state.sessions = session_factory()
        await app.state.sessions.start()
        try:
            yield
        finally:
            await app.state.sessions.shutdown()
            del app.state.sessions

    api = FastAPI(docs_url=None, redoc_url=None, openapi_url=None, redirect_slashes=False,
                  lifespan=lifespan)
    # Registered before the common-header boundary so early rejections pass through it.
    api.add_middleware(StudyBodyLimit)

    @api.middleware("http")
    async def local_boundary(request: Request, call_next):
        # Browser development uses the Vite proxy; cross-origin API access is never enabled.
        origins = {f"http://127.0.0.1:{port}"}
        if development:
            origins.add("http://127.0.0.1:5173")
        # Canonicalize only safe UI navigation; never redirect/replay API mutations
        # or grant the localhost origin permission to access study state.
        canonical_navigation = (request.method in ("GET", "HEAD") and request.url.path in ("/", "/home")
                and request.headers.get("host") == f"localhost:{port}"
                and request.headers.get("origin") in (None, f"http://127.0.0.1:{port}"))
        study = request.url.path.startswith("/api/study/")
        if canonical_navigation:
            response = RedirectResponse(f"http://127.0.0.1:{port}{request.url.path}", status_code=307)
        elif request.headers.get("origin") not in (None, *origins):
            response = JSONResponse(control_failure(request.url.path, "invalid-request") if study else {"detail": "Forbidden"}, status_code=403)
        else:
            try:
                response = await call_next(request)
            except Exception:
                response = JSONResponse(control_failure(request.url.path, "unavailable") if study else {"detail": "Local request failed"}, status_code=500)
        response.headers["Cache-Control"] = "no-store"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Content-Security-Policy"] = (
            "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; "
            "connect-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'"
        )
        return response

    @api.exception_handler(HTTPException)
    async def http_error(request, error):
        if request.url.path.startswith("/api/study/"):
            return JSONResponse(control_failure(request.url.path, "invalid-request"), status_code=error.status_code)
        return JSONResponse({"detail": "Not found" if error.status_code == 404 else "Request rejected"}, status_code=error.status_code)

    @api.exception_handler(RequestValidationError)
    async def validation_error(request, _error):
        # FastAPI's default includes raw input, headers and validator details.
        return JSONResponse(control_failure(request.url.path, "invalid-request"), status_code=422)

    @api.get("/api/health", response_model=HealthResponse)
    def health() -> HealthResponse:
        return HealthResponse(status="ok")

    @api.get("/api/study/capability", response_model=StartupCapability)
    def startup_capability():
        return api.state.sessions.startup_capability()

    Handle = Annotated[OpaqueHandle | None, Header(alias="X-Study-Session")]

    @api.post("/api/study/sessions", response_model=CreateSessionOutcome)
    async def create_session(body: CreateSessionRequest):
        return await api.state.sessions.create(body)

    @api.get("/api/study/session", response_model=ReadSessionOutcome)
    async def read_session(handle: Handle = None):
        return await api.state.sessions.read(handle)

    @api.post("/api/study/heartbeat", response_model=HeartbeatOutcome)
    async def heartbeat(body: EmptySessionRequest, handle: Handle = None):
        return await api.state.sessions.heartbeat(handle)

    @api.post("/api/study/end", response_model=EndSessionOutcome)
    async def end_session(body: EmptySessionRequest, handle: Handle = None):
        return await api.state.sessions.end(handle)

    @api.post("/api/study/summary", response_model=SummaryAttemptOutcome)
    async def summary(body: EmptySessionRequest | GenerationIntent, handle: Handle = None):
        return await api.state.sessions.start_summary(handle, intent=body if isinstance(body, GenerationIntent) else None)

    @api.post("/api/study/quiz", response_model=QuizAttemptOutcome)
    async def quiz(body: EmptySessionRequest | GenerationIntent, handle: Handle = None):
        return await api.state.sessions.start_quiz(handle, intent=body if isinstance(body, GenerationIntent) else None)

    @api.post("/api/study/flashcards", response_model=FlashcardAttemptOutcome)
    async def flashcards(body: EmptySessionRequest | GenerationIntent, handle: Handle = None):
        return await api.state.sessions.start_flashcard(handle, intent=body if isinstance(body, GenerationIntent) else None)

    @api.post("/api/study/preparations", response_model=PreparationRegistrationOutcome)
    async def register_preparation(body: PreparationRegistration, handle: Handle = None):
        return await api.state.sessions.register_preparation(body, handle)

    @api.put("/api/study/preparations/{attempt}/pdf", response_model=PreparationControlOutcome)
    async def upload_preparation(attempt: OpaqueHandle, request: Request, handle: Handle = None):
        return await api.state.sessions.upload_preparation(handle, attempt, request.scope["headers"], request.receive)

    @api.get("/api/study/preparations/{attempt}", response_model=PreparationControlOutcome)
    async def preparation_status(attempt: OpaqueHandle, handle: Handle = None):
        return await api.state.sessions.preparation_status(handle, attempt)

    @api.post("/api/study/preparations/{attempt}/cancel", response_model=PreparationControlOutcome)
    async def cancel_preparation(attempt: OpaqueHandle, body: EmptySessionRequest, handle: Handle = None):
        return await api.state.sessions.preparation_status(handle, attempt, cancel=True)

    @api.get("/")
    @api.get("/home")
    def home():
        index = safe_file(build, "index.html")
        if index is None:
            return JSONResponse({"detail": "Frontend build missing. Run npm --prefix frontend run build from the project root."}, status_code=503)
        return FileResponse(index, media_type="text/html")

    @api.get("/assets/{name}")
    def asset(name: str):
        path = safe_file(build, f"assets/{name}") if ASSET.fullmatch(name) else None
        if path is None:
            raise HTTPException(404)
        return FileResponse(path)

    return api


def main() -> int:
    parser = argparse.ArgumentParser(description="AI Study Buddy: local saved demo, optional explicit live mode")
    parser.add_argument("--dev", action="store_true", help="Allow the explicit Vite development origin; no frontend build required")
    parser.add_argument("--port", type=int, default=8000)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--live", action="store_true", help="Native only: use private reviewed authority and existing costs for paid browser generations")
    mode.add_argument("--check-live", action="store_true", help="Offline live metadata/evidence/accounting check; never load the credential or call the provider")
    parser.add_argument("--check-provider-config", nargs="?", const=str(BUILD.parent.parent / ".env"),
                        metavar="ENV_FILE", help="Offline backend configuration check only; no API call or server")
    parser.add_argument("--container-bind", action="store_true",
                        help="Container only: bind internally to 0.0.0.0; publish host loopback only")
    args = parser.parse_args()
    if (args.live or args.check_live) and (args.container_bind or args.check_provider_config is not None):
        parser.error("Live mode is native only and cannot be combined with credential checking or container binding.")
    if args.check_live:
        from backend.app.live import LiveUnavailable, check_authority
        try:
            check_authority()
        except LiveUnavailable as error:
            print(str(error))
            return 1
        print("Live metadata checked offline. Credential content, authentication and provider availability were not checked.")
        return 0
    if args.check_provider_config is not None:
        from backend.app.provider_config import ProviderConfigurationError, service_from_env_file
        try:
            service_from_env_file(args.check_provider_config)
        except ProviderConfigurationError:
            print("Provider configuration unavailable. Check the private .env file locally.")
            return 1
        print("Backend credential configured. Live access disabled; no API request performed.")
        return 0
    if args.container_bind and args.dev:
        parser.error("Container binding requires the built demonstration, without --dev.")
    bind = "0.0.0.0" if args.container_bind else "127.0.0.1"
    if not 1024 <= args.port <= 65535:
        parser.error("Choose a local port between 1024 and 65535.")
    if not args.dev and safe_file(BUILD, "index.html") is None:
        print("Frontend build missing. From the project root run: npm --prefix frontend run build")
        return 1
    server_socket = socket.socket()
    if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
    else:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        server_socket.bind((bind, args.port))
    except OSError:
        server_socket.close()
        print(f"Cannot open local port {args.port}. Stop the process using it or choose --port with an unused port.")
        return 1
    try:
        factory = SessionStore
        if args.live:
            from backend.app.live import session_factory
            factory = session_factory()
            print("LIVE: Generate sends PDF text to OpenRouter. Limits: USD 0.35/request, USD 1.50 cumulative testing, USD 5 project. No automatic retry.", flush=True)
        config = uvicorn.Config(create_app(BUILD, development=args.dev, port=args.port, session_factory=factory), host=bind, port=args.port, workers=1, loop="asyncio", reload=False, access_log=False, log_level="warning", timeout_graceful_shutdown=SHUTDOWN_DRAIN_SECONDS)
        print(f"AI Study Buddy: http://127.0.0.1:{args.port} (Ctrl+C to stop)", flush=True)
        server = uvicorn.Server(config)
        try:
            server.run(sockets=[server_socket])
        except KeyboardInterrupt:
            # Uvicorn re-raises Ctrl+C after its shutdown; keep the local CLI quiet.
            pass
        if not server.started:
            return 1
    finally:
        server_socket.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
