from sqlmodel import SQLModel, Field


class TypesToComponents(SQLModel, table=True):
    type_id: int | None = Field(
        default=None, foreign_key="biketype.id", primary_key=True
    )
    component_id: int | None = Field(
        default=None, foreign_key="bikecomponent.id", primary_key=True
    )

class ComponentsToParts(SQLModel, table=True):
    component_id: int | None = Field(
        default=None, foreign_key="bikecomponent.id", primary_key=True
    )
    part_id: int | None = Field(
        default=None, foreign_key="bikepart.id", primary_key=True
    )


class PartsToProducts(SQLModel, table=True):
    part_id: int | None = Field(
        default=None, foreign_key="bikepart.id", primary_key=True
    )
    product_id: int | None = Field(
        default=None, foreign_key="bikeproduct.id", primary_key=True
    )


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


class AccessoryTypesToProducts(SQLModel, table=True):
    accessory_type_id: int | None = Field(
        default=None, foreign_key="accessorytype.id", primary_key=True
    )
    product_id: int | None = Field(
        default=None, foreign_key="bikeproduct.id", primary_key=True
    )