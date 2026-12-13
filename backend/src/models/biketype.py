from sqlmodel import SQLModel, Field, Relationship

from src.models.bikelinks import TypesToComponents
from src.models.accessorylinks import BikeTypesToAccessoryComponents


class BikeTypeInput(SQLModel): # Input model for creating/updating bike types
    name: str | None = "No name"

    model_config = {
        "json_schema_extra": {
            "examples": [{
                "name": "Rennrad"
            }]
        }
    }


class BikeType(BikeTypeInput, table=True):# Database model for bike types
    id: int | None = Field(primary_key=True, default=None)
    bikecomponents: list["BikeComponent"] = Relationship(
        back_populates="biketypes", link_model=TypesToComponents)
    accessorycomponents: list["AccessoryComponent"] = Relationship(
        back_populates="biketypes", link_model=BikeTypesToAccessoryComponents
    )


class BikeTypeOutput(BikeTypeInput):# Output model for bike types
    id: int
    bikecomponents: list
    accessorycomponents: list
