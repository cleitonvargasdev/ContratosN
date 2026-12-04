"""store dashboard value visibility per user

Revision ID: 20261204_0054
Revises: 20261021_0053
"""

from alembic import op
import sqlalchemy as sa


revision = "20261204_0054"
down_revision = "20261021_0053"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("usuarios", sa.Column("dashboard_valores_visiveis", sa.Boolean(), nullable=False, server_default=sa.true()))
    op.alter_column("usuarios", "dashboard_valores_visiveis", server_default=None)


def downgrade() -> None:
    op.drop_column("usuarios", "dashboard_valores_visiveis")
