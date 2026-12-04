"""store visibility for each dashboard financial card

Revision ID: 20261204_0055
Revises: 20261204_0054
"""

from alembic import op
import sqlalchemy as sa


revision = "20261204_0055"
down_revision = "20261204_0054"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("usuarios", sa.Column("dashboard_visibilidade", sa.JSON(), nullable=False, server_default=sa.text("'{}'")))
    op.alter_column("usuarios", "dashboard_visibilidade", server_default=None)


def downgrade() -> None:
    op.drop_column("usuarios", "dashboard_visibilidade")
