from typing import Annotated

from fastapi import Depends, HTTPException
from sqlmodel import Session, select

from src.utils.database import get_session
from src.utils.logging import log_print, log_exception

from src.models.accessorypart import AccessoryPart
from src.models.accessoryproduct import AccessoryProduct, AccessoryProductInput

SessionDependency = Annotated[Session, Depends(get_session)]

# Logs
msg_object_type = "accessory product"

# Create


def create_accessory_product(
    accessorypart_id: int, input: AccessoryProductInput, session: Session
) -> AccessoryProduct:
    accessorypart = session.get(AccessoryPart, accessorypart_id)
    if accessorypart:
        accessoryproduct = AccessoryProduct.model_validate(input)
        accessorypart.accessoryproducts.append(accessoryproduct)
        session.add(accessorypart)
        session.commit()
        session.refresh(accessoryproduct)
        log_print("create", obj_type=msg_object_type)
        return accessoryproduct
    else:
        raise HTTPException(
            status_code=404, detail=f"Accessory part {accessorypart_id} not found")


def read_all_accessoryproducts(source: str | None = None,
                               session: Session = Depends(get_session)) -> list:
    query = select(AccessoryProduct)
    if source:
        query = query.where(AccessoryProduct.source == source)
    log_print("read_all", obj_type=msg_object_type)
    return session.exec(query).all()


def read_accessoryproducts_for_part(part_id: int, session: SessionDependency) -> list[AccessoryProduct]:
    accessorypart = session.get(AccessoryPart, part_id)
    if not accessorypart:
        raise HTTPException(
            status_code=404, detail=f"Accessory part {part_id} not found"
        )

    log_print("read_by_part", obj_id=part_id, obj_type=msg_object_type)
    return list(accessorypart.accessoryproducts)


def read_accessoryproduct(part_id: int, product_id: int, session: SessionDependency) -> AccessoryProduct:
    # Get the accessory part and product, and check if the product belongs to the part
    accessorypart = session.get(AccessoryPart, part_id)
    if not accessorypart:
        raise HTTPException(
            status_code=404, detail=f"Accessory part {part_id} not found"
        )
    # Get the accessory product
    accessoryproduct = session.get(AccessoryProduct, product_id)
    if not accessoryproduct:
        raise HTTPException(
            status_code=404, detail=f"Accessory product {product_id} not found"
        )
    # Check if the accessory product belongs to the accessory part
    if accessoryproduct not in accessorypart.accessoryproducts:
        raise HTTPException(
            status_code=404, detail=f"Accessory product {product_id} not found in accessory part {part_id}"
        )
    # Log and return the accessory product
    log_print("read", obj_id=product_id, obj_type=msg_object_type)
    return accessoryproduct


def update_accessoryproduct(part_id: int, product_id: int, input: AccessoryProductInput, session: SessionDependency) -> AccessoryProduct:
    accessorypart = session.get(AccessoryPart, part_id)
    # Check if the accessory part and product exist
    if not accessorypart:
        raise HTTPException(
            status_code=404, detail=f"Accessory part {part_id} not found"
        )
    # Get the accessory product
    accessoryproduct = session.get(AccessoryProduct, product_id)
    if not accessoryproduct:
        raise HTTPException(
            status_code=404, detail=f"Accessory product {product_id} not found"
        )
    # Check if the accessory product belongs to the accessory part
    if accessoryproduct not in accessorypart.accessoryproducts:
        raise HTTPException(
            status_code=404, detail=f"Accessory product {product_id} not found in accessory part {part_id}"
        )

    
    accessoryproduct_data = input.model_dump(exclude_unset=True)
    for key, value in accessoryproduct_data.items():
        setattr(accessoryproduct, key, value)

    session.add(accessoryproduct)
    session.commit()
    session.refresh(accessoryproduct)

    log_print("update", obj_id=product_id, obj_type=msg_object_type)
    return accessoryproduct
