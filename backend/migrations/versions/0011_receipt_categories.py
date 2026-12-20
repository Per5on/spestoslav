"""Snapshot the retailer category on each receipt."""

from alembic import op

revision = "0011_receipt_categories"
down_revision = "0010_category_prices"
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
        ALTER TABLE receipt_scans
            ADD COLUMN category_code VARCHAR(40)
            REFERENCES product_categories(code) ON DELETE SET NULL
        """
    )
    op.execute(
        """
        UPDATE receipt_scans AS receipt
        SET category_code = retailer.category_code
        FROM store_branches AS branch
        JOIN catalog_retailers AS retailer
          ON retailer.code = branch.retailer_code
        WHERE receipt.branch_id = branch.id
          AND receipt.category_code IS NULL
        """
    )


def downgrade():
    op.drop_column("receipt_scans", "category_code")
