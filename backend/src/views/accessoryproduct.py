from typing import Annotated

from fastapi import Depends, HTTPException, APIRouter, status
from sqlmodel import Session, select

from src.views.user import get_current_user
from src.utils.database import get_session
from src.utils.openapi_desc import AccessoryProductsMessages
from src.models.user import User
from src.crud.accessoryproduct import create_accessory_product, read_all_accessoryproducts, read_accessoryproducts_for_part, read_accessoryproduct, update_accessoryproduct, delete_accessoryproduct
from src.models.accessoryproduct import AccessoryProduct, AccessoryProductOutput, AccessoryProductInput

router = APIRouter()
SessionDependency = Annotated[Session, Depends(get_session)]
swagger_desc = AccessoryProductsMessages()

# Create an accessory product assigned to an accessory part


@router.post("/accessoryparts/{part_id}/accessoryproducts/", response_model=AccessoryProduct, tags=[swagger_desc.tags], description=swagger_desc.description_create, status_code=status.HTTP_201_CREATED)
def post_accessory_product(part_id: int, input: AccessoryProductInput, session: SessionDependency, user: User = Depends(get_current_user)) -> AccessoryProduct:
    return create_accessory_product(accessorypart_id=part_id, input=input, session=session)

# Read all accessory products


@router.get("/accessoryproducts/", tags=[swagger_desc.tags], description=swagger_desc.description_read_all, response_model=list[AccessoryProductOutput], status_code=status.HTTP_200_OK)
def get_accessory_products(source: str | None = None, session: Session = Depends(get_session)) -> list:
    return read_all_accessoryproducts(source=source, session=session)

# Read accessory products for a specific accessory part


@router.get("/accessoryparts/{part_id}/accessoryproducts/", response_model=list[AccessoryProductOutput], tags=[swagger_desc.tags], description=swagger_desc.description_read_all, status_code=status.HTTP_200_OK)
def get_accessory_products_for_part(part_id: int, session: SessionDependency) -> list[AccessoryProduct]:
    return read_accessoryproducts_for_part(accessorypart_id=part_id, session=session)

# read an accessory product


@router.get("/accessoryparts/{part_id}/accessoryproducts/{product_id}", response_model=AccessoryProductOutput, tags=[swagger_desc.tags], description=swagger_desc.description_read, status_code=status.HTTP_200_OK)
def get_accessory_product(part_id: int, product_id: int, session: SessionDependency) -> AccessoryProduct:
    return read_accessoryproduct(part_id=part_id, product_id=product_id, session=session)


# Update an accessory product
@router.put("/accessoryparts/{part_id}/accessoryproducts/{product_id}", response_model=AccessoryProductOutput, tags=[swagger_desc.tags], description=swagger_desc.description_update, status_code=status.HTTP_200_OK)
def put_accessory_product(part_id: int, product_id: int, input: AccessoryProductInput, session: SessionDependency, user: User = Depends(get_current_user)) -> AccessoryProduct:
    return update_accessoryproduct(accessorypart_id=part_id, product_id=product_id, input=input, session=session)

# Delete an accessory product


@router.delete("/accessoryparts/{part_id}/accessoryproducts/{product_id}", tags=[swagger_desc.tags], description=swagger_desc.description_delete, status_code=status.HTTP_204_NO_CONTENT)
def delete_accessory_product(part_id: int, product_id: int, session: SessionDependency, user: User = Depends(get_current_user)) -> None:
    return delete_accessoryproduct(accessorypart_id=part_id, product_id=product_id, session=session)
