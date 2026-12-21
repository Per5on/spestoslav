"""Store GeoNames coordinates on localities for radius search."""

from alembic import op
import sqlalchemy as sa

revision = "0013_locality_coordinates"
down_revision = "0012_branch_working_hours"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "inhabited_localities",
        sa.Column("latitude", sa.Numeric(9, 6), nullable=True),
    )
    op.add_column(
        "inhabited_localities",
        sa.Column("longitude", sa.Numeric(9, 6), nullable=True),
    )


def downgrade():
    op.drop_column("inhabited_localities", "longitude")
    op.drop_column("inhabited_localities", "latitude")
