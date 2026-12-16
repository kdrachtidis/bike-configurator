# Bike Configurator

Bike Configurator is a web application for exploring and assembling bicycle
configurations from a catalog of bike types, components, parts, products, and
accessories. The project combines a Vue 3 frontend, a FastAPI backend, and a
PostgreSQL database.

The longer-term product goal is to guide a user through a complete bike build,
check compatibility, show clear pricing, and save or share a final
configuration. The current implementation provides the catalog and
configuration UI foundations; some of those product workflows are still
planned.

## What is implemented

- Bike type, component, part, and product API resources with hierarchical
  relationships.
- Accessory component, part, and product API resources.
- A Vue interface organized into components, accessories, and basket tabs.
- Bike type selection, product listing, product price display, and basic
  basket grouping.
- User login endpoints and an interactive user-creation script.
- Initial bike catalog loading from JSON assets in `backend/assets`.
- A backend HTML home page with bike-part name search.
- OpenAPI documentation for the backend API.

### Current gaps

- Compatibility validation and its blocked, warning, and informational states
  are not implemented yet.
- Product prices are stored and displayed, but a centralized, authoritative
  pricing and configuration-validation service is not yet implemented.
- Configuration save, restore, compare, share, and quote workflows are not
  implemented. Some related controls are currently UI placeholders.
- The frontend accessory store still calls legacy API paths that do not match
  the backend's current accessory hierarchy. Accessory operations need API
  alignment before they work end-to-end.
- The current bearer token is the username and is not signed or expiring.
  Treat authentication as development-only; it is not production-grade.

## Architecture

```text
Vue 3 frontend
  ├── UI components and configuration tabs
  ├── Pinia stores for client-side state and API calls
  └── Axios requests to /api
          │
          ▼
FastAPI backend
  ├── Views: HTTP endpoints and request handling
  ├── CRUD: database operations and hierarchy checks
  ├── Models: SQLModel entities, schemas, and relationships
  └── Content: catalog loading and user creation
          │
          ▼
PostgreSQL
```

The frontend owns presentation and interaction state. Compatibility rules,
validation decisions, and authoritative pricing should live in the backend or
a shared domain layer rather than being duplicated in Vue components. See
[`SKILLS.md`](SKILLS.md) for product intent, business-rule guidance, and
implementation principles.

## Quick start

### Requirements

- Python 3.13 or newer
- Node.js `^20.19.0` or `>=22.12.0`
- npm
- Docker Compose or Podman Compose, or a separately managed PostgreSQL server

### Start PostgreSQL

From the repository root, start the Compose database:

```bash
podman compose up -d db
```

Use `docker compose` instead if that is your installed Compose provider. The
development database uses `postgres` / `postgres` credentials and listens on
port `5432`.

Create a `.env` file at the repository root with the database URL:

```dotenv
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/postgres
```

These are development credentials only. Do not use them in production or
commit real credentials.

### Start the backend

In a terminal from the repository root:

```bash
cd backend
poetry install
poetry run uvicorn src.main:app --reload
```

On startup, the backend creates tables and loads the bike catalog from
`backend/assets/*.json`.

To create a user for authenticated API operations, open another terminal:

```bash
cd backend
poetry run python -m src.content.create_user
```

The script prompts for a username and password.

### Start the frontend

In another terminal:

```bash
cd frontend
npm ci
npm run dev
```

Open the URL Vite prints, usually <http://localhost:5173/>. The Vite
development server proxies `/api` requests to `http://localhost:8000`.

### Start the backend and database with Compose

Alternatively, start both backend services from the repository root:

```bash
podman compose up --build -d
```

The frontend is not part of the Compose file; start it separately using the
steps above. The Compose database currently has no persistent volume, so
removing its container may remove the database contents.

## Useful URLs

When the backend is running:

- Backend home page: <http://localhost:8000/>
- Interactive API documentation: <http://localhost:8000/docs>
- Alternative API documentation: <http://localhost:8000/redoc>
- OpenAPI schema: <http://localhost:8000/openapi.json>
- Frontend development server: typically <http://localhost:5173/>

## API overview

The backend exposes bike and accessory APIs under `/api`. Main resource
families include:

- `/api/biketypes/`
- `/api/biketypes/{type_id}/bikecomponents`
- `/api/biketypes/{type_id}/bikecomponents/{component_id}/bikeparts`
- `/api/bikeparts/{part_id}/bikeproducts/`
- `/api/biketypes/{type_id}/accessorycomponents`
- `/api/biketypes/{type_id}/accessorycomponents/{component_id}/accessoryparts`
- `/api/accessoryparts/{part_id}/accessoryproducts/`
- `/api/auth/token`

Product collection endpoints support an optional `source` query filter. Read
the full API methods, parameters, and schemas at `/docs`.

## Tests

The backend test suite covers CRUD behavior, hierarchy relationships, content
loading, and web-page/search behavior. From the repository root:

```bash
./.venv/bin/pytest -q backend/tests
```

The frontend currently has no test script configured. See
[`backend/tests/README.md`](backend/tests/README.md) for backend test details.

## Project documentation

- [Backend setup, API, and operations](backend/README.md)
- [Frontend setup and Vue development](frontend/README.md)
- [Database service and persistence](database/README.md)
- [Backend source overview](backend/src/README.md)
- [Product intent and engineering guidance](SKILLS.md)
