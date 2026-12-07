# Image digests/platform evidence precedes these consumers: deployment/container-baseline.json.
FROM node:26.8.2-bookworm-slim@sha256:cd9f682fa2885cd1056e830424764158570061c59736a1da836bc3d73df095ae AS ui
WORKDIR /build/frontend
RUN test "$(node --version)" = v26.8.2 && test "$(npm --version)" = 11.19.1
COPY frontend/package.json frontend/package-lock.json frontend/.npmrc ./
RUN npm ci
COPY frontend/index.html frontend/tsconfig.json frontend/tsconfig.app.json frontend/tsconfig.node.json frontend/vite.config.ts ./
COPY frontend/src/ ./src/
RUN npm run build

FROM ghcr.io/astral-sh/uv:0.12.15@sha256:62f8c047d0a0e9ece6b53fc63df902585a67a47a7f318ddec4a37db586edc8e3 AS uv
FROM python:3.14.7-slim-bookworm@sha256:82bc3c539b8813ada9d68c63b40158fa002f7f33de9bf3312a3dfdc0620dff56 AS python-deps
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
ENV UV_PYTHON_DOWNLOADS=never UV_LINK_MODE=copy
RUN test "$(python --version)" = 'Python 3.14.7' && test "$(uv --version | cut -d ' ' -f 1-2)" = 'uv 0.12.15' && uv sync --locked --no-dev --no-install-project

FROM python:3.14.7-slim-bookworm@sha256:82bc3c539b8813ada9d68c63b40158fa002f7f33de9bf3312a3dfdc0620dff56 AS runtime
WORKDIR /app
ENV PATH="/app/.venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY --from=python-deps /app/.venv/ /app/.venv/
COPY --from=ui /build/frontend/dist/ /app/frontend/dist/
COPY backend/app/ /app/backend/app/
COPY demo/assets/manifest.json demo/assets/pages.json demo/assets/source.pdf /app/demo/assets/
COPY demo/assets/quiz-manifest.json /app/demo/assets/
COPY demo/assets/flashcard-manifest.json /app/demo/assets/
COPY demo/assets/flashcards/ /app/demo/assets/flashcards/
COPY demo/assets/quizzes/ /app/demo/assets/quizzes/
COPY demo/assets/summaries/ /app/demo/assets/summaries/
USER 10001:10001
EXPOSE 8000
CMD ["python", "-m", "backend.app.container_entry", "--container-bind"]
