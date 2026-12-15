# Bike content

This package loads the bike-type catalog and seeds its bike types, components, and
parts into the database.

## Files

- `fetch_content.py` reads every `*.json` file in `backend/assets` and converts
  its `bike_types` entries into `BikeType`, `BikeComponent`, and `BikePart`
  model instances. Files are loaded in alphabetical order.
- `create_content.py` calls the loader and adds the resulting models to the
  database using SQLModel. When run directly, it creates the database tables
  before seeding.
- `mountainbike.py` contains a separate, hard-coded mountain-bike catalog
  helper. The current JSON loader and seeding flow do not use it.

## Catalog format

Each JSON asset contains a `bike_types` array. Every bike type has a `name` and
an optional `components` array; each component has a `name` and an optional
`parts` array of part-name strings. For example:

```json
{
  "bike_types": [
    {
      "name": "Rennrad",
      "components": [
        {
          "name": "Antrieb",
          "parts": ["Fahrradketten", "Pedale"]
        }
      ]
    }
  ]
}
```

The current assets are `backend/assets/mountainbike.json` and
`backend/assets/roadbike.json`. Add or update a JSON asset there to change the
catalog used by the loader.

## When content is loaded

The FastAPI application calls `create_demo_content()` during startup, after
creating the database tables. The content module requires `DATABASE_URL` to be
set. You can also run the seeding module from the backend directory:

```bash
python -m src.content.create_content
```
