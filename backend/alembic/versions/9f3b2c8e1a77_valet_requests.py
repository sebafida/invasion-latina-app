"""Valet (voiturier) requests table

Revision ID: 9f3b2c8e1a77
Revises: 7c1a9e2b4d55
Create Date: 2026-11-30 14:30:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9f3b2c8e1a77'
down_revision: Union[str, Sequence[str], None] = '7c1a9e2b4d55'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'valet_requests',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('user_id', sa.String(length=36), nullable=False),
        sa.Column('event_id', sa.String(length=36), nullable=False),
        sa.Column('plate', sa.String(length=20), nullable=False),
        sa.Column('car_model', sa.String(length=100), nullable=False),
        sa.Column('passengers', sa.Integer(), nullable=False),
        sa.Column('slot_start', sa.DateTime(timezone=True), nullable=False),
        sa.Column('status', sa.String(length=30), nullable=True),
        sa.Column('valet_message', sa.Text(), nullable=True),
        sa.Column('proposed_slot_start', sa.DateTime(timezone=True), nullable=True),
        sa.Column('handled_by', sa.String(length=36), nullable=True),
        sa.Column('retrieval_requested_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('retrieval_eta_minutes', sa.Integer(), nullable=True),
        sa.Column('retrieval_message', sa.Text(), nullable=True),
        sa.Column('retrieval_answered_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index('ix_valet_requests_user_id', 'valet_requests', ['user_id'])
    op.create_index('ix_valet_requests_event_id', 'valet_requests', ['event_id'])
    op.create_index('ix_valet_requests_slot_start', 'valet_requests', ['slot_start'])
    op.create_index('ix_valet_requests_status', 'valet_requests', ['status'])
    op.create_index('ix_valet_event_slot', 'valet_requests', ['event_id', 'slot_start'])
    op.add_column('app_settings', sa.Column('valet_enabled', sa.Boolean(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('app_settings', 'valet_enabled')
    op.drop_index('ix_valet_event_slot', table_name='valet_requests')
    op.drop_index('ix_valet_requests_status', table_name='valet_requests')
    op.drop_index('ix_valet_requests_slot_start', table_name='valet_requests')
    op.drop_index('ix_valet_requests_event_id', table_name='valet_requests')
    op.drop_index('ix_valet_requests_user_id', table_name='valet_requests')
    op.drop_table('valet_requests')
