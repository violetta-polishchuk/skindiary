"""Database tables (SQLAlchemy ORM models)."""

import enum
from datetime import date, datetime

from sqlalchemy import Date, DateTime, Enum, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Role(str, enum.Enum):
    user = "user"
    admin = "admin"


class ProductType(str, enum.Enum):
    cleanser = "cleanser"
    toner = "toner"
    serum = "serum"
    moisturizer = "moisturizer"
    sunscreen = "sunscreen"
    mask = "mask"
    other = "other"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[Role] = mapped_column(Enum(Role, name="role"), default=Role.user)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    products: Mapped[list["Product"]] = relationship(
        back_populates="owner", cascade="all, delete-orphan"
    )


class Product(Base):
    """A product on a user's shelf (SD-3, SD-4, SD-5)."""

    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    name: Mapped[str] = mapped_column(String(200))
    brand: Mapped[str | None] = mapped_column(String(100), nullable=True)
    type: Mapped[ProductType] = mapped_column(Enum(ProductType, name="product_type"))
    opened_on: Mapped[date] = mapped_column(Date)
    months_after_opening: Mapped[int] = mapped_column(Integer)  # "PAO" symbol, e.g. 12M

    owner: Mapped[User] = relationship(back_populates="products")
