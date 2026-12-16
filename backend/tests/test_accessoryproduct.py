import pytest
from fastapi import HTTPException
from sqlmodel import Session, SQLModel, create_engine

import src.models
from src.crud.accessorycomponent import create_accessory_component
from src.crud.accessorypart import create_accessory_part
from src.crud.accessoryproduct import (
    create_accessory_product,
    delete_accessoryproduct,
    read_all_accessoryproducts,
    read_accessoryproduct,
    read_accessoryproducts_for_part,
    update_accessoryproduct,
)
from src.models.accessorycomponent import AccessoryComponentInput
from src.models.accessorypart import AccessoryPartInput
from src.models.accessoryproduct import AccessoryProductInput
from src.models.biketype import BikeType, BikeTypeInput


@pytest.fixture
def session():
    engine = create_engine("sqlite://")
    SQLModel.metadata.create_all(engine)
    with Session(engine) as db_session:
        yield db_session


@pytest.fixture
def part(session):
    bike_type = BikeType.model_validate(BikeTypeInput(name="Touring"))
    session.add(bike_type)
    session.commit()
    session.refresh(bike_type)
    component = create_accessory_component(
        bike_type.id,
        AccessoryComponentInput(name="Lighting"),
        session,
    )
    accessory_part = create_accessory_part(
        bike_type.id,
        component.id,
        AccessoryPartInput(name="Dynamos"),
        session,
    )
    return accessory_part


def test_create_accessory_product(session, part):
    product = create_accessory_product(
        part.id,
        AccessoryProductInput(name="Hub dynamo", source="Shop", price=80.0),
        session,
    )

    assert product.name == "Hub dynamo"
    assert product.source == "Shop"
    assert product.price == 80.0
    assert product in part.accessoryproducts


def test_read_accessory_products(session, part):
    product = create_accessory_product(
        part.id,
        AccessoryProductInput(name="Hub dynamo", source="Shop", price=80.0),
        session,
    )

    assert read_accessoryproduct(part.id, product.id, session) == product
    assert read_accessoryproducts_for_part(part.id, session) == [product]
    assert read_all_accessoryproducts(session=session) == [product]
    assert read_all_accessoryproducts(source="Shop", session=session) == [product]
    assert read_all_accessoryproducts(source="Other", session=session) == []


def test_update_accessory_product(session, part):
    product = create_accessory_product(
        part.id,
        AccessoryProductInput(name="Hub dynamo", source="Shop", price=80.0),
        session,
    )

    updated = update_accessoryproduct(
        part.id,
        product.id,
        AccessoryProductInput(name="Battery", source="Direct", price=50.0),
        session,
    )

    assert updated.name == "Battery"
    assert updated.source == "Direct"
    assert updated.price == 50.0


def test_delete_accessory_product(session, part):
    product = create_accessory_product(
        part.id,
        AccessoryProductInput(name="Hub dynamo", source="Shop", price=80.0),
        session,
    )

    delete_accessoryproduct(part.id, product.id, session)

    assert read_accessoryproducts_for_part(part.id, session) == []
    assert read_all_accessoryproducts(session=session) == []


def test_accessory_product_requires_existing_part(session):
    with pytest.raises(HTTPException) as error:
        create_accessory_product(
            999,
            AccessoryProductInput(name="Missing"),
            session,
        )

    assert error.value.status_code == 404


def test_accessory_product_rejects_unknown_product(session, part):
    with pytest.raises(HTTPException) as error:
        read_accessoryproduct(part.id, 999, session)

    assert error.value.status_code == 404
