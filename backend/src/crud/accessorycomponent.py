from typing import Annotated

from fastapi import Depends, HTTPException
from sqlmodel import Session

from src.utils.database import get_session
from src.utils.logging import log_print, log_exception
from src.models.biketype import BikeType
from src.models.accessorycomponent import (AccessoryComponent, AccessoryComponentInput)

SessionDependency = Annotated[Session, Depends(get_session)]

# Logs
msg_object_type = "accessory component"


# def read_accessory_categories(session: Session) -> list[AccessoryCategory]:
#     return list(session.exec(select(AccessoryCategory).order_by(AccessoryCategory.id)).all())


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


# def read_accessory_types(category_id: int, session: Session) -> list[AccessoryType]:
#     category = session.get(AccessoryCategory, category_id)
#     if not category:
#         raise HTTPException(
#             status_code=404, detail=f"Accessory category {category_id} not found")
#     return list(session.exec(
#         select(AccessoryType)
#         .where(AccessoryType.category_id == category_id)
#         .order_by(AccessoryType.id)
#     ).all())


# def create_accessory_type(
#     category_id: int, input: AccessoryTypeInput, session: Session
# ) -> AccessoryType:
#     category = session.get(AccessoryCategory, category_id)
#     if not category:
#         raise HTTPException(
#             status_code=404, detail=f"Accessory category {category_id} not found")
#     name = input.name.strip()
#     if not name:
#         raise HTTPException(
#             status_code=422, detail="Accessory type name cannot be empty")
#     accessory_type = AccessoryType(name=name, category_id=category_id)
#     session.add(accessory_type)
#     session.commit()
#     session.refresh(accessory_type)
#     return accessory_type
