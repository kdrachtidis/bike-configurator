from typing import Annotated

from fastapi import Depends, APIRouter, status, HTTPException
from sqlmodel import Session

from src.views.user import get_current_user
from src.utils.database import get_session
from src.utils.openapi_desc import AccessoryPartsMessages
from src.models.user import User
from src.crud.accessorypart import create_accessory_part, read_accessoryparts, read_all_accessoryparts, read_accessorypart, update_accessorypart, delete_accessorypart
from src.models.accessorypart import AccessoryPart, AccessoryPartInput, AccessoryPartOutput

router = APIRouter()
SessionDependency = Annotated[Session, Depends(get_session)]
swagger_desc = AccessoryPartsMessages()

# Create an accessory part for a specific accessory component within a bike type


@router.post("/biketypes/{type_id}/accessorycomponents/{component_id}/accessoryparts/", response_model=AccessoryPart, tags=[swagger_desc.tags], description=swagger_desc.description_create, status_code=status.HTTP_201_CREATED)
def post_accessory_part(type_id: int, component_id: int, input: AccessoryPartInput, session: SessionDependency, user: User = Depends(get_current_user)) -> AccessoryPart:
    return create_accessory_part(biketype_id=type_id, accessorycomponent_id=component_id, input=input, session=session)

# Read an accessory part


@router.get("/accessoryparts", response_model=list[AccessoryPartOutput], tags=[swagger_desc.tags], description=swagger_desc.description_get_component_id, status_code=status.HTTP_200_OK)
def get_all_accessory_parts(session: SessionDependency) -> list[AccessoryPart]:
    return read_all_accessoryparts(session=session)

# Read accessory parts for a specific accessory component within a bike type


@router.get("/biketypes/{type_id}/accessorycomponents/{component_id}/accessoryparts", response_model=list[AccessoryPartOutput], tags=[swagger_desc.tags], description=swagger_desc.description_read_all, status_code=status.HTTP_200_OK)
def get_accessory_parts(type_id: int, component_id: int, session: SessionDependency) -> list[AccessoryPart]:
    return read_accessoryparts(biketype_id=type_id, accessorycomponent_id=component_id, session=session)

# Read an accessory part for a specific accessory component within a bike type


@router.get("/biketypes/{type_id}/accessorycomponents/{component_id}/accessoryparts/{part_id}", response_model=AccessoryPartOutput, tags=[swagger_desc.tags], description=swagger_desc.description_get_component_id, status_code=status.HTTP_200_OK)
def get_accessory_part(type_id: int, component_id: int, part_id: int, session: SessionDependency) -> AccessoryPart:
    return read_accessorypart(biketype_id=type_id, accessorycomponent_id=component_id, accessorypart_id=part_id, session=session)

# Update an accessory part for a specific accessory component within a bike type


@router.put("/biketypes/{type_id}/accessorycomponents/{component_id}/accessoryparts/{part_id}", response_model=AccessoryPart, tags=[swagger_desc.tags], description=swagger_desc.description_update, status_code=status.HTTP_200_OK)
def put_accessory_part(type_id: int, component_id: int, part_id: int, input: AccessoryPartInput, session: SessionDependency, user: User = Depends(get_current_user)) -> AccessoryPart:
    return update_accessorypart(biketype_id=type_id, accessorycomponent_id=component_id, accessorypart_id=part_id, input=input, session=session)

# Delete an accessory part for a specific accessory component within a bike type


@router.delete("/biketypes/{type_id}/accessorycomponents/{component_id}/accessoryparts/{part_id}", tags=[swagger_desc.tags], description=swagger_desc.description_delete, status_code=status.HTTP_204_NO_CONTENT)
def delete_accessory_part(type_id: int, component_id: int, part_id: int, session: SessionDependency, user: User = Depends(get_current_user)) -> None:
    return delete_accessorypart(biketype_id=type_id, accessorycomponent_id=component_id, accessorypart_id=part_id, session=session)
