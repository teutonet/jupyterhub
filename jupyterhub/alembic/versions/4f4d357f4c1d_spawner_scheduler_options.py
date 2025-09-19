"""spawner.scheduler_options

Revision ID: 4f4d357f4c1d
Revises: 4621fec11365
Create Date: 2025-09-19 14:47:00.117791

"""

# revision identifiers, used by Alembic.
revision = '4f4d357f4c1d'
down_revision = '4621fec11365'
branch_labels = None
depends_on = None

from alembic import op
import sqlalchemy as sa

from jupyterhub.orm import JSONDict

def upgrade():
    op.add_column('spawners', sa.Column('scheduler_options', JSONDict, nullable=True))


def downgrade():
    op.drop_column('spawners', 'scheduler_options')
