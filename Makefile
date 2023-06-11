# FastAPI Backend Makefile
.PHONY: run test lint format migrate docker-up docker-down

run:
	uvicorn app.main:app --reload --port 8000

test:
	pytest -v --cov=app

lint:
	flake8 app/ tests/
	mypy app/

format:
	black app/ tests/
	isort app/ tests/

migrate:
	alembic upgrade head

migrate-create:
	alembic revision --autogenerate -m "$(msg)"

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down -v

seed:
	python scripts/init_db.py
