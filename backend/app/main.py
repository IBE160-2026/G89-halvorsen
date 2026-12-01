"""One loopback API process, serving only the built Home shell and its assets."""
import argparse
from pathlib import Path
import re
import socket

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from starlette.exceptions import HTTPException
import uvicorn

from backend.app.contracts import HealthResponse

BUILD = Path(__file__).resolve().parents[2] / "frontend" / "dist"
ASSET = re.compile(r"[A-Za-z0-9_-]+\.(?:js|css|svg)")


def safe_file(root: Path, relative: str) -> Path | None:
    candidate = root / relative
    if any(part.is_symlink() for part in [root, *candidate.parents, candidate]):
        return None
    resolved = candidate.resolve()
    return resolved if resolved.is_relative_to(root.resolve()) and resolved.is_file() else None


def create_app(build: Path = BUILD, *, development: bool = False, port: int = 8000) -> FastAPI:
    api = FastAPI(docs_url=None, redoc_url=None, openapi_url=None, redirect_slashes=False)

    @api.middleware("http")
    async def local_boundary(request: Request, call_next):
        # Browser development uses the Vite proxy; cross-origin API access is never enabled.
        origins = {f"http://127.0.0.1:{port}"}
        if development:
            origins.add("http://127.0.0.1:5173")
        if request.headers.get("origin") not in (None, *origins):
            return JSONResponse({"detail": "Forbidden"}, status_code=403)
        try:
            response = await call_next(request)
        except Exception:
            return JSONResponse({"detail": "Local request failed"}, status_code=500)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Content-Security-Policy"] = (
            "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; "
            "connect-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'"
        )
        return response

    @api.exception_handler(HTTPException)
    async def http_error(_request, error):
        return JSONResponse({"detail": "Not found" if error.status_code == 404 else "Request rejected"}, status_code=error.status_code)

    @api.get("/api/health", response_model=HealthResponse)
    def health() -> HealthResponse:
        return HealthResponse(status="ok")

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
    parser = argparse.ArgumentParser(description="AI Study Buddy: local key-free server")
    parser.add_argument("--dev", action="store_true", help="Allow the explicit Vite development origin; no frontend build required")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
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
        server_socket.bind(("127.0.0.1", args.port))
    except OSError:
        server_socket.close()
        print(f"Cannot open local port {args.port}. Stop the process using it or choose --port with an unused port.")
        return 1
    try:
        config = uvicorn.Config(create_app(BUILD, development=args.dev, port=args.port), host="127.0.0.1", port=args.port, workers=1, access_log=False, log_level="warning")
        print(f"AI Study Buddy: http://127.0.0.1:{args.port} (Ctrl+C to stop)", flush=True)
        try:
            uvicorn.Server(config).run(sockets=[server_socket])
        except KeyboardInterrupt:
            # Uvicorn re-raises Ctrl+C after its shutdown; keep the local CLI quiet.
            pass
    finally:
        server_socket.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
