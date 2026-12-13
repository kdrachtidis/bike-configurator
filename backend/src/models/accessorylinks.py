from sqlmodel import SQLModel, Field


class BikeTypesToAccessoryComponents(SQLModel, table=True):
    type_id: int | None = Field(
        default=None, foreign_key="biketype.id", primary_key=True
    )
    component_id: int | None = Field(
        default=None, foreign_key="accessorycomponent.id", primary_key=True
    )


class AccessoryComponentsToAccessoryParts(SQLModel, table=True):
    component_id: int | None = Field(
        default=None, foreign_key="accessorycomponent.id", primary_key=True
    )
    part_id: int | None = Field(
        default=None, foreign_key="accessorypart.id", primary_key=True
    )


class AccessoryPartsToAccessoryProducts(SQLModel, table=True):
    part_id: int | None = Field(
        default=None, foreign_key="accessorypart.id", primary_key=True
    )
    product_id: int | None = Field(
        default=None, foreign_key="accessoryproduct.id", primary_key=True
    )
