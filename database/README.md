# Database

This directory contains the Dockerfile for the PostgreSQL service used by the
Bike Configurator backend. It currently uses the official PostgreSQL image
from Docker Hub and configures a development database with:

- Database: `postgres`
- User: `postgres`
- Password: `postgres`
- Host port: `5432`

These credentials are for local development only. Do not use them in a
production environment.

## Start the database

From the repository root, start only the database service with Docker Compose
or Podman Compose:

```bash
podman compose up -d db
```

Check its status and logs with:

```bash
podman compose ps
podman compose logs -f db
```

The backend running on the host connects using:

```text
postgresql://postgres:postgres@localhost:5432/postgres
```

When the backend runs as a service in the same Compose project, it connects
using the service hostname `db`:

```text
postgresql://postgres:postgres@db:5432/postgres
```

The Compose configuration supplies the latter URL to the app through
`DATABASE_URL`.

## Schema and initial data

The database image does not define the application schema. The backend creates
tables from its SQLModel metadata at startup and loads initial bike catalog
data from the JSON assets in `backend/assets`. See
[`backend/src/models/README.md`](../backend/src/models/README.md) for the model
relationships and [`backend/src/content/README.md`](../backend/src/content/README.md)
for catalog loading.

## Persistence

The Compose file currently has its database volume commented out. Database
files therefore live in the container's writable layer; removing the database
container can remove its data. Configure a persistent volume before using this
setup for data that must be retained.