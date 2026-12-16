import pytest
from fastapi import HTTPException
from sqlmodel import Session, SQLModel, create_engine

import src.models
from src.crud.accessorycomponent import create_accessory_component
from src.crud.accessorypart import (
    create_accessory_part,
    delete_accessorypart,
    read_accessorypart,
    read_accessoryparts,
    read_all_accessoryparts,
    update_accessorypart,
)
from src.models.accessorycomponent import AccessoryComponentInput
from src.models.accessorypart import AccessoryPartInput
from src.models.biketype import BikeType, BikeTypeInput


@pytest.fixture
def session():
    engine = create_engine("sqlite://")
    SQLModel.metadata.create_all(engine)
    with Session(engine) as db_session:
        yield db_session


@pytest.fixture
def component(session):
    bike_type = BikeType.model_validate(BikeTypeInput(name="Touring"))
    session.add(bike_type)
    session.commit()
    session.refresh(bike_type)
    return bike_type, create_accessory_component(
        bike_type.id,
        AccessoryComponentInput(name="Lighting"),
        session,
    )


def test_create_accessory_part(session, component):
    bike_type, accessory_component = component

    part = create_accessory_part(
        bike_type.id,
        accessory_component.id,
        AccessoryPartInput(name="Dynamos"),
        session,
    )

    assert part.name == "Dynamos"
    assert part in accessory_component.accessoryparts


def test_read_accessory_parts(session, component):
    bike_type, accessory_component = component
    part = create_accessory_part(
        bike_type.id,
        accessory_component.id,
        AccessoryPartInput(name="Dynamos"),
        session,
    )

    assert read_accessorypart(
        bike_type.id, accessory_component.id, part.id, session
    ) == part
    assert read_accessoryparts(
        bike_type.id, accessory_component.id, session
    ) == [part]
    assert read_all_accessoryparts(session) == [part]


def test_update_accessory_part(session, component):
    bike_type, accessory_component = component
    part = create_accessory_part(
        bike_type.id,
        accessory_component.id,
        AccessoryPartInput(name="Dynamos"),
        session,
    )

    updated = update_accessorypart(
        bike_type.id,
        accessory_component.id,
        part.id,
        AccessoryPartInput(name="Batteries"),
        session,
    )

    assert updated.name == "Batteries"


def test_delete_accessory_part(session, component):
    bike_type, accessory_component = component
    part = create_accessory_part(
        bike_type.id,
        accessory_component.id,
        AccessoryPartInput(name="Dynamos"),
        session,
    )

    delete_accessorypart(
        bike_type.id, accessory_component.id, part.id, session
    )

    assert read_accessoryparts(
        bike_type.id, accessory_component.id, session
    ) == []
    assert read_all_accessoryparts(session) == []


def test_accessory_part_requires_existing_hierarchy(session):
    with pytest.raises(HTTPException) as error:
        read_accessorypart(999, 1, 1, session)
    assert error.value.status_code == 404

    with pytest.raises(HTTPException) as error:
        create_accessory_part(
            999,
            1,
            AccessoryPartInput(name="Missing"),
            session,
        )
    assert error.value.status_code == 404


def test_accessory_part_rejects_unknown_part(session, component):
    bike_type, accessory_component = component

    with pytest.raises(HTTPException) as error:
        read_accessorypart(
            bike_type.id, accessory_component.id, 999, session
        )

    assert error.value.status_code == 404

