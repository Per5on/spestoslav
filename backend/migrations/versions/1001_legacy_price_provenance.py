"""Forward-only reconciliation from the asserted Flyway V5/V6 schema.

Ambiguous legacy timestamps are retained as legacy_price_timestamp. New source
observation timestamps deliberately have no database default; collection
timestamps default to now() for future imports while pre-existing rows remain
NULL rather than receiving fabricated dates.
"""
from alembic import op
import sqlalchemy as sa

revision = "1001_legacy_price_provenance"
down_revision = "1000_legacy_flyway_v6_baseline"
branch_labels = None
depends_on = None


def _add_timestamp(table, name, default_now=False):
    op.add_column(
        table,
        sa.Column(name, sa.DateTime(timezone=True), nullable=True),
    )
    if default_now:
        op.alter_column(table, name, server_default=sa.text("now()"))


def upgrade():
    # Receipt category is a nullable snapshot. Existing values are derived only
    # from the receipt's known branch/retailer relationship.
    op.add_column(
        "receipt_scans",
        sa.Column("category_code", sa.String(40), nullable=True),
    )
    op.create_foreign_key(
        "receipt_scans_category_code_fkey",
        "receipt_scans",
        "product_categories",
        ["category_code"],
        ["code"],
        ondelete="SET NULL",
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

    # Do not backfill old category snapshots from observed_on: it is the source
    # snapshot date, not the time this app collected the record.
    op.add_column(
        "category_price_observations",
        sa.Column("collected_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.alter_column(
        "category_price_observations",
        "collected_at",
        server_default=sa.text("now()"),
    )

    # current_prices.observed_at was semantically ambiguous in the legacy
    # writer. Preserve it under an explicit legacy name, and start clean fields.
    op.alter_column(
        "current_prices",
        "observed_at",
        new_column_name="legacy_price_timestamp",
    )
    _add_timestamp("current_prices", "observed_at")
    _add_timestamp("current_prices", "collected_at", default_now=True)

    # price_cache.collected_at is also retained without guessing its meaning.
    op.alter_column(
        "price_cache",
        "collected_at",
        new_column_name="legacy_price_timestamp",
    )
    op.drop_index("ix_price_cache_status_collected", table_name="price_cache")
    _add_timestamp("price_cache", "observed_at")
    _add_timestamp("price_cache", "collected_at", default_now=True)
    op.create_index(
        "ix_price_cache_status_collected",
        "price_cache",
        ["status", "collected_at"],
    )

    # Rebuild timestamp indexes after renaming the legacy column so they index
    # the new collection timestamp, not the retained ambiguous legacy value.
    op.drop_index(
        "idx_price_observations_product_branch_time",
        table_name="price_observations",
    )
    op.drop_index(
        "idx_price_observations_verified_time",
        table_name="price_observations",
    )
    op.alter_column(
        "price_observations",
        "collected_at",
        new_column_name="legacy_price_timestamp",
    )
    _add_timestamp("price_observations", "observed_at")
    _add_timestamp("price_observations", "collected_at", default_now=True)
    op.add_column(
        "price_observations",
        sa.Column("verified_at", sa.DateTime(timezone=True), nullable=True),
    )
    # The legacy column was NUMERIC(12,2); the canonical model stores four
    # decimal places. Widening preserves existing values exactly.
    op.alter_column(
        "price_observations",
        "price_eur",
        type_=sa.Numeric(12, 4),
        existing_type=sa.Numeric(12, 2),
    )
    op.alter_column(
        "price_observations",
        "regular_price_eur",
        type_=sa.Numeric(12, 4),
        existing_type=sa.Numeric(12, 2),
    )
    op.create_index(
        "idx_price_observations_product_branch_time",
        "price_observations",
        ["product_id", "branch_id", sa.text("collected_at DESC")],
    )
    op.create_index(
        "idx_price_observations_verified_time",
        "price_observations",
        ["verified", sa.text("collected_at DESC")],
    )

    # National offers have a source observation date, but the new collection
    # date is separately captured. Missing observation dates remain NULL.
    _add_timestamp("national_offers", "collected_at", default_now=True)
    op.alter_column("national_offers", "observed_at", nullable=True)


def downgrade():
    bind = op.get_bind()
    guards = (
        ("current_prices", "observed_at"),
        ("current_prices", "collected_at"),
        ("price_cache", "observed_at"),
        ("price_cache", "collected_at"),
        ("price_observations", "observed_at"),
        ("price_observations", "collected_at"),
        ("price_observations", "verified_at"),
        ("national_offers", "collected_at"),
        ("category_price_observations", "collected_at"),
        ("receipt_scans", "category_code"),
    )
    for table, column in guards:
        count = bind.execute(
            sa.text(f"SELECT count(*) FROM {table} WHERE {column} IS NOT NULL")
        ).scalar_one()
        if count:
            raise RuntimeError(
                f"Cannot downgrade legacy provenance: {table}.{column} contains "
                f"{count} values. Restore a pre-migration snapshot instead."
            )

    precision_conflicts = bind.execute(
        sa.text(
            """
            SELECT count(*)
            FROM price_observations
            WHERE price_eur <> round(price_eur, 2)
               OR (regular_price_eur IS NOT NULL
                   AND regular_price_eur <> round(regular_price_eur, 2))
            """
        )
    ).scalar_one()
    if precision_conflicts:
        raise RuntimeError(
            "Cannot narrow price_observations back to NUMERIC(12,2): "
            "four-decimal values would be rounded."
        )

    op.alter_column("national_offers", "observed_at", nullable=False)
    op.drop_column("national_offers", "collected_at")

    op.drop_index(
        "idx_price_observations_product_branch_time",
        table_name="price_observations",
    )
    op.drop_index(
        "idx_price_observations_verified_time",
        table_name="price_observations",
    )
    op.drop_column("price_observations", "verified_at")
    op.drop_column("price_observations", "collected_at")
    op.drop_column("price_observations", "observed_at")
    op.alter_column(
        "price_observations",
        "legacy_price_timestamp",
        new_column_name="collected_at",
    )
    op.alter_column(
        "price_observations",
        "price_eur",
        type_=sa.Numeric(12, 2),
        existing_type=sa.Numeric(12, 4),
    )
    op.alter_column(
        "price_observations",
        "regular_price_eur",
        type_=sa.Numeric(12, 2),
        existing_type=sa.Numeric(12, 4),
    )
    op.create_index(
        "idx_price_observations_product_branch_time",
        "price_observations",
        ["product_id", "branch_id", sa.text("collected_at DESC")],
    )
    op.create_index(
        "idx_price_observations_verified_time",
        "price_observations",
        ["verified", sa.text("collected_at DESC")],
    )

    op.drop_index("ix_price_cache_status_collected", table_name="price_cache")
    op.drop_column("price_cache", "collected_at")
    op.drop_column("price_cache", "observed_at")
    op.alter_column(
        "price_cache",
        "legacy_price_timestamp",
        new_column_name="collected_at",
    )
    op.create_index(
        "ix_price_cache_status_collected",
        "price_cache",
        ["status", "collected_at"],
    )

    op.drop_column("current_prices", "collected_at")
    op.drop_column("current_prices", "observed_at")
    op.alter_column(
        "current_prices",
        "legacy_price_timestamp",
        new_column_name="observed_at",
    )

    op.drop_column("category_price_observations", "collected_at")
    op.drop_constraint(
        "receipt_scans_category_code_fkey",
        "receipt_scans",
        type_="foreignkey",
    )
    op.drop_column("receipt_scans", "category_code")
