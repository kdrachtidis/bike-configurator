from typing import Annotated

from fastapi import Depends, APIRouter, status
from sqlmodel import Session

from src.views.user import get_current_user
from src.utils.database import get_session
from src.utils.openapi_desc import AccessoryComponentsMessages
from src.models.user import User
from src.crud.accessorycomponent import create_accessory_component
from src.models.accessorycomponent import AccessoryComponent, AccessoryComponentInput, AccessoryComponentOutput

router = APIRouter()
SessionDependency = Annotated[Session, Depends(get_session)]
swagger_desc = AccessoryComponentsMessages()

# Create an accessory component


@router.post("/biketypes/{type_id}/accessorycomponents/", response_model=AccessoryComponent, tags=[swagger_desc.tags], description=swagger_desc.description_create, status_code=status.HTTP_201_CREATED)
def post_accessory_component(type_id: int, input: AccessoryComponentInput, session: SessionDependency, user: User = Depends(get_current_user)) -> AccessoryComponent:
    return create_accessory_component(biketype_id=type_id, input=input, session=session)
