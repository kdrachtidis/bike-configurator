# CRUD operations

This package contains the database operations used by the API view modules. It
provides create, read, update, and delete functions for bike catalog entities
and their products. The corresponding HTTP routes are defined in
`backend/src/views`.

## Modules

| Module | Entity and relationships |
| --- | --- |
| `biketype.py` | Bike types |
| `bikecomponent.py` | Bike components associated with a bike type |
| `bikepart.py` | Bike parts associated with a bike component and bike type |
| `bikeproduct.py` | Products associated with a bike part |
| `accessorycomponent.py` | Accessory components associated with a bike type |
| `accessorypart.py` | Accessory parts associated with an accessory component and bike type |
| `accessoryproduct.py` | Products associated with an accessory part |

Most modules provide create, read, update, and delete operations. Some also
provide collection reads, including reads scoped to a parent entity. The
product modules support filtering collection reads by product `source`.

## Database sessions and errors

Operations receive a SQLModel `Session`, normally supplied through the
`SessionDependency` FastAPI dependency alias backed by
`src.utils.database.get_session`. Write operations commit changes and refresh
created or updated models where needed.

Operations raise FastAPI `HTTPException` with a 404 status when the requested
entity does not exist. Operations scoped to a parent also check that the child
belongs to that parent, rather than returning or changing an unrelated entity.
CRUD actions are logged using the helpers in `src.utils.logging`.