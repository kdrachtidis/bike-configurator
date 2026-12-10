from typing import Annotated

from fastapi import Depends, APIRouter, status
from sqlmodel import Session

from src.views.user import get_current_user
from src.utils.database import get_session
from src.utils.openapi_desc import AccessoryComponentsMessages
from src.models.user import User
from src.crud.accessorycomponent import create_accessory_component, read_accessorycomponent_by_biketype, read_accessorycomponent, read_all_accessorycomponents_by_biketype, update_accessorycomponent_by_biketype, delete_accessorycomponent_by_biketype
from src.models.accessorycomponent import AccessoryComponent, AccessoryComponentInput, AccessoryComponentOutput

router = APIRouter()
SessionDependency = Annotated[Session, Depends(get_session)]
swagger_desc = AccessoryComponentsMessages()

# Create an accessory component


@router.post("/biketypes/{type_id}/accessorycomponents/", response_model=AccessoryComponent, tags=[swagger_desc.tags], description=swagger_desc.description_create, status_code=status.HTTP_201_CREATED)
def post_accessory_component(type_id: int, input: AccessoryComponentInput, session: SessionDependency, user: User = Depends(get_current_user)) -> AccessoryComponent:
    return create_accessory_component(biketype_id=type_id, input=input, session=session)

# Read an accessory component


@router.get("/accessorycomponents/{component_id}", response_model=AccessoryComponentOutput, tags=[swagger_desc.tags], description=swagger_desc.description_read)
def read_an_accessory_component(component_id: int, session: SessionDependency) -> AccessoryComponent:
    return read_accessorycomponent(accessorycomponent_id=component_id, session=session)

# Read an accessory component by hierarchy

@router.get("/biketypes/{type_id}/accessorycomponents/{component_id}", response_model=AccessoryComponentOutput, tags=[swagger_desc.tags], description=swagger_desc.description_read, status_code=status.HTTP_200_OK)
def get_accessory_component(type_id: int, component_id: int, session: SessionDependency) -> AccessoryComponent:
    return read_accessorycomponent_by_biketype(biketype_id=type_id, accessorycomponent_id=component_id, session=session)

# Read all accessory components by hierarchy

@router.get("/biketypes/{type_id}/accessorycomponents", tags=[swagger_desc.tags], description=swagger_desc.description_read_all)
def read_all_accessory_components_by_biketype(type_id: int, session: SessionDependency) -> list:
    return read_all_accessorycomponents_by_biketype(biketype_id=type_id, session=session)

# Update an accessory component by hierarchy

@router.put("/biketypes/{type_id}/accessorycomponents/{component_id}", response_model=AccessoryComponent, tags=[swagger_desc.tags], description=swagger_desc.description_update, status_code=status.HTTP_200_OK)
def update_accessory_component(type_id: int, component_id: int, new_accessorycomponent: AccessoryComponentInput, session: SessionDependency, user: User = Depends(get_current_user)) -> AccessoryComponent:
    return update_accessorycomponent_by_biketype(biketype_id=type_id, accessorycomponent_id=component_id, input=new_accessorycomponent, session=session)

# Delete an accessory component by hierarchy

@router.delete("/biketypes/{type_id}/accessorycomponents/{component_id}", tags=[swagger_desc.tags], description=swagger_desc.description_delete, status_code=status.HTTP_204_NO_CONTENT)
def delete_accessory_component(type_id: int, component_id: int, session: SessionDependency, user: User = Depends(get_current_user)) -> None:
    return delete_accessorycomponent_by_biketype(biketype_id=type_id, accessorycomponent_id=component_id, session=session)