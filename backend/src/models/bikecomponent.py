from sqlmodel import SQLModel, Field, Relationship

from src.models.bikelinks import TypesToComponents, ComponentsToParts

# Input model for creating/updating bike components


class BikeComponentInput(SQLModel):
    name: str | None = "No bike component name"

    model_config = {
        "json_schema_extra": {
            "examples": [{
                "name": "A bike component name like Brakes"
            }]
        }
    }

# Database model for bike components


class BikeComponent(BikeComponentInput, table=True):  # Database model for bike components
    id: int | None = Field(default=None, primary_key=True)
    biketypes: list["BikeType"] = Relationship(
        back_populates="bikecomponents", link_model=TypesToComponents
    )
    bikeparts: list["BikePart"] = Relationship(
        back_populates="bikecomponents", link_model=ComponentsToParts
    )


# Output model for bike components

class BikeComponentOutput(BikeComponentInput):
    id: int
    biketypes: list
    bikeparts: list
