# API views

This package contains the FastAPI routers that expose the bike catalog,
accessory catalog, and authentication operations over HTTP. The views validate
request and response data with the models in `src.models` and delegate database
work to the functions in `src.crud`.

All routers are mounted under the `/api` prefix in `src.main`. Paths below are
shown relative to that prefix.

## Modules and routes

| Module | Route family | Purpose |
| --- | --- | --- |
| `biketype.py` | `/biketypes` | List, retrieve, create, update, and delete bike types |
| `bikecomponent.py` | `/biketypes/{type_id}/bikecomponents` and `/bikecomponents/{component_id}` | Manage bike components, including reads scoped to a bike type |
| `bikepart.py` | `/biketypes/{type_id}/bikecomponents/{component_id}/bikeparts` and `/bikeparts` | Manage bike parts within components and list all bike parts |
| `bikeproduct.py` | `/bikeparts/{part_id}/bikeproducts` and `/bikeproducts` | Manage products linked to bike parts; list all products or filter by `source` |
| `accessorycomponent.py` | `/biketypes/{type_id}/accessorycomponents` and `/accessorycomponents/{component_id}` | Manage accessory components, including reads scoped to a bike type |
| `accessorypart.py` | `/biketypes/{type_id}/accessorycomponents/{component_id}/accessoryparts` and `/accessoryparts` | Manage accessory parts within components and list all accessory parts |
| `accessoryproduct.py` | `/accessoryparts/{part_id}/accessoryproducts` and `/accessoryproducts` | Manage products linked to accessory parts; list all products or filter by `source` |
| `user.py` | `/auth/token` | Authenticate with the OAuth2 password form and obtain a bearer token |

Collection and individual resource routes generally support the applicable
HTTP create, read, update, and delete operations. Nested routes use parent IDs
to scope a resource to its bike type, component, or part; some entities also
have routes to read them directly by ID.

## Shared behavior

- Database sessions are injected from `src.utils.database.get_session`.
- Read routes are available without authentication. Create, update, and delete
  routes require the current-user dependency from `user.py`.
- Create routes return `201 Created`, successful reads and updates return
  `200 OK`, and deletes return `204 No Content`.
- The CRUD layer raises `404 Not Found` for missing resources or invalid
  parent-child relationships.
- Route tags and descriptions are supplied by `src.utils.openapi_desc` for the
  generated API documentation.