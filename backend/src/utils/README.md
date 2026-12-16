# Utilities

This package contains shared helpers used by the API routes and CRUD modules.

## Modules

| Module | Responsibility |
| --- | --- |
| `database.py` | Loads `DATABASE_URL` from the environment (including the repository-root `.env` file), creates the SQLModel engine, provides the `get_session` dependency, and creates database tables. |
| `logging.py` | Provides timestamped console logging through `log_print` and standard not-found detail text through `log_exception`. |
| `openapi_desc.py` | Defines dataclasses containing endpoint tags and descriptions used by the bike and accessory views in the generated OpenAPI documentation. |
| `web.py` | Defines the HTML router for the home page and bike-part search, and configures Jinja2 templates from `src/templates`. |

## Database configuration

Set `DATABASE_URL` in the environment or in the repository-root `.env` file.
`database.py` raises a `RuntimeError` if the variable is missing. Routes use
`get_session` to receive and close a database session per request.

The application startup calls `create_db_and_tables()` to create tables from
the SQLModel metadata.

## Web routes

- `GET /` renders `src/templates/home.html`.
- `POST /search` accepts a `part_name` form field and renders
  `src/templates/search_results.html` with the query and matching bike parts.

Search query logic belongs in the bike-part CRUD module; `web.py` handles form
validation and HTML rendering.