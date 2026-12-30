"""Move opening-hours schedules to retailer scope so one chain schedule applies to all branches."""

from alembic import op

revision = "0017_retailer_working_hours"
down_revision = "0016_alternative_fuel_stations"
branch_labels = None
depends_on = None


def upgrade():
    op.execute("""
        CREATE TABLE retailer_hours_schedules (
            retailer_code VARCHAR(64) PRIMARY KEY
                REFERENCES catalog_retailers(code) ON DELETE CASCADE,
            status VARCHAR(24) NOT NULL DEFAULT 'VERIFIED'
                CHECK (status IN ('VERIFIED', 'STALE', 'UNAVAILABLE', 'NOT_PUBLISHED')),
            source_url VARCHAR(1000) NOT NULL,
            checked_at TIMESTAMPTZ NOT NULL,
            effective_from DATE,
            parser_id VARCHAR(100) NOT NULL,
            updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
        )
    """)
    op.execute("""
        CREATE TABLE retailer_weekly_hours (
            retailer_code VARCHAR(64) NOT NULL
                REFERENCES retailer_hours_schedules(retailer_code) ON DELETE CASCADE,
            weekday SMALLINT NOT NULL CHECK (weekday BETWEEN 0 AND 6),
            is_closed BOOLEAN NOT NULL DEFAULT FALSE,
            opens_at TIME,
            closes_at TIME,
            PRIMARY KEY (retailer_code, weekday),
            CHECK (
                (is_closed AND opens_at IS NULL AND closes_at IS NULL)
                OR
                (NOT is_closed AND opens_at IS NOT NULL AND closes_at IS NOT NULL)
            )
        )
    """)
    op.execute("""
        CREATE TABLE retailer_hours_exceptions (
            id UUID PRIMARY KEY,
            retailer_code VARCHAR(64) NOT NULL
                REFERENCES retailer_hours_schedules(retailer_code) ON DELETE CASCADE,
            exception_date DATE NOT NULL,
            label VARCHAR(160) NOT NULL,
            is_closed BOOLEAN NOT NULL DEFAULT FALSE,
            opens_at TIME,
            closes_at TIME,
            source_url VARCHAR(1000) NOT NULL,
            CONSTRAINT uq_retailer_hours_exception_date UNIQUE (retailer_code, exception_date),
            CHECK (
                (is_closed AND opens_at IS NULL AND closes_at IS NULL)
                OR
                (NOT is_closed AND opens_at IS NOT NULL AND closes_at IS NOT NULL)
            )
        )
    """)
    op.execute("""
        CREATE INDEX ix_retailer_hours_exceptions_date
        ON retailer_hours_exceptions(exception_date)
    """)
    op.execute("""
        INSERT INTO retailer_hours_schedules
            (retailer_code, status, source_url, checked_at, effective_from, parser_id, updated_at)
        SELECT DISTINCT ON (b.retailer_code)
            b.retailer_code, s.status, s.source_url, s.checked_at,
            s.effective_from, s.parser_id, s.updated_at
        FROM branch_hours_schedules s
        JOIN store_branches b ON b.id = s.branch_id
        ORDER BY b.retailer_code, s.checked_at DESC, b.id
    """)
    op.execute("""
        WITH chosen AS (
            SELECT DISTINCT ON (b.retailer_code)
                b.retailer_code, b.id AS branch_id, s.checked_at
            FROM branch_hours_schedules s
            JOIN store_branches b ON b.id = s.branch_id
            ORDER BY b.retailer_code, s.checked_at DESC, b.id
        )
        INSERT INTO retailer_weekly_hours
            (retailer_code, weekday, is_closed, opens_at, closes_at)
        SELECT c.retailer_code, w.weekday, w.is_closed, w.opens_at, w.closes_at
        FROM chosen c
        JOIN branch_weekly_hours w ON w.branch_id = c.branch_id
    """)
    op.execute("""
        WITH chosen AS (
            SELECT DISTINCT ON (b.retailer_code)
                b.retailer_code, b.id AS branch_id, s.checked_at
            FROM branch_hours_schedules s
            JOIN store_branches b ON b.id = s.branch_id
            ORDER BY b.retailer_code, s.checked_at DESC, b.id
        ),
        ranked AS (
            SELECT DISTINCT ON (c.retailer_code, e.exception_date)
                c.retailer_code, e.id, e.exception_date, e.label, e.is_closed,
                e.opens_at, e.closes_at, e.source_url
            FROM chosen c
            JOIN branch_hours_exceptions e ON e.branch_id = c.branch_id
            ORDER BY c.retailer_code, e.exception_date
        )
        INSERT INTO retailer_hours_exceptions
            (id, retailer_code, exception_date, label, is_closed, opens_at, closes_at, source_url)
        SELECT id, retailer_code, exception_date, label, is_closed, opens_at, closes_at, source_url
        FROM ranked
    """)


def downgrade():
    op.drop_index("ix_retailer_hours_exceptions_date", table_name="retailer_hours_exceptions")
    op.drop_table("retailer_hours_exceptions")
    op.drop_table("retailer_weekly_hours")
    op.drop_table("retailer_hours_schedules")
