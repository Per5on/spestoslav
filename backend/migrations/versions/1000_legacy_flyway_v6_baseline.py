"""Assertion-only root for the existing Flyway V5/V6 preview schema.

This revision does not stamp an existing database or alter application tables.
Alembic records this revision only after the assertions pass. The separate
legacy forward revision performs the reviewed, additive schema reconciliation.
"""
from alembic import op
import sqlalchemy as sa

revision = "1000_legacy_flyway_v6_baseline"
down_revision = None
branch_labels = ("legacy",)
depends_on = None


def _column_exists(bind, table, column):
    return bool(
        bind.execute(
            sa.text(
                """
                SELECT EXISTS (
                    SELECT 1
                    FROM information_schema.columns
                    WHERE table_schema = 'public'
                      AND table_name = :table
                      AND column_name = :column
                )
                """
            ),
            {"table": table, "column": column},
        ).scalar_one()
    )


def _assert_column(bind, table, column, expected):
    actual = _column_exists(bind, table, column)
    if actual is not expected:
        state = "present" if actual else "absent"
        wanted = "present" if expected else "absent"
        raise RuntimeError(
            f"Legacy Flyway baseline mismatch: public.{table}.{column} is "
            f"{state}; expected it to be {wanted}."
        )


def upgrade():
    bind = op.get_bind()
    database = bind.execute(sa.text("SELECT current_database()")).scalar_one()
    if database != "bgprices":
        raise RuntimeError(
            f"Legacy Flyway baseline only accepts database bgprices, not {database!r}."
        )

    neon_identity = bind.execute(
        sa.text(
            """
            SELECT
                current_setting('neon.project_id', true) AS project_id,
                current_setting('neon.branch_id', true) AS branch_id
            """
        )
    ).one()
    if neon_identity.project_id != "long-resonance-77491878":
        raise RuntimeError(
            "Legacy Flyway baseline requires the reviewed Neon project "
            "long-resonance-77491878."
        )
    if neon_identity.branch_id != "br-soft-dust-bae0ndfr":
        raise RuntimeError(
            "Legacy Flyway baseline requires the exact reviewed preview branch "
            "br-soft-dust-bae0ndfr."
        )

    history = bind.execute(
        sa.text(
            """
            SELECT version, success
            FROM public.flyway_schema_history
            ORDER BY installed_rank
            """
        )
    ).all()
    recorded = [(str(row.version), bool(row.success)) for row in history]
    if recorded != [("5", True), ("6", True)]:
        raise RuntimeError(
            "Expected exactly successful Flyway baseline V5 and migration V6; "
            f"found {recorded!r}."
        )

    required_tables = (
        "product_categories",
        "inhabited_localities",
        "catalog_retailers",
        "products",
        "store_branches",
        "current_prices",
        "price_cache",
        "price_observations",
        "national_offers",
        "category_price_observations",
        "receipt_scans",
        "branch_hours_schedules",
        "branch_weekly_hours",
        "branch_hours_exceptions",
        "user_submissions",
    )
    present = set(
        bind.execute(
            sa.text(
                """
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'public'
                  AND table_type = 'BASE TABLE'
                """
            )
        ).scalars()
    )
    missing = sorted(set(required_tables) - present)
    if missing:
        raise RuntimeError(f"Legacy Flyway baseline is missing tables: {missing!r}.")

    # This is the pre-reconciliation timestamp layout. A DB that is partly
    # migrated or already stamped must not be treated as this baseline.
    for table, column, expected in (
        ("current_prices", "observed_at", True),
        ("current_prices", "collected_at", False),
        ("current_prices", "legacy_price_timestamp", False),
        ("price_cache", "collected_at", True),
        ("price_cache", "observed_at", False),
        ("price_cache", "legacy_price_timestamp", False),
        ("price_observations", "collected_at", True),
        ("price_observations", "observed_at", False),
        ("price_observations", "verified_at", False),
        ("price_observations", "legacy_price_timestamp", False),
        ("national_offers", "observed_at", True),
        ("national_offers", "collected_at", False),
        ("receipt_scans", "category_code", False),
        ("category_price_observations", "collected_at", False),
    ):
        _assert_column(bind, table, column, expected)

    # These are legacy contracts that the ORM now maps directly.
    for table, column, expected in (
        ("store_branches", "retailer_name", True),
        ("store_branches", "city", True),
        ("store_branches", "locality_type", True),
        ("inhabited_localities", "latitude", True),
        ("inhabited_localities", "longitude", True),
        ("price_observations", "currency", True),
        ("price_observations", "created_at", True),
        ("price_observations", "price_note", True),
        ("user_submissions", "location_label", True),
        ("user_submissions", "latitude", True),
        ("user_submissions", "longitude", True),
    ):
        _assert_column(bind, table, column, expected)

    locality_id_nullable = bind.execute(
        sa.text(
            """
            SELECT is_nullable
            FROM information_schema.columns
            WHERE table_schema = 'public'
              AND table_name = 'store_branches'
              AND column_name = 'locality_id'
            """
        )
    ).scalar_one()
    if locality_id_nullable != "YES":
        raise RuntimeError("Legacy store_branches.locality_id must remain nullable.")

    national_observed_nullable = bind.execute(
        sa.text(
            """
            SELECT is_nullable
            FROM information_schema.columns
            WHERE table_schema = 'public'
              AND table_name = 'national_offers'
              AND column_name = 'observed_at'
            """
        )
    ).scalar_one()
    if national_observed_nullable != "NO":
        raise RuntimeError("Legacy national_offers.observed_at must be NOT NULL before reconciliation.")

    # Alembic creates an empty version table before invoking a root revision.
    # Do not silently adopt a database that already carries an Alembic revision.
    existing_versions = bind.execute(
        sa.text("SELECT count(*) FROM public.alembic_version")
    ).scalar_one()
    if existing_versions:
        raise RuntimeError(
            "Legacy Flyway baseline requires an empty alembic_version table."
        )


def downgrade():
    # The baseline contains assertions only; removing its version row does not
    # reverse or alter the pre-existing Flyway schema.
    pass
