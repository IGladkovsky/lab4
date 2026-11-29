"""Add CHECK constraints for balance and stock

Revision ID: 89e3617bf9d8
Revises: 
Create Date: 2026-11-29 10:45:07.960548

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '89e3617bf9d8'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute(
        "ALTER TABLE users ADD CONSTRAINT ck_users_balance_non_negative CHECK (balance >= 0)"
    )
    op.execute(
        "ALTER TABLE products ADD CONSTRAINT ck_products_stock_non_negative CHECK (stock >= 0)"
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("ALTER TABLE products DROP CONSTRAINT ck_products_stock_non_negative")
    op.execute("ALTER TABLE users DROP CONSTRAINT ck_users_balance_non_negative")
