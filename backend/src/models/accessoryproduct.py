from sqlmodel import Field, Relationship, SQLModel

from src.models.accessorylinks import AccessoryPartsToAccessoryProducts

# Input model for creating/updating accessory products

class AccessoryProductInput(SQLModel):# Input model for creating/updating accessory products
    name: str | None = "No accessory product name"
    source: str | None = "No source"
    price: float | None = 0.0

    model_config = {
        "json_schema_extra": {
            "examples": [{
                "name": "An accessory product name",
                "source": "A source",
                "price": 100.00
            }]
        }
    }

# Database model for accessory products

class AccessoryProduct(AccessoryProductInput, table=True):# Database model for accessory products
    id: int | None = Field(default=None, primary_key=True)
    accessoryparts: list["AccessoryPart"] = Relationship(
        back_populates="accessoryproducts", link_model=AccessoryPartsToAccessoryProducts
    )

# Output model for accessory products

class AccessoryProductOutput(SQLModel):# Output model for accessory products
    id: int
    accessoryparts: list
