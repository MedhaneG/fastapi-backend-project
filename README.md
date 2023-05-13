# FastAPI Backend Project

A production-ready REST API built with FastAPI, PostgreSQL, and Docker.

## Features
- User authentication (JWT)
- CRUD operations with SQLAlchemy ORM
- Database migrations with Alembic
- Docker & Docker Compose setup
- CI/CD with GitHub Actions
- Rate limiting and caching
- Comprehensive test suite

## Tech Stack
- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy 2.0
- **Migrations:** Alembic
- **Auth:** JWT (python-jose)
- **Testing:** pytest + httpx
- **Containerization:** Docker

## Quick Start
```bash
docker-compose up -d
uvicorn app.main:app --reload
```

## API Docs
Visit `/docs` for Swagger UI or `/redoc` for ReDoc.
