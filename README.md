# CampusFlow

Docker-first Smart Campus Management System (monorepo scaffold).

## Prerequisites

- Docker Desktop (with Docker Compose)
- Git

Do **not** run Python/Node directly on the host for this project; use Docker.

## Environment

1. Copy backend env example (already present):
   - `backend/.env.example`

You may override values by setting environment variables in your shell before `docker compose` commands.

## Quick start (local, Docker Compose)

From repo root:

```bash
docker compose up --build
```

Services (current foundation):
- `backend`: Django REST Framework on http://localhost:8000
- `db`: PostgreSQL 16
- `redis`: Redis 7

Health check:
- `GET http://localhost:8000/api/v1/health/`

## Common commands (run inside Docker)

Run Django management commands:
```bash
docker compose run --rm backend python manage.py migrate
docker compose run --rm backend python manage.py createsuperuser
```

Run backend tests (pytest):
```bash
docker compose run --rm backend pytest
```

Run lint (flake8):
```bash
docker compose run --rm backend flake8
```

## Backend app structure (foundation)

- `backend/campusflow/` project settings/urls/exceptions/ASGI-WSGI
- `backend/apps/identity/`
- `backend/apps/academics/`
- `backend/apps/assignments/`
- `backend/apps/resources/`
- `backend/apps/announcements/`
- `backend/apps/notifications/`

Each app is intended to separate concerns (API/views/serializers/services/models) as the codebase grows.

## Notes

- Secrets must not be committed. Use env vars / local `.env` patterns as needed.
- CI (GitHub Actions) will be added in subsequent work per project workflow.
