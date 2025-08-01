"""Create migraishion

Revision ID: 91805b4d02ba
Revises: bca8d5ca2795
Create Date: 2025-07-30 13:29:42.804420

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "91805b4d02ba"
down_revision: Union[str, Sequence[str], None] = "bca8d5ca2795"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
