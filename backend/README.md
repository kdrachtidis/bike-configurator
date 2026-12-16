# Bike Configurator Backend

The backend is a FastAPI application for managing bike and accessory
configurations. It provides JSON API routes, a small HTML interface, SQLModel
database models, and JSON-based initial bike catalog data.

## Requirements

- Python 3.13 or newer
- PostgreSQL for a normal application run
- Poetry (recommended) or `pip`
- Docker Compose or Podman Compose for the containerized setup

## Install dependencies

### Recommended: Poetry

From the backend directory:

```bash
cd backend
poetry install
```

This installs the dependencies in `pyproject.toml`, including FastAPI,
Uvicorn, SQLModel, the PostgreSQL driver, and the development dependencies
used by the tests.

### Using pip

FastAPI can be installed on its own with its standard optional dependencies:

```bash
python -m pip install "fastapi[standard]"
```

To install all runtime dependencies for this backend, create and activate a
Python virtual environment, then install the pinned packages:

```bash
cd backend
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install pytest httpx
```

`requirements.txt` already includes `fastapi[standard]`. The extra `pytest`
and `httpx` packages are needed for running tests when using pip.

## Database configuration

The backend requires `DATABASE_URL`. The application loads it from the
environment or from a `.env` file at the repository root. For a local
PostgreSQL database, set a connection string such as:

```dotenv
DATABASE_URL=postgresql://<user>:<password>@localhost:5432/<database>
```

Replace the placeholders with the credentials and database for your local
PostgreSQL instance. Do not commit credentials to source control.

The repository Compose configuration starts PostgreSQL with the development
credentials `postgres` / `postgres` and database `postgres`. If using that
database while running the app on the host, the corresponding URL is:

```dotenv
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/postgres
```

Those Compose credentials are for local development only.

## Run locally

Start the PostgreSQL service from the repository root:

```bash
podman compose up -d db
```

Use `docker compose` instead if Docker Compose is installed. Make sure
`DATABASE_URL` is set in the repository-root `.env` file, then start the app
from the backend directory:

```bash
cd backend
poetry run uvicorn src.main:app --reload
```

With the default Compose port mappings:

- Web home page: <http://localhost:8000/>
- Interactive API documentation: <http://localhost:8000/docs>
- Alternative API documentation: <http://localhost:8000/redoc>
- OpenAPI schema: <http://localhost:8000/openapi.json>
- PostgreSQL: `localhost:5432`

## Run with Compose

From the repository root, build and start both the app and database:

```bash
podman compose up --build -d
```

Or use `docker compose up --build -d`. View service status and logs with:

```bash
podman compose ps
podman compose logs -f app
podman compose logs -f db
```

Stop the services with:

```bash
podman compose down
```

The current Compose file does not configure a persistent database volume.
Removing the database container can therefore remove its stored data.

## API overview

All JSON API routes are mounted under `/api`. Read routes are generally
available without authentication; create, update, and delete routes require a
bearer token.

| Resource | Routes |
| --- | --- |
| Bike types | `GET, POST /api/biketypes/`; `GET, PUT, DELETE /api/biketypes/{type_id}` |
| Bike components | `GET /api/bikecomponents/{component_id}`; type-scoped collection and item routes at `/api/biketypes/{type_id}/bikecomponents` |
| Bike parts | `GET /api/bikeparts`; hierarchy routes at `/api/biketypes/{type_id}/bikecomponents/{component_id}/bikeparts` |
| Bike products | `GET /api/bikeproducts/`; part-scoped routes at `/api/bikeparts/{part_id}/bikeproducts/` |
| Accessory components | Type-scoped routes at `/api/biketypes/{type_id}/accessorycomponents` |
| Accessory parts | `GET /api/accessoryparts`; hierarchy routes at `/api/biketypes/{type_id}/accessorycomponents/{component_id}/accessoryparts` |
| Accessory products | `GET /api/accessoryproducts/`; part-scoped routes at `/api/accessoryparts/{part_id}/accessoryproducts/` |
| Authentication | `POST /api/auth/token` |

Collection endpoints for bike and accessory products accept an optional
`source` query parameter, for example `GET /api/bikeproducts/?source=Shop`.
See `/docs` for the full methods, request schemas, and response schemas for
each route.

The HTML page also provides bike-part name search. Submit a part name to
`POST /search`; matching is case-insensitive and partial.

### Authentication notes

Create a user interactively from the backend directory:

```bash
poetry run python -m src.content.create_user
```

The login endpoint accepts form-encoded `username` and `password` values and
returns a bearer token. Passwords are stored as Argon2 hashes. In the current
implementation, the token value is the username and is not signed or
expiring; treat this authentication mechanism as suitable for development
only, not as production-grade token security.

## Initial catalog data

The app creates database tables and loads initial bike types, components, and
parts from `backend/assets/*.json` during startup. The expected format has a
`bike_types` array with bike names and optional components; each component may
contain a list of part names. The current catalog files are
`assets/roadbike.json` and `assets/mountainbike.json`.

The current seeding function inserts catalog data on each app startup. Repeated
starts against a database that already contains catalog data can create
duplicates; use a clean development database or make seeding idempotent before
relying on a persistent database.

More detail about the catalog format and content scripts is in
[`src/content/README.md`](src/content/README.md).

## Tests

Run the backend test suite from the backend directory:

```bash
poetry run pytest -q tests
```

Or from the repository root when using its `.venv`:

```bash
./.venv/bin/pytest -q backend/tests
```

Tests use pytest and an in-memory or temporary SQLite database; they do not
require a running PostgreSQL service. See [`tests/README.md`](tests/README.md)
for test modules and additional commands.

## Source layout

- `src/main.py` creates the FastAPI application and mounts the routers.
- `src/models/` contains SQLModel entities, schemas, and relationship tables.
- `src/crud/` contains database operations and hierarchy validation.
- `src/views/` defines HTTP API routes and authentication handlers.
- `src/content/` loads the bike catalog and provides the user-creation script.
- `src/utils/` contains shared database, logging, OpenAPI, and web helpers.
- `src/templates/` contains the Jinja2 pages.
- `tests/` contains backend tests.

See [`src/README.md`](src/README.md) for a more detailed source-package
overview.