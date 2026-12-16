# Backend tests

The backend test suite uses pytest and covers CRUD operations, hierarchy
relationships, and content-loading behavior of the bike configurator.

## Test structure

Tests are organized so that each source model instance has a corresponding
test module:

- `test_biketype.py` - bike type CRUD operations
- `test_bikecomponent.py` - bike component hierarchy and CRUD operations
- `test_bikepart.py` - bike part hierarchy and CRUD operations
- `test_bikeproduct.py` - bike product hierarchy and CRUD operations
- `test_accessorycomponent.py` - accessory component hierarchy and CRUD operations
- `test_accessorypart.py` - accessory part hierarchy and CRUD operations
- `test_accessoryproduct.py` - accessory product hierarchy and CRUD operations
- `test_accessorycomponent_output.py` - accessory component output serialization
- `test_fetch_content.py` - loading bike content from JSON assets
- `test_web.py` - rendering the home page and searching bike parts

The suite currently contains 64 tests.

## Prerequisites

Install the backend dependencies and development dependencies. From the
repository root:

```bash
cd backend
poetry install
```

The project virtual environment must include pytest and the dependencies listed
in `pyproject.toml`.

## Running the tests

Run the complete backend test suite from the repository root:

```bash
./.venv/bin/pytest -q backend/tests
```

Alternatively, run it from the `backend` directory:

```bash
poetry run pytest -q tests
```

Run one test module:

```bash
./.venv/bin/pytest -q backend/tests/test_accessoryproduct.py
```

Run tests matching a name:

```bash
./.venv/bin/pytest -q backend/tests -k accessory
```

## Test conventions

- Use pytest fixtures for isolated database sessions.
- Database tests use an in-memory SQLite engine.
- Create all required SQLModel metadata before each test session.
- Prefer real SQLModel objects for hierarchy and relationship tests.
- Use `HTTPException` assertions to verify 404 behavior.
- Keep tests separated by the model or domain hierarchy they exercise.
- Mock an external dependency only when a real implementation would add
  unrelated setup or network/database side effects.

## Known warnings

The suite may report FastAPI, Starlette, or asyncio deprecation warnings. These
do not currently affect test results.