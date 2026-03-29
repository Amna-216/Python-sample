# Python Backend with Docker, PostgreSQL, and Adminer

## Features
- FastAPI backend
- PostgreSQL database
- Adminer for DB management
- Dockerized setup
- Environment variables in `.env`
- Alembic migrations in `migrations/`

## Getting Started

1. Copy `.env` and adjust as needed.
2. Build and start all services:
   ```sh
   docker-compose up --build
   ```
3. Access:
   - API: http://localhost:8000
   - Adminer: http://localhost:8080
   - PostgreSQL: localhost:5432

## Migrations
See `migrations/README.md` for Alembic usage.
