"""Add category-level retailer prices (kolkostruva.bg) and their category labels."""

from pathlib import Path

from alembic import op

from migrations.sql_file import execute_sql_file

revision = "0010_category_prices"
down_revision = "0009_locality_ekatte"
branch_labels = None
depends_on = None


def upgrade():
    execute_sql_file(Path(__file__).resolve().parents[1] / "sql/0010_category_prices.sql")


def downgrade():
    op.drop_table("category_price_observations")
    op.drop_table("kolkostruva_categories")
