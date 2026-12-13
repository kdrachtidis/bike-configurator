from sqlmodel import Field, Relationship, SQLModel

from src.models.accessorylinks import AccessoryComponentsToAccessoryParts, AccessoryPartsToAccessoryProducts


# Input model for creating/updating accessory categories
class AccessoryPartInput(SQLModel):
    name: str | None = "No accessory category name"

    model_config = {
        "json_schema_extra": {
            "examples": [{
                "name": "An accessory part name, like Dynamos"
            }]
        }
    }


# Database model for accessory categories
class AccessoryPart(AccessoryPartInput, table=True):
    id: int | None = Field(default=None, primary_key=True)
    accessorycomponents: list["AccessoryComponent"] = Relationship(
        back_populates="accessoryparts", link_model=AccessoryComponentsToAccessoryParts)
    accessoryproducts: list["AccessoryProduct"] = Relationship(
        back_populates="accessoryparts", link_model=AccessoryPartsToAccessoryProducts)


class AccessoryPartOutput(AccessoryPartInput):
    id: int
    accessorycomponents: list
    accessoryproducts: list
