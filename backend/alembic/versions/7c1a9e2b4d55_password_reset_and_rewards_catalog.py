"""Password reset codes + rewards catalog

Revision ID: 7c1a9e2b4d55
Revises: 0578f58cb790
Create Date: 2026-11-30 12:30:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7c1a9e2b4d55'
down_revision: Union[str, Sequence[str], None] = '0578f58cb790'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('users', sa.Column('reset_code', sa.String(length=10), nullable=True))
    op.add_column('users', sa.Column('reset_code_expires', sa.DateTime(timezone=True), nullable=True))
    op.add_column('app_settings', sa.Column('rewards_catalog', sa.JSON(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('app_settings', 'rewards_catalog')
    op.drop_column('users', 'reset_code_expires')
    op.drop_column('users', 'reset_code')
