import pytest
from fastapi import HTTPException
from sqlmodel import Session, SQLModel, create_engine

import src.models
from src.crud.accessorycomponent import (
    create_accessory_component,
    delete_accessorycomponent_by_biketype,
    read_accessorycomponent,
    read_accessorycomponent_by_biketype,
    read_all_accessorycomponents_by_biketype,
    update_accessorycomponent_by_biketype,
)
from src.models.accessorycomponent import AccessoryComponentInput
from src.models.biketype import BikeType, BikeTypeInput


@pytest.fixture
def session():
    engine = create_engine("sqlite://")
    SQLModel.metadata.create_all(engine)
    with Session(engine) as db_session:
        yield db_session


@pytest.fixture
def bike_type(session):
    bike_type = BikeType.model_validate(BikeTypeInput(name="Touring"))
    session.add(bike_type)
    session.commit()
    session.refresh(bike_type)
    return bike_type


def test_create_accessory_component(session, bike_type):
    component = create_accessory_component(
        bike_type.id,
        AccessoryComponentInput(name="Lighting"),
        session,
    )

    assert component.name == "Lighting"
    assert component in bike_type.accessorycomponents


def test_read_accessory_components(session, bike_type):
    component = create_accessory_component(
        bike_type.id,
        AccessoryComponentInput(name="Lighting"),
        session,
    )

    assert read_accessorycomponent(component.id, session) == component
    assert read_accessorycomponent_by_biketype(
        bike_type.id, component.id, session
    ) == component
    assert read_all_accessorycomponents_by_biketype(
        bike_type.id, session
    ) == [component]


def test_update_accessory_component(session, bike_type):
    component = create_accessory_component(
        bike_type.id,
        AccessoryComponentInput(name="Lighting"),
        session,
    )

    updated = update_accessorycomponent_by_biketype(
        bike_type.id,
        component.id,
        AccessoryComponentInput(name="Electrical"),
        session,
    )

    assert updated.name == "Electrical"


def test_delete_accessory_component(session, bike_type):
    component = create_accessory_component(
        bike_type.id,
        AccessoryComponentInput(name="Lighting"),
        session,
    )

    delete_accessorycomponent_by_biketype(
        bike_type.id, component.id, session
    )

    assert read_all_accessorycomponents_by_biketype(
        bike_type.id, session
    ) == []


@pytest.mark.parametrize(
    "operation,operation_args",
    [
        (read_accessorycomponent_by_biketype, (999, 1)),
        (read_all_accessorycomponents_by_biketype, (999,)),
        (create_accessory_component, (999, AccessoryComponentInput(name="Missing"))),
    ],
)
def test_accessory_component_requires_existing_bike_type(
    session, operation, operation_args
):
    with pytest.raises(HTTPException) as error:
        operation(*operation_args, session)

    assert error.value.status_code == 404

