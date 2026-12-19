"""SD-3: create products table (user's shelf)

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-19
"""

import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None

PRODUCT_TYPES = ("cleanser", "toner", "serum", "moisturizer", "sunscreen", "mask", "other")


def upgrade() -> None:
    op.create_table(
        "products",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "owner_id",
            sa.Integer(),
            sa.ForeignKey("users.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("brand", sa.String(100), nullable=True),
        sa.Column("type", sa.Enum(*PRODUCT_TYPES, name="product_type"), nullable=False),
        sa.Column("opened_on", sa.Date(), nullable=False),
        sa.Column("months_after_opening", sa.Integer(), nullable=False),
    )
    op.create_index("ix_products_owner_id", "products", ["owner_id"])


def downgrade() -> None:
    op.drop_index("ix_products_owner_id", table_name="products")
    op.drop_table("products")
    sa.Enum(name="product_type").drop(op.get_bind(), checkfirst=True)
