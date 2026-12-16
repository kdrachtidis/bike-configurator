# Application source

The `src` package contains the FastAPI application, bike and accessory domain
models, HTTP routes, database operations, content loading, and HTML templates.

## Package layout

| Path | Responsibility |
| --- | --- |
| `main.py` | Creates the FastAPI application, configures middleware, mounts the web and API routers, and initializes tables and initial content during startup. |
| `models/` | SQLModel table classes, input/output schemas, and relationship link tables. |
| `views/` | FastAPI route handlers for bike types, bike components, bike parts, bike products, accessories, and authentication. |
| `crud/` | Database operations called by the route handlers, including hierarchy validation and bike-part search. |
| `content/` | Loads bike catalog data from JSON assets and seeds it into the database. |
| `utils/` | Shared database, logging, OpenAPI-description, and HTML-router helpers. |
| `templates/` | Jinja2 HTML pages for the home page and bike-part search results. |

## Request flow

API requests enter through a router in `views/`. The route validates request
parameters, obtains a database session from `utils/database.py`, and delegates
data operations to `crud/`. The CRUD functions use the schemas and
relationships defined in `models/`.

The web router serves the home page at `GET /` and bike-part search at
`POST /search`. The API routers are mounted under `/api`; interactive
documentation is available at `/docs`.

## Configuration and startup

Set `DATABASE_URL` in the environment or the repository-root `.env` file.
From the `backend` directory, start the application with:

```bash
uvicorn src.main:app --reload
```

On startup, the application creates database tables and loads initial bike
catalog content from the JSON assets in `backend/assets`.

## Tests

Run the backend tests from the repository root:

```bash
./.venv/bin/pytest -q backend/tests
```