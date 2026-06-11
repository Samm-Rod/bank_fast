"""Create column status to table Account

Revision ID: 1a25f0b3f836
Revises: cd0dad826617
Create Date: 2026-06-11 14:14:30.040689

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1a25f0b3f836'
down_revision: Union[str, Sequence[str], None] = 'cd0dad826617'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    accountstatus = sa.Enum('ACTIVE', 'INACTIVE', 'BLOCKED', name='accountstatus')
    accountstatus.create(op.get_bind())
    op.add_column('accounts', sa.Column('status', accountstatus, nullable=False, server_default='ACTIVE'))

def downgrade() -> None:
    op.drop_column('accounts', 'status')
    sa.Enum(name='accountstatus').drop(op.get_bind())
