"""Add collection timestamps to category-level price snapshots.

Existing rows remain NULL: their original collection time was not stored, and
the source observation date must not be misrepresented as collection time.
"""
from alembic import op
import sqlalchemy as sa

revision = "0014_category_price_collected_at"
down_revision = "0013_price_timestamp_provenance"
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        "ALTER TABLE category_price_observations "
        "ADD COLUMN IF NOT EXISTS collected_at TIMESTAMPTZ"
    )
    op.execute(
        "ALTER TABLE category_price_observations "
        "ALTER COLUMN collected_at SET DEFAULT now()"
    )


def downgrade():
    op.drop_column("category_price_observations", "collected_at")
