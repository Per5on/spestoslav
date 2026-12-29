"""Track the existing CNG and EV station directory schema.

The station table may already be present in development databases as an
externally imported dataset. Preserve it when it exists; create the same
schema for fresh installs. Downgrade intentionally retains the directory
and its imported records.
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0016_alternative_fuel_stations"
down_revision = "0015_fresh_schema_contract"
branch_labels = None
depends_on = None


def upgrade():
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
