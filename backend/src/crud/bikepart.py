from typing import Annotated

from fastapi import Depends, HTTPException
from sqlmodel import Session, select

from src.utils.database import get_session
from src.utils.logging import log_print, log_exception
from src.models.biketype import BikeType
from src.models.bikecomponent import BikeComponent
from src.models.bikepart import BikePart, BikePartInput

SessionDependency = Annotated[Session, Depends(get_session)]

# Logs
msg_object_type = "bike part"

# Create a bike part for a specific bike component within a bike type


def create_bikepart(biketype_id: int, bikecomponent_id: int, input: BikePartInput, session: SessionDependency) -> BikePart:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)  # Get bike type by ID
    if not biketype:  # If not found
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )

    # Then check if bike component exists
    bikecomponent = session.get(BikeComponent, bikecomponent_id)
    if not bikecomponent:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=bikecomponent_id)
        )

    # Verify that the bike component belongs to the specified bike type
    if bikecomponent not in biketype.bikecomponents:
        raise HTTPException(
            status_code=404, detail=f"Bike component {bikecomponent_id} not found in bike type {biketype_id}"
        )

    # Create the bike part
    bikepart = BikePart.model_validate(input)
    bikecomponent.bikeparts.append(bikepart)
    session.commit()
    session.refresh(bikepart)
    log_print("create", obj_type=msg_object_type)
    return bikepart

# Read a bike part for a specific bike component within a bike type


def read_bikepart(biketype_id: int, bikecomponent_id: int, bikepart_id: int, session: SessionDependency) -> BikePart:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)
    if not biketype:
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )

    # Then check if bike component exists
    bikecomponent = session.get(BikeComponent, bikecomponent_id)
    if not bikecomponent:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=bikecomponent_id)
        )

    # Verify that the bike component belongs to the specified bike type
    if bikecomponent not in biketype.bikecomponents:
        raise HTTPException(
            status_code=404, detail=f"Bike component {bikecomponent_id} not found in bike type {biketype_id}"
        )

    # Then get the bike part
    bikepart = session.get(BikePart, bikepart_id)
    if not bikepart:
        raise HTTPException(
            status_code=404, detail=log_exception("part", obj_id=bikepart_id)
        )

    # Verify that the bike part belongs to the specified bike component
    if bikepart not in bikecomponent.bikeparts:
        raise HTTPException(
            status_code=404, detail=f"Bike part {bikepart_id} not found in bike component {bikecomponent_id}"
        )

    log_print("read", obj_id=bikepart_id, obj_type=msg_object_type)
    return bikepart

# Read all bike parts for a specific bike component within a bike type


def read_bikeparts(biketype_id: int, bikecomponent_id: int, session: SessionDependency) -> list:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)  # Get bike type by ID
    if not biketype:
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )

    # Then check if bike component exists
    # Get bike component by ID
    bikecomponent = session.get(BikeComponent, bikecomponent_id)
    if not bikecomponent:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=bikecomponent_id)
        )

    # Verify that the bike component belongs to the specified bike type
    if bikecomponent not in biketype.bikecomponents:  # Check relationship
        raise HTTPException(
            status_code=404, detail=f"Bike component {bikecomponent_id} not found in bike type {biketype_id}"
        )

    # Return bike parts for this bike component
    log_print("read_by_hierarchy", obj_id=bikecomponent_id,
              obj_type=msg_object_type)
    return bikecomponent.bikeparts


# Read all bike parts


def read_all_bikeparts(session: SessionDependency) -> list[BikePart]:
    statement = select(BikePart)
    bikeparts = session.exec(statement).all()
    log_print("read_all", obj_type=msg_object_type)
    return list(bikeparts)


# Update bike part for a specific bike component within a bike type


def update_bikepart(biketype_id: int, bikecomponent_id: int, bikepart_id: int, input: BikePartInput, session: SessionDependency) -> BikePart:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)
    if not biketype:
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )

    # Then check if bike component exists
    bikecomponent = session.get(BikeComponent, bikecomponent_id)
    if not bikecomponent:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=bikecomponent_id)
        )

    # Verify that the bike component belongs to the specified bike type
    if bikecomponent not in biketype.bikecomponents:
        raise HTTPException(
            status_code=404, detail=f"Bike component {bikecomponent_id} not found in bike type {biketype_id}"
        )

    # Then get the bike part
    bikepart = session.get(BikePart, bikepart_id)
    if not bikepart:
        raise HTTPException(
            status_code=404, detail=log_exception("part", obj_id=bikepart_id)
        )

    # Verify that the part belongs to the specified bike component
    if bikepart not in bikecomponent.bikeparts:
        raise HTTPException(
            status_code=404, detail=f"Bike part {bikepart_id} not found in bike component {bikecomponent_id}"
        )

    # Update the bike part
    bikepart.name = input.name
    session.commit()
    session.refresh(bikepart)
    log_print("update", obj_id=bikepart_id, obj_type=msg_object_type)
    return bikepart

# Delete bike part for a specific bike component within a bike type


def delete_bikepart(biketype_id: int, bikecomponent_id: int, bikepart_id: int, session: SessionDependency) -> None:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)
    if not biketype:
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )

    # Then check if bike component exists
    bikecomponent = session.get(BikeComponent, bikecomponent_id)
    if not bikecomponent:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=bikecomponent_id)
        )

    # Verify that the bike component belongs to the specified bike type
    if bikecomponent not in biketype.bikecomponents:
        raise HTTPException(
            status_code=404, detail=f"Bike component {bikecomponent_id} not found in bike type {biketype_id}"
        )

    # Then get the bike part
    bikepart = session.get(BikePart, bikepart_id)
    if not bikepart:
        raise HTTPException(
            status_code=404, detail=log_exception("part", obj_id=bikepart_id)
        )

    # Verify that the bike part belongs to the specified bike component
    if bikepart not in bikecomponent.bikeparts:
        raise HTTPException(
            status_code=404, detail=f"Bike part {bikepart_id} not found in bike component {bikecomponent_id}"
        )

    # Delete the bike part
    session.delete(bikepart)
    session.commit()
    log_print("delete", obj_id=bikepart_id, obj_type=msg_object_type)


# Search bike parts by name (case-insensitive)

def search_bikeparts_by_name(name: str, session: SessionDependency) -> list[BikePart]:
    statement = select(BikePart).where(BikePart.name.ilike(f"%{name}%"))
    bikeparts = session.exec(statement).all()
    log_print("search", obj_type=msg_object_type)
    return list(bikeparts)
