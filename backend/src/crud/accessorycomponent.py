from typing import Annotated

from fastapi import Depends, HTTPException
from sqlmodel import Session

from src.utils.database import get_session
from src.utils.logging import log_print, log_exception
from src.models.biketype import BikeType
from src.models.accessorycomponent import AccessoryComponent, AccessoryComponentInput

SessionDependency = Annotated[Session, Depends(get_session)]

# Logs
msg_object_type = "accessory component"


# Create an accessory component under a bike type


def create_accessory_component(biketype_id: int, input: AccessoryComponentInput, session: Session) -> AccessoryComponent:
    biketype = session.get(BikeType, biketype_id)
    if biketype:
        accessorycomponent = AccessoryComponent.model_validate(input)
        biketype.accessorycomponents.append(accessorycomponent)
        session.commit()
        session.refresh(accessorycomponent)
        log_print("create", obj_type=msg_object_type)
        return accessorycomponent
    else:
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )

# Read an accessory component by ID


def read_accessorycomponent(accessorycomponent_id: int, session: SessionDependency) -> AccessoryComponent:
    accessorycomponent = session.get(
        AccessoryComponent, accessorycomponent_id)  # Get the accessory component
    if accessorycomponent:  # If accessory component exists
        # Log the read action
        log_print("read", obj_id=accessorycomponent_id, obj_type=msg_object_type)
        return accessorycomponent
    else:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=accessorycomponent_id))

# Read an accessory component by ID under bike type's ID


def read_accessorycomponent_by_biketype(biketype_id: int, accessorycomponent_id: int, session: SessionDependency) -> AccessoryComponent:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)  # Get the bike type
    if not biketype:  # If bike type does not exist, raise exception
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )
    # Now check if accessory component exists under this bike type
    accessorycomponent = session.get(AccessoryComponent, accessorycomponent_id)  # Get the accessory component
    # Verify that the accessory component belongs to the specified bike type
    if accessorycomponent and accessorycomponent in biketype.accessorycomponents:
        log_print("read", obj_type=msg_object_type, obj_id=accessorycomponent_id)
        return accessorycomponent
    else:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=accessorycomponent_id)
        )


# Read all accessory components under a bike type


def read_all_accessorycomponents_by_biketype(biketype_id: int, session: SessionDependency) -> list:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)  # Get the bike type
    if not biketype:  # If bike type does not exist, raise exception
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )
    # Return accessory components for this bike type
    log_print("read_all", obj_type=msg_object_type, obj_id=biketype_id)
    return biketype.accessorycomponents


def update_accessorycomponent_by_biketype(biketype_id: int, accessorycomponent_id: int, input: AccessoryComponentInput, session: SessionDependency) -> AccessoryComponent:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)  # Get the bike type
    if not biketype:  # If bike type does not exist, raise exception
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )
    # Now check if accessory component exists under this bike type
    accessorycomponent = session.get(AccessoryComponent, accessorycomponent_id)  # Get the accessory component
    # Verify that the accessory component belongs to the specified bike type
    if accessorycomponent and accessorycomponent in biketype.accessorycomponents:
        # Update the accessory component with new input data
        for key, value in input.model_dump(exclude_unset=True).items():
            setattr(accessorycomponent, key, value)
        session.commit()
        session.refresh(accessorycomponent)
        log_print("update", obj_type=msg_object_type, obj_id=accessorycomponent_id)
        return accessorycomponent
    else:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=accessorycomponent_id)
        )

def delete_accessorycomponent_by_biketype(biketype_id: int, accessorycomponent_id: int, session: SessionDependency) -> None:
    # First check if biketype exists
    biketype = session.get(BikeType, biketype_id)  # Get the bike type
    if not biketype:  # If bike type does not exist, raise exception
        raise HTTPException(
            status_code=404, detail=log_exception("type", obj_id=biketype_id)
        )
    # Now check if accessory component exists under this bike type
    accessorycomponent = session.get(AccessoryComponent, accessorycomponent_id)  # Get the accessory component
    # Verify that the accessory component belongs to the specified bike type
    if accessorycomponent and accessorycomponent in biketype.accessorycomponents:
        session.delete(accessorycomponent)
        session.commit()
        log_print("delete", obj_type=msg_object_type, obj_id=accessorycomponent_id)
        return None
    else:
        raise HTTPException(
            status_code=404, detail=log_exception("component", obj_id=accessorycomponent_id)
        )