# HTML templates

This directory contains the Jinja2 templates rendered by the FastAPI web
routes in `src/utils/web.py`. They are rendered as HTML responses; they are not
served directly as static files.

## Templates

| Template | Purpose |
| --- | --- |
| `home.html` | Landing page with links to the API documentation, a bike-part search form, and an API availability check. |
| `search_results.html` | Displays bike parts matching the submitted search term, or a no-results message. |

## Routes and template context

- `GET /` renders `home.html`. It does not currently require template context.
- `POST /search` accepts the `part_name` form field, trims it, and searches
  bike-part names case-insensitively. The search query is performed in the CRUD
  layer. It renders `search_results.html` with:
  - `query`: the trimmed search term.
  - `parts`: the matching bike-part records.

The template directory is resolved relative to `web.py`, so rendering does not
depend on the process working directory.

## Editing and verification

Keep data access and search logic in the CRUD layer; templates should present
the context passed by the route. To test template rendering and bike-part
search behavior, run from the repository root:

```bash
./.venv/bin/pytest -q backend/tests/test_web.py
```