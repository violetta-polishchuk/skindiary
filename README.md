# SkinDiary

Personal skincare diary: keep a **shelf of your products** (with expiry dates), build **morning and evening routines**, and write a **daily skin log** to see what helps your skin.

Software Engineering project (Computer Science, AHE Łódź) by **Violetta Polishchuk**.

![CI](https://github.com/violetta-polishchuk/skindiary/actions/workflows/ci.yml/badge.svg)

## Project management

- **Jira board:** https://violettapolishchukstudy.atlassian.net/jira/software/projects/SD/boards/1/backlog (private – snapshot: [docs/jira-board.md](docs/jira-board.md))
- **User stories (BDD):** [docs/user-stories.md](docs/user-stories.md)
- **UML Use Case diagram:** [docs/use-case-diagram.png](docs/use-case-diagram.png) (source: [docs/use-case-diagram.puml](docs/use-case-diagram.puml))
- **Use Case specifications (3 critical use cases):** [docs/use-case-specifications.md](docs/use-case-specifications.md)
- **Database ERD:** [docs/erd.md](docs/erd.md)
- **OpenAPI specification (exported from Swagger):** [docs/openapi.json](docs/openapi.json)
- Every commit message starts with the Jira issue key, e.g. `SD-3: add product to shelf`.

## Tech stack

| Part | Technology |
|---|---|
| Backend / REST API | Python 3.12, FastAPI |
| Database | PostgreSQL 16, SQLAlchemy 2 (ORM), Alembic (migrations) |
| Authentication | JWT (PyJWT), passwords hashed with bcrypt |
| API documentation | Swagger UI at `/docs` (OpenAPI) |
| Tests / lint | pytest, ruff |
| CI | GitHub Actions (lint + migrations on PostgreSQL + tests) |

## Sprint status

| Sprint | Scope | Status |
|---|---|---|
| Sprint 0 | Repository, Jira backlog (15 user stories), Use Case diagram, CI pipeline | Done |
| Sprint 1 | Backend skeleton + database: register/login (SD-1, SD-2), product shelf with expiry (SD-3, SD-4, SD-5) | Done |
| Sprint 2 | Routines, ingredient conflicts, streaks (SD-6 – SD-9) | Planned |
| Sprint 3 | Skin log, calendar, catalog, reminders (SD-10 – SD-15) | Planned |

## API endpoints (Sprint 1)

| Method | Path | Story | Description |
|---|---|---|---|
| POST | `/auth/register` | SD-1 | Create an account |
| POST | `/auth/login` | SD-2 | Log in, get a JWT token |
| GET | `/auth/me` | SD-2 | Current user (token check) |
| GET | `/products` | SD-5 | My shelf with expiry date and status |
| POST | `/products` | SD-3 | Add a product |
| PATCH | `/products/{id}` | SD-4 | Edit a product |
| DELETE | `/products/{id}` | SD-4 | Remove a product |
| GET | `/health` | – | API is running |

## Run locally

```bash
# 1. Start PostgreSQL (needs Docker)
docker compose up -d

# 2. Install dependencies
python -m venv .venv
.venv\Scripts\activate        # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements-dev.txt

# 3. Configure and create the tables
copy .env.example .env        # macOS/Linux: cp .env.example .env
alembic upgrade head

# 4. Start the API
uvicorn app.main:app --reload
```

Open **http://localhost:8000/docs** for Swagger UI.

## Run tests and lint

```bash
pytest -v
ruff check .
```

## Project structure

```
app/
  main.py          FastAPI app, routers
  config.py        settings from environment variables
  database.py      database connection
  models.py        database tables (User, Product)
  schemas.py       request/response models (also used by Swagger)
  security.py      password hashing and JWT tokens
  deps.py          "current user" dependency
  expiry.py        product expiry logic (SD-5)
  routers/         auth.py, products.py
alembic/           database migrations
tests/             pytest tests
docs/              user stories, UML diagrams
.github/workflows/ CI pipeline
```
