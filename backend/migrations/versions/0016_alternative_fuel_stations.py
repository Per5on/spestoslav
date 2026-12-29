"""Track the existing CNG and EV station directory schema.

The station table may already be present in development databases as an
externally imported dataset. Preserve it when it exists; create the same
schema for fresh installs. Downgrade intentionally retains the directory
and its imported records.
"""
from alembic import context, op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0016_alternative_fuel_stations"
down_revision = "0015_fresh_schema_contract"
branch_labels = None
depends_on = None


def upgrade():
    if context.is_offline_mode():
        op.execute("""
            CREATE TABLE IF NOT EXISTS alternative_fuel_stations (
                id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
                station_type varchar NOT NULL,
                operator_name varchar,
                venue_name varchar,
                location_description varchar,
                address varchar,
                locality_id uuid,
                latitude double precision,
                longitude double precision,
                power_kw numeric,
                connector_details jsonb NOT NULL DEFAULT '[]'::jsonb,
                access_details text,
                source_name varchar NOT NULL,
                source_record_id varchar,
                source_url text,
                dedup_key varchar NOT NULL,
                source_updated_at timestamptz,
                imported_at timestamptz NOT NULL DEFAULT now(),
                raw_data jsonb NOT NULL DEFAULT '{}'::jsonb,
                CONSTRAINT alternative_fuel_stations_pkey PRIMARY KEY (id),
                CONSTRAINT alternative_fuel_stations_station_type_check CHECK (station_type IN ('EV', 'CNG')),
                CONSTRAINT alternative_fuel_stations_latitude_check CHECK (latitude IS NULL OR (latitude >= -90 AND latitude <= 90)),
                CONSTRAINT alternative_fuel_stations_longitude_check CHECK (longitude IS NULL OR (longitude >= -180 AND longitude <= 180))
            )
        """)
        op.execute("CREATE UNIQUE INDEX IF NOT EXISTS uq_alt_fuel_station_source ON alternative_fuel_stations (source_name, source_record_id)")
        op.execute("CREATE UNIQUE INDEX IF NOT EXISTS uq_alt_fuel_station_dedup ON alternative_fuel_stations (station_type, dedup_key)")
        op.execute("CREATE INDEX IF NOT EXISTS ix_alt_fuel_station_locality_type ON alternative_fuel_stations (locality_id, station_type)")
        op.execute("CREATE INDEX IF NOT EXISTS ix_alt_fuel_station_operator ON alternative_fuel_stations (operator_name)")
        op.execute("CREATE INDEX IF NOT EXISTS ix_alt_fuel_station_coords ON alternative_fuel_stations (latitude, longitude)")
        op.execute("""
            DO $ BEGIN
                IF NOT EXISTS (
                    SELECT 1 FROM pg_constraint
                    WHERE conname = 'alternative_fuel_stations_locality_id_fkey'
                ) THEN
                    ALTER TABLE alternative_fuel_stations
                    ADD CONSTRAINT alternative_fuel_stations_locality_id_fkey
                    FOREIGN KEY (locality_id) REFERENCES inhabited_localities(id)
                    ON DELETE SET NULL;
                END IF;
            END $;
        """)
        return

    bind = op.get_bind()
    inspector = sa.inspect(bind)
    if inspector.has_table("alternative_fuel_stations"):
        foreign_keys = inspector.get_foreign_keys("alternative_fuel_stations")
        if not any(
            key.get("name") == "alternative_fuel_stations_locality_id_fkey"
            for key in foreign_keys
        ):
            op.create_foreign_key(
                "alternative_fuel_stations_locality_id_fkey",
                "alternative_fuel_stations",
                "inhabited_localities",
                ["locality_id"],
                ["id"],
                ondelete="SET NULL",
            )
        return

    op.create_table(
        "alternative_fuel_stations",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False,
                  server_default=sa.text("gen_random_uuid()")),
        sa.Column("station_type", sa.String(), nullable=False),
        sa.Column("operator_name", sa.String(), nullable=True),
        sa.Column("venue_name", sa.String(), nullable=True),
        sa.Column("location_description", sa.String(), nullable=True),
        sa.Column("address", sa.String(), nullable=True),
        sa.Column("locality_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("latitude", sa.Float(), nullable=True),
        sa.Column("longitude", sa.Float(), nullable=True),
        sa.Column("power_kw", sa.Numeric(), nullable=True),
        sa.Column("connector_details", postgresql.JSONB(), nullable=False,
                  server_default=sa.text("'[]'::jsonb")),
        sa.Column("access_details", sa.Text(), nullable=True),
        sa.Column("source_name", sa.String(), nullable=False),
        sa.Column("source_record_id", sa.String(), nullable=True),
        sa.Column("source_url", sa.Text(), nullable=True),
        sa.Column("dedup_key", sa.String(), nullable=False),
        sa.Column("source_updated_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("imported_at", sa.DateTime(timezone=True), nullable=False,
                  server_default=sa.func.now()),
        sa.Column("raw_data", postgresql.JSONB(), nullable=False,
                  server_default=sa.text("'{}'::jsonb")),
        sa.CheckConstraint(
            "station_type IN ('EV', 'CNG')",
            name="alternative_fuel_stations_station_type_check",
        ),
        sa.CheckConstraint(
            "latitude IS NULL OR (latitude >= -90 AND latitude <= 90)",
            name="alternative_fuel_stations_latitude_check",
        ),
        sa.CheckConstraint(
            "longitude IS NULL OR (longitude >= -180 AND longitude <= 180)",
            name="alternative_fuel_stations_longitude_check",
        ),
        sa.ForeignKeyConstraint(
            ["locality_id"], ["inhabited_localities.id"],
            name="alternative_fuel_stations_locality_id_fkey",
            ondelete="SET NULL",
        ),
        sa.PrimaryKeyConstraint("id", name="alternative_fuel_stations_pkey"),
    )
    op.create_index(
        "uq_alt_fuel_station_source", "alternative_fuel_stations",
        ["source_name", "source_record_id"], unique=True,
    )
    op.create_index(
        "uq_alt_fuel_station_dedup", "alternative_fuel_stations",
        ["station_type", "dedup_key"], unique=True,
    )
    op.create_index(
        "ix_alt_fuel_station_locality_type", "alternative_fuel_stations",
        ["locality_id", "station_type"],
    )
    op.create_index(
        "ix_alt_fuel_station_operator", "alternative_fuel_stations",
        ["operator_name"],
    )
    op.create_index(
        "ix_alt_fuel_station_coords", "alternative_fuel_stations",
        ["latitude", "longitude"],
    )


def downgrade():
    # Preserve the imported directory, but release its dependency on the
    # fresh-lineage locality table so earlier revisions can be downgraded.
    if context.is_offline_mode():
        op.execute(
            "ALTER TABLE alternative_fuel_stations "
            "DROP CONSTRAINT IF EXISTS alternative_fuel_stations_locality_id_fkey"
        )
        return
    inspector = sa.inspect(op.get_bind())
    if inspector.has_table("alternative_fuel_stations"):
        foreign_keys = inspector.get_foreign_keys("alternative_fuel_stations")
        if any(
            key.get("name") == "alternative_fuel_stations_locality_id_fkey"
            for key in foreign_keys
        ):
            op.drop_constraint(
                "alternative_fuel_stations_locality_id_fkey",
                "alternative_fuel_stations",
                type_="foreignkey",
            )
