from typing import Annotated

from fastapi import Depends, HTTPException
from requests import session
from sqlmodel import Session, select

from src.utils.database import get_session
from src.utils.logging import log_print, log_exception
from src.models.biketype import BikeType
from src.models.accessorycomponent import AccessoryComponent
from src.models.accessorypart import AccessoryPart, AccessoryPartInput

SessionDependency = Annotated[Session, Depends(get_session)]

# Logs
msg_object_type = "accessory part"

# Create an accessory part for a specific accessory component within a bike type


def create_accessory_part(biketype_id: int, accessorycomponent_id: int, input: AccessoryPartInput, session: SessionDependency) -> AccessoryPart:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)
    if not biketype:
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )

    # Then check if accessory component exists
    accessorycomponent = session.get(AccessoryComponent, accessorycomponent_id)
    if not accessorycomponent:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=accessorycomponent_id)
        )

    # Verify that the accessory component belongs to the specified bike type
    if accessorycomponent not in biketype.accessorycomponents:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=accessorycomponent_id)
        )

    # Create the accessory part
    accessorypart = AccessoryPart.model_validate(input)
    accessorycomponent.accessoryparts.append(accessorypart)
    session.commit()
    session.refresh(accessorypart)
    log_print("create", obj_type=msg_object_type)
    return accessorypart

# Read an accessory part for a specific accessory component within a bike type


def read_accessorypart(biketype_id: int, accessorycomponent_id: int, accessorypart_id: int, session: SessionDependency) -> AccessoryPart:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)
    if not biketype:
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )

    # Get the accessory component and part, and check if the part belongs to the component
    accessorycomponent = session.get(AccessoryComponent, accessorycomponent_id)
    if not accessorycomponent:
        raise HTTPException(
            status_code=404, detail=f"Accessory component {accessorycomponent_id} not found"
        )

    # Verify that the accessory component belongs to the specified bike type
    if accessorycomponent not in biketype.accessorycomponents:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=accessorycomponent_id)
        )

    # Get the accessory part and check if it belongs to the accessory component
    accessorypart = session.get(AccessoryPart, accessorypart_id)
    if not accessorypart:
        raise HTTPException(
            status_code=404, detail=log_exception("part", obj_id=accessorypart_id)
        )

    # Verify that the accessory part belongs to the specified accessory component
    if accessorypart not in accessorycomponent.accessoryparts:
        raise HTTPException(
            status_code=404, detail=log_exception("part", obj_id=accessorypart_id)
        )

    log_print("read_by_part", obj_id=accessorypart_id, obj_type=msg_object_type)
    return accessorypart

# Read all accessory parts for a given accessory component within a bike type


def read_accessoryparts(biketype_id: int, accessorycomponent_id: int, session: SessionDependency) -> list[AccessoryPart]:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)
    if not biketype:
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )

    # Get the accessory component and check if it belongs to the specified bike type
    accessorycomponent = session.get(AccessoryComponent, accessorycomponent_id)
    if not accessorycomponent:
        raise HTTPException(
            status_code=404, detail=f"Accessory component {accessorycomponent_id} not found"
        )

    # Verify that the accessory component belongs to the specified bike type
    if accessorycomponent not in biketype.accessorycomponents:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=accessorycomponent_id)
        )

    # Return the list of accessory parts for the accessory component
    log_print("read_by_component", obj_id=accessorycomponent_id,
              obj_type=msg_object_type)
    return list(accessorycomponent.accessoryparts)


# Read all accessory parts, regardless of bike type or accessory component


def read_all_accessoryparts(session: SessionDependency) -> list[AccessoryPart]:
    statement = select(AccessoryPart)
    accessoryparts = session.exec(statement).all()
    log_print("read_all", obj_type=msg_object_type)
    return list(accessoryparts)

# Update an accessory part for a specific accessory component within a bike type


def update_accessorypart(biketype_id: int, accessorycomponent_id: int, accessorypart_id: int, input: AccessoryPartInput, session: SessionDependency) -> AccessoryPart:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)
    if not biketype:
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )

    # Get the accessory component and part, and check if the part belongs to the component
    accessorycomponent = session.get(AccessoryComponent, accessorycomponent_id)
    if not accessorycomponent:
        raise HTTPException(
            status_code=404, detail=f"Accessory component {accessorycomponent_id} not found"
        )

    # Verify that the accessory component belongs to the specified bike type
    if accessorycomponent not in biketype.accessorycomponents:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=accessorycomponent_id)
        )

    # Get the accessory part and check if it belongs to the accessory component
    accessorypart = session.get(AccessoryPart, accessorypart_id)
    if not accessorypart:
        raise HTTPException(
            status_code=404, detail=log_exception("part", obj_id=accessorypart_id)
        )

    # Verify that the accessory part belongs to the specified accessory component
    if accessorypart not in accessorycomponent.accessoryparts:
        raise HTTPException(
            status_code=404, detail=log_exception("part", obj_id=accessorypart_id)
        )

    # Update the accessory part with new data
    for key, value in input.model_dump().items():
        setattr(accessorypart, key, value)

    session.commit()
    session.refresh(accessorypart)
    log_print("update", obj_id=accessorypart_id, obj_type=msg_object_type)
    return accessorypart

# Delete an accessory part for a specific accessory component within a bike type


def delete_accessorypart(biketype_id: int, accessorycomponent_id: int, accessorypart_id: int, session: SessionDependency) -> None:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)
    if not biketype:
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )

    # Get the accessory component and part, and check if the part belongs to the component
    accessorycomponent = session.get(AccessoryComponent, accessorycomponent_id)
    if not accessorycomponent:
        raise HTTPException(
            status_code=404, detail=f"Accessory component {accessorycomponent_id} not found"
        )

    # Verify that the accessory component belongs to the specified bike type
    if accessorycomponent not in biketype.accessorycomponents:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=accessorycomponent_id)
        )

    # Get the accessory part and check if it belongs to the accessory component
    accessorypart = session.get(AccessoryPart, accessorypart_id)
    if not accessorypart:
        raise HTTPException(
            status_code=404, detail=log_exception("part", obj_id=accessorypart_id)
        )

    # Verify that the accessory part belongs to the specified accessory component
    if accessorypart not in accessorycomponent.accessoryparts:
        raise HTTPException(
            status_code=404, detail=log_exception("part", obj_id=accessorypart_id)
        )

    # Delete the accessory part
    session.delete(accessorypart)
    session.commit()
    log_print("delete", obj_id=accessorypart_id, obj_type=msg_object_type)
