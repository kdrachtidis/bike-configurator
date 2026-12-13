from sqlmodel import Field, Relationship, SQLModel

from src.models.accessorylinks import BikeTypesToAccessoryComponents, AccessoryComponentsToAccessoryParts


# Input model for creating/updating accessory components


class AccessoryComponentInput(SQLModel):
    name: str | None = "No accessory component name"

    model_config = {
        "json_schema_extra": {
            "examples": [{
                "name": "An accessory component name, like Lighting"
            }]
        }
    }

# Database model for accessory components


class AccessoryComponent(AccessoryComponentInput, table=True):
    id: int | None = Field(default=None, primary_key=True)
    biketypes: list["BikeType"] = Relationship(
        back_populates="accessorycomponents",
        link_model=BikeTypesToAccessoryComponents,
    )
    accessoryparts: list["AccessoryPart"] = Relationship(
        back_populates="accessorycomponents", link_model=AccessoryComponentsToAccessoryParts
    )


# Output model for accessory components

class AccessoryComponentOutput(AccessoryComponentInput):
    id: int
    biketypes: list
    accessoryparts: list
