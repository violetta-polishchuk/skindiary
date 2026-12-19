"""The user's product shelf (SD-3, SD-4, SD-5)."""

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.expiry import expiry_date, expiry_status
from app.models import Product, User
from app.schemas import ProductCreate, ProductOut, ProductUpdate

router = APIRouter(prefix="/products", tags=["Product shelf"])


def to_out(product: Product) -> ProductOut:
    expires_on = expiry_date(product.opened_on, product.months_after_opening)
    return ProductOut(
        id=product.id,
        name=product.name,
        brand=product.brand,
        type=product.type,
        opened_on=product.opened_on,
        months_after_opening=product.months_after_opening,
        expires_on=expires_on,
        status=expiry_status(expires_on),
    )


def get_own_product(product_id: int, user: User, db: Session) -> Product:
    product = db.get(Product, product_id)
    if product is None or product.owner_id != user.id:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.get("", response_model=list[ProductOut])
def list_products(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """SD-5: my shelf, with expiry date and status (ok / expires_soon / expired)."""
    products = db.scalars(
        select(Product).where(Product.owner_id == user.id).order_by(Product.id)
    ).all()
    return [to_out(p) for p in products]


@router.post("", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def add_product(
    data: ProductCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    """SD-3: add a product to my shelf."""
    product = Product(owner_id=user.id, **data.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return to_out(product)


@router.patch("/{product_id}", response_model=ProductOut)
def update_product(
    product_id: int,
    data: ProductUpdate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """SD-4: change a product on my shelf."""
    product = get_own_product(product_id, user, db)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(product, field, value)
    db.commit()
    db.refresh(product)
    return to_out(product)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(
    product_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    """SD-4: remove a product from my shelf."""
    product = get_own_product(product_id, user, db)
    db.delete(product)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
