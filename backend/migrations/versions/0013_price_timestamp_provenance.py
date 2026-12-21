"""Separate source observation, collection and verification timestamps.

Legacy timestamp columns are retained under explicit legacy names because the
old write path sometimes stored source observation time in collected_at (and
sometimes collection time in observed_at). Their original meaning cannot be
reliably reconstructed.
"""
from alembic import op
import sqlalchemy as sa

revision = "0013_price_timestamp_provenance"
down_revision = "0012_branch_working_hours"
branch_labels = None
depends_on = None


def _add_timestamp(table, name, default_now=False):
    op.add_column(table, sa.Column(name, sa.DateTime(timezone=True), nullable=True))
    if default_now:
        op.alter_column(table, name, server_default=sa.text("now()"))


def upgrade():
    # Keep ambiguous historic values for audit, but do not expose them as
    # trustworthy observation or collection timestamps.
    op.alter_column(
        "current_prices", "observed_at",
        new_column_name="legacy_price_timestamp",
    )
    _add_timestamp("current_prices", "observed_at")
    _add_timestamp("current_prices", "collected_at", default_now=True)

    op.alter_column(
        "price_cache", "collected_at",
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

    # Fresh-install 0001 did not create these legacy indexes; the legacy
    # lineage did. Drop conditionally so the same provenance revision works
    # in both independently selected paths.
    op.execute("DROP INDEX IF EXISTS idx_price_observations_product_branch_time")
    op.execute("DROP INDEX IF EXISTS idx_price_observations_verified_time")
    op.alter_column(
        "price_observations", "collected_at",
        new_column_name="legacy_price_timestamp",
    )
    _add_timestamp("price_observations", "observed_at")
    _add_timestamp("price_observations", "collected_at", default_now=True)
    op.add_column(
        "price_observations",
        sa.Column("verified_at", sa.DateTime(timezone=True), nullable=True),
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

    _add_timestamp("national_offers", "collected_at", default_now=True)
    op.alter_column("national_offers", "observed_at", nullable=True)


def downgrade():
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
        "price_observations", "legacy_price_timestamp",
        new_column_name="collected_at",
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
        "price_cache", "legacy_price_timestamp",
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
        "current_prices", "legacy_price_timestamp",
        new_column_name="observed_at",
    )
