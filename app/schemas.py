"""Request and response shapes (Pydantic). These also generate the Swagger docs."""

from datetime import date

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.models import ProductType, Role


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, examples=["secret123"])


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    role: Role


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ProductBase(BaseModel):
    name: str = Field(min_length=1, max_length=200, examples=["Gentle Cleanser"])
    brand: str | None = Field(default=None, max_length=100, examples=["CeraVe"])
    type: ProductType
    opened_on: date = Field(examples=["2026-12-01"])
    months_after_opening: int = Field(ge=1, le=60, examples=[12])


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    """All fields optional: only the fields you send are changed."""

    name: str | None = Field(default=None, min_length=1, max_length=200)
    brand: str | None = Field(default=None, max_length=100)
    type: ProductType | None = None
    opened_on: date | None = None
    months_after_opening: int | None = Field(default=None, ge=1, le=60)


class ProductOut(ProductBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    expires_on: date
    status: str  # "ok", "expires_soon" or "expired"
