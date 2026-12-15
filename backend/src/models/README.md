# Models and schema

The models describe two parallel catalogs: bike components and their products,
and accessories and their products. Both catalogs start from a bike type.

## Bike catalog

```text
BikeType
└── BikeComponent (for example, brakes)
    └── BikePart (for example, brake levers)
        └── BikeProduct (a market product with source and price)
```

A bike type can have multiple components. A component groups parts, and each
part can have associated bike products.

## Accessory catalog

```text
BikeType
└── AccessoryComponent (for example, lighting)
    └── AccessoryPart (for example, a dynamo)
        └── AccessoryProduct (a market product with source and price)
```

Accessory components, parts, and products follow the same grouping as the bike
catalog, with their own model classes and relationships.

## Relationships

The relationships between each adjacent pair in these hierarchies are
many-to-many, represented by link tables:

- `TypesToComponents`: `BikeType` ↔ `BikeComponent`
- `ComponentsToParts`: `BikeComponent` ↔ `BikePart`
- `PartsToProducts`: `BikePart` ↔ `BikeProduct`
- `BikeTypesToAccessoryComponents`: `BikeType` ↔ `AccessoryComponent`
- `AccessoryComponentsToAccessoryParts`: `AccessoryComponent` ↔ `AccessoryPart`
- `AccessoryPartsToAccessoryProducts`: `AccessoryPart` ↔ `AccessoryProduct`

This means a component, part, or product can be linked to more than one parent
in its catalog.

## Model files

| File | Models |
| --- | --- |
| `biketype.py` | `BikeType` and its input/output schemas |
| `bikecomponent.py` | `BikeComponent` and its input/output schemas |
| `bikepart.py` | `BikePart` and its input/output schemas |
| `bikeproduct.py` | `BikeProduct` and its input/output schemas |
| `accessorycomponent.py` | `AccessoryComponent` and its input/output schemas |
| `accessorypart.py` | `AccessoryPart` and its input/output schemas |
| `accessoryproduct.py` | `AccessoryProduct` and its input/output schemas |
| `bikelinks.py` | Link tables for bike catalog relationships |
| `accessorylinks.py` | Link tables for accessory catalog relationships |
| `user.py` | User account table and output schema |

The input schemas define data accepted when creating or updating catalog
records. The table models add database IDs and relationships; output schemas
describe data returned by the API. Catalog entities have a `name`. Product
models also have `source` and `price` fields.

## User model

`User` is separate from the bike and accessory catalogs. It stores a unique
username and a password hash; password hashing and verification use Passlib.
The output schema exposes the user ID and username, not the password hash.