"""Bring the fresh-install lineage to the ORM's canonical schema contract.

This revision is intentionally limited to the fresh lineage. The legacy Flyway
database has its own assertion baseline and forward-only reconciliation path.
It refuses to synthesize historical timestamps or locality coordinates.
"""
from alembic import context, op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0015_fresh_schema_contract"
down_revision = "0014_category_price_collected_at"
branch_labels = None
depends_on = None


def _count(sql):
    return op.get_bind().execute(sa.text(sql)).scalar_one()


def _assert_empty(table):
    if context.is_offline_mode():
        op.execute(
            f"""
            DO $ BEGIN
                IF EXISTS (SELECT 1 FROM {table}) THEN
                    RAISE EXCEPTION 'Fresh schema contract requires {table} to be empty';
                END IF;
            END $;
            """
        )
        return
    count = _count(f"SELECT count(*) FROM {table}")
    if count:
        raise RuntimeError(
            f"Fresh schema contract requires {table} to be empty before "
            f"adding required fields without historical source data; found {count} rows."
        )


def _assert_max_length(table, column, maximum):
    if context.is_offline_mode():
        op.execute(
            f"""
            DO $ BEGIN
                IF EXISTS (
                    SELECT 1 FROM {table}
                    WHERE {column} IS NOT NULL
                      AND char_length({column}) > {maximum}
                ) THEN
                    RAISE EXCEPTION 'Cannot narrow {table}.{column} to {maximum} characters';
                END IF;
            END $;
            """
        )
        return
    count = _count(
        f"SELECT count(*) FROM {table} "
        f"WHERE {column} IS NOT NULL AND char_length({column}) > {maximum}"
    )
    if count:
        raise RuntimeError(
            f"Cannot narrow {table}.{column} to {maximum} characters: "
            f"{count} existing rows exceed the limit."
        )


def upgrade():
    # The fresh lineage is for an empty database. These required values have
    # no trustworthy historical source in the original Alembic schema.
    for table in (
        "inhabited_localities",
        "products",
        "store_branches",
        "price_observations",
        "user_submissions",
    ):
        _assert_empty(table)

    _assert_max_length("products", "name", 240)
    _assert_max_length("products", "normalized_name", 320)
    _assert_max_length("price_observations", "source", 40)
    _assert_max_length("user_submissions", "submission_type", 24)
    _assert_max_length("user_submissions", "status", 16)
    _assert_max_length("user_submissions", "content", 4000)

    # Product category defaults match the legacy database: application-side
    # defaults remain, but the database does not invent description/sort values.
    op.execute("ALTER TABLE product_categories ALTER COLUMN description_bg DROP DEFAULT")
    op.execute("ALTER TABLE product_categories ALTER COLUMN description_en DROP DEFAULT")
    op.execute("ALTER TABLE product_categories ALTER COLUMN sort_order DROP DEFAULT")

    # Locality identity and geographic fields.
    op.execute("ALTER TABLE inhabited_localities ALTER COLUMN id SET DEFAULT gen_random_uuid()")
    op.add_column(
        "inhabited_localities",
        sa.Column("latitude", sa.Float(), nullable=False),
    )
    op.add_column(
        "inhabited_localities",
        sa.Column("longitude", sa.Float(), nullable=False),
    )
    op.create_check_constraint(
        "inhabited_localities_latitude_check",
        "inhabited_localities",
        "latitude >= -90 AND latitude <= 90",
    )
    op.create_check_constraint(
        "inhabited_localities_longitude_check",
        "inhabited_localities",
        "longitude >= -180 AND longitude <= 180",
    )
    op.create_check_constraint(
        "inhabited_localities_type_check",
        "inhabited_localities",
        "type IN ('CITY', 'TOWN', 'VILLAGE', 'OTHER')",
    )
    op.drop_index("ix_localities_name_lower", table_name="inhabited_localities")
    op.create_index(
        "idx_inhabited_localities_name",
        "inhabited_localities",
        [sa.text("lower(name)")],
    )
    op.create_index(
        "idx_inhabited_localities_name_bg",
        "inhabited_localities",
        [sa.text("lower(name_bg)")],
    )
    op.create_index(
        "ix_localities_name_latin",
        "inhabited_localities",
        [sa.text("lower(name_latin)")],
    )
    op.create_index("idx_inhabited_localities_type", "inhabited_localities", ["type"])
    op.create_index("idx_inhabited_localities_on_map", "inhabited_localities", ["on_map"])

    # Product columns, type lengths, generated identifiers and lookup indexes.
    op.execute("ALTER TABLE products ALTER COLUMN id SET DEFAULT gen_random_uuid()")
    op.add_column(
        "products",
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.add_column(
        "products",
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.alter_column("products", "name", type_=sa.String(240), existing_type=sa.String(300))
    op.alter_column("products", "variant", type_=sa.String(240), existing_type=sa.String(200))
    op.alter_column(
        "products",
        "normalized_name",
        type_=sa.String(320),
        existing_type=sa.String(400),
    )
    op.create_check_constraint(
        "products_package_quantity_check",
        "products",
        "package_quantity IS NULL OR package_quantity > 0",
    )
    op.drop_index("ix_products_barcode", table_name="products")
    op.create_index(
        "uq_products_barcode",
        "products",
        ["barcode"],
        unique=True,
        postgresql_where=sa.text("barcode IS NOT NULL AND barcode <> ''"),
    )
    op.create_index(
        "idx_products_category_name",
        "products",
        ["category_code", sa.text("lower(name)")],
    )
    op.create_index(
        "idx_products_normalized_name",
        "products",
        [sa.text("lower(normalized_name)")],
    )

    # Store-branch fields are denormalized display/search attributes. Since the
    # fresh lineage is empty, no historical branch labels are fabricated.
    op.execute("ALTER TABLE store_branches ALTER COLUMN id SET DEFAULT gen_random_uuid()")
    op.alter_column("store_branches", "locality_id", nullable=True)
    op.alter_column(
        "store_branches",
        "latitude",
        type_=sa.Float(),
        existing_type=sa.Numeric(9, 6),
        postgresql_using="latitude::double precision",
    )
    op.alter_column(
        "store_branches",
        "longitude",
        type_=sa.Float(),
        existing_type=sa.Numeric(9, 6),
        postgresql_using="longitude::double precision",
    )
    op.add_column("store_branches", sa.Column("retailer_name", sa.String(160), nullable=False))
    op.add_column("store_branches", sa.Column("city", sa.String(120), nullable=False))
    op.add_column("store_branches", sa.Column("settlement", sa.String(160), nullable=True))
    op.add_column(
        "store_branches",
        sa.Column("locality_type", sa.String(24), nullable=False, server_default="OTHER"),
    )
    op.add_column("store_branches", sa.Column("municipality", sa.String(120), nullable=True))
    op.add_column("store_branches", sa.Column("region", sa.String(120), nullable=True))
    op.add_column(
        "store_branches",
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.add_column(
        "store_branches",
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.add_column(
        "store_branches",
        sa.Column("last_seen_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_check_constraint(
        "store_branches_latitude_check",
        "store_branches",
        "latitude IS NULL OR (latitude >= -90 AND latitude <= 90)",
    )
    op.create_check_constraint(
        "store_branches_longitude_check",
        "store_branches",
        "longitude IS NULL OR (longitude >= -180 AND longitude <= 180)",
    )
    op.create_check_constraint(
        "store_branches_locality_type_check",
        "store_branches",
        "locality_type IN ('CITY', 'TOWN', 'VILLAGE', 'OTHER')",
    )
    op.drop_index("ix_branch_locality", table_name="store_branches")
    op.create_index(
        "ix_store_branches_locality_active",
        "store_branches",
        ["locality_id", "active"],
    )
    op.create_index(
        "idx_store_branches_city_active",
        "store_branches",
        [sa.text("lower(city)"), "active"],
    )
    op.create_index(
        "idx_store_branches_settlement_active",
        "store_branches",
        [sa.text("lower(settlement)"), "active"],
    )
    op.create_index("idx_store_branches_retailer", "store_branches", ["retailer_code"])
    op.create_index("idx_store_branches_active", "store_branches", ["active"])
    op.create_index(
        "uq_store_branches_source_id",
        "store_branches",
        ["source", "source_id"],
        unique=True,
    )

    # Marketplace indexes and legacy constraint names used by the ORM.
    op.create_index("idx_catalog_retailers_category", "catalog_retailers", ["category_code", "active"])
    op.create_index("ix_product_barcodes_product", "product_barcodes", ["product_id"])
    op.create_index("ix_current_prices_branch", "current_prices", ["branch_id"])
    op.create_index("ix_current_prices_product", "current_prices", ["product_id"])
    op.execute(
        "ALTER TABLE current_prices RENAME CONSTRAINT "
        "ck_current_price_positive TO current_prices_price_eur_check"
    )
    op.execute(
        "ALTER TABLE price_cache RENAME CONSTRAINT "
        "ck_price_cache_positive TO price_cache_submitted_price_eur_check"
    )
    op.execute(
        "ALTER TABLE price_cache RENAME CONSTRAINT "
        "ck_price_cache_status TO price_cache_status_check"
    )
    op.execute(
        "ALTER TABLE promotions RENAME CONSTRAINT "
        "ck_promotion_price_positive TO promotions_promotional_price_eur_check"
    )
    op.execute(
        "ALTER TABLE promotions RENAME CONSTRAINT "
        "ck_promotion_regular_price_positive TO promotions_regular_price_eur_check"
    )
    op.create_index(
        "ix_promotions_branch_dates",
        "promotions",
        ["branch_id", "starts_at", "ends_at"],
    )
    op.create_index("ix_promotions_product", "promotions", ["product_id"])
    op.create_index(
        "ix_receipt_scans_status_created",
        "receipt_scans",
        ["status", "created_at"],
    )
    op.create_index("ix_receipt_items_scan", "receipt_items", ["receipt_scan_id"])

    # Preserve the source timestamps already created by 0013. Add only the
    # additional historical audit fields required by the canonical model.
    op.execute(
        "ALTER TABLE price_observations ALTER COLUMN id SET DEFAULT gen_random_uuid()"
    )
    op.alter_column(
        "price_observations",
        "source",
        type_=sa.String(40),
        existing_type=sa.String(80),
    )
    op.add_column(
        "price_observations",
        sa.Column("currency", sa.CHAR(3), nullable=False, server_default="EUR"),
    )
    op.add_column(
        "price_observations",
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.add_column("price_observations", sa.Column("price_note", sa.String(240), nullable=True))
    op.execute(
        "ALTER TABLE price_observations RENAME CONSTRAINT "
        "ck_price_positive TO price_observations_price_eur_check"
    )
    op.create_check_constraint(
        "price_observations_regular_price_eur_check",
        "price_observations",
        "regular_price_eur IS NULL OR regular_price_eur > 0",
    )
    op.create_check_constraint(
        "price_observations_currency_check",
        "price_observations",
        "currency = 'EUR'",
    )
    op.create_check_constraint(
        "price_observations_check",
        "price_observations",
        "valid_until IS NULL OR valid_from IS NULL OR valid_until > valid_from",
    )
    op.create_index(
        "idx_price_observations_validity",
        "price_observations",
        ["valid_until"],
    )

    # User-submission location and bounded text fields. The fresh-only
    # locality_id design is retired in favor of the canonical location fields.
    op.execute("ALTER TABLE user_submissions ALTER COLUMN id SET DEFAULT gen_random_uuid()")
    op.drop_constraint("user_submissions_locality_id_fkey", "user_submissions", type_="foreignkey")
    op.drop_column("user_submissions", "locality_id")
    op.add_column("user_submissions", sa.Column("location_label", sa.String(180), nullable=True))
    op.add_column("user_submissions", sa.Column("latitude", sa.Float(), nullable=True))
    op.add_column("user_submissions", sa.Column("longitude", sa.Float(), nullable=True))
    op.alter_column(
        "user_submissions",
        "content",
        type_=sa.String(4000),
        existing_type=sa.Text(),
    )
    op.alter_column(
        "user_submissions",
        "submission_type",
        type_=sa.String(24),
        existing_type=sa.String(40),
    )
    op.alter_column(
        "user_submissions",
        "status",
        type_=sa.String(16),
        existing_type=sa.String(20),
    )
    op.create_check_constraint(
        "user_submissions_check",
        "user_submissions",
        "(latitude IS NULL) = (longitude IS NULL)",
    )
    op.create_check_constraint(
        "user_submissions_content_check",
        "user_submissions",
        "length(trim(content)) BETWEEN 1 AND 4000",
    )
    op.create_check_constraint(
        "user_submissions_latitude_check",
        "user_submissions",
        "latitude IS NULL OR (latitude >= -90 AND latitude <= 90)",
    )
    op.create_check_constraint(
        "user_submissions_longitude_check",
        "user_submissions",
        "longitude IS NULL OR (longitude >= -180 AND longitude <= 180)",
    )
    op.create_check_constraint(
        "user_submissions_status_check",
        "user_submissions",
        "status IN ('PENDING', 'APPROVED', 'REJECTED')",
    )
    op.create_check_constraint(
        "user_submissions_submission_type_check",
        "user_submissions",
        "submission_type IN ('SUGGESTION', 'NOTE', 'OPINION')",
    )
    op.create_index(
        "idx_user_submissions_status_created",
        "user_submissions",
        ["status", sa.text("created_at DESC")],
    )


def downgrade():
    # Test/rollback downgrade is permitted only while the fresh schema remains
    # empty. Never discard application rows to reverse this convergence step.
    for table in (
        "inhabited_localities",
        "products",
        "store_branches",
        "price_observations",
        "user_submissions",
    ):
        _assert_empty(table)

    op.drop_index("idx_user_submissions_status_created", table_name="user_submissions")
    for name in (
        "user_submissions_submission_type_check",
        "user_submissions_status_check",
        "user_submissions_longitude_check",
        "user_submissions_latitude_check",
        "user_submissions_content_check",
        "user_submissions_check",
    ):
        op.drop_constraint(name, "user_submissions", type_="check")
    op.alter_column("user_submissions", "status", type_=sa.String(20), existing_type=sa.String(16))
    op.alter_column("user_submissions", "submission_type", type_=sa.String(40), existing_type=sa.String(24))
    op.alter_column("user_submissions", "content", type_=sa.Text(), existing_type=sa.String(4000))
    op.drop_column("user_submissions", "longitude")
    op.drop_column("user_submissions", "latitude")
    op.drop_column("user_submissions", "location_label")
    op.add_column("user_submissions", sa.Column("locality_id", postgresql.UUID(as_uuid=True), nullable=True))
    op.create_foreign_key(
        "user_submissions_locality_id_fkey",
        "user_submissions",
        "inhabited_localities",
        ["locality_id"],
        ["id"],
    )
    op.execute("ALTER TABLE user_submissions ALTER COLUMN id DROP DEFAULT")

    op.drop_index("idx_price_observations_validity", table_name="price_observations")
    for name in (
        "price_observations_check",
        "price_observations_currency_check",
        "price_observations_regular_price_eur_check",
    ):
        op.drop_constraint(name, "price_observations", type_="check")
    op.execute(
        "ALTER TABLE price_observations RENAME CONSTRAINT "
        "price_observations_price_eur_check TO ck_price_positive"
    )
    op.drop_column("price_observations", "price_note")
    op.drop_column("price_observations", "created_at")
    op.drop_column("price_observations", "currency")
    op.alter_column("price_observations", "source", type_=sa.String(80), existing_type=sa.String(40))
    op.execute("ALTER TABLE price_observations ALTER COLUMN id DROP DEFAULT")

    op.drop_index("ix_receipt_items_scan", table_name="receipt_items")
    op.drop_index("ix_receipt_scans_status_created", table_name="receipt_scans")
    op.drop_index("ix_promotions_product", table_name="promotions")
    op.drop_index("ix_promotions_branch_dates", table_name="promotions")
    op.execute(
        "ALTER TABLE promotions RENAME CONSTRAINT "
        "promotions_regular_price_eur_check TO ck_promotion_regular_price_positive"
    )
    op.execute(
        "ALTER TABLE promotions RENAME CONSTRAINT "
        "promotions_promotional_price_eur_check TO ck_promotion_price_positive"
    )
    op.execute(
        "ALTER TABLE price_cache RENAME CONSTRAINT "
        "price_cache_status_check TO ck_price_cache_status"
    )
    op.execute(
        "ALTER TABLE price_cache RENAME CONSTRAINT "
        "price_cache_submitted_price_eur_check TO ck_price_cache_positive"
    )
    op.execute(
        "ALTER TABLE current_prices RENAME CONSTRAINT "
        "current_prices_price_eur_check TO ck_current_price_positive"
    )
    op.drop_index("ix_current_prices_product", table_name="current_prices")
    op.drop_index("ix_current_prices_branch", table_name="current_prices")
    op.drop_index("ix_product_barcodes_product", table_name="product_barcodes")

    op.drop_index("uq_store_branches_source_id", table_name="store_branches")
    op.drop_index("idx_store_branches_active", table_name="store_branches")
    op.drop_index("idx_store_branches_retailer", table_name="store_branches")
    op.drop_index("idx_store_branches_settlement_active", table_name="store_branches")
    op.drop_index("idx_store_branches_city_active", table_name="store_branches")
    op.drop_index("ix_store_branches_locality_active", table_name="store_branches")
    for name in (
        "store_branches_locality_type_check",
        "store_branches_longitude_check",
        "store_branches_latitude_check",
    ):
        op.drop_constraint(name, "store_branches", type_="check")
    for name in (
        "last_seen_at",
        "updated_at",
        "created_at",
        "region",
        "municipality",
        "locality_type",
        "settlement",
        "city",
        "retailer_name",
    ):
        op.drop_column("store_branches", name)
    op.alter_column(
        "store_branches",
        "longitude",
        type_=sa.Numeric(9, 6),
        existing_type=sa.Float(),
        postgresql_using="longitude::numeric(9,6)",
    )
    op.alter_column(
        "store_branches",
        "latitude",
        type_=sa.Numeric(9, 6),
        existing_type=sa.Float(),
        postgresql_using="latitude::numeric(9,6)",
    )
    op.alter_column("store_branches", "locality_id", nullable=False)
    op.create_index("ix_branch_locality", "store_branches", ["locality_id", "active"])
    op.execute("ALTER TABLE store_branches ALTER COLUMN id DROP DEFAULT")

    op.drop_index("idx_products_normalized_name", table_name="products")
    op.drop_index("idx_products_category_name", table_name="products")
    op.drop_index("uq_products_barcode", table_name="products")
    op.create_index("ix_products_barcode", "products", ["barcode"])
    op.drop_constraint("products_package_quantity_check", "products", type_="check")
    op.alter_column("products", "normalized_name", type_=sa.String(400), existing_type=sa.String(320))
    op.alter_column("products", "variant", type_=sa.String(200), existing_type=sa.String(240))
    op.alter_column("products", "name", type_=sa.String(300), existing_type=sa.String(240))
    op.drop_column("products", "updated_at")
    op.drop_column("products", "created_at")
    op.execute("ALTER TABLE products ALTER COLUMN id DROP DEFAULT")

    op.drop_index("idx_inhabited_localities_on_map", table_name="inhabited_localities")
    op.drop_index("idx_inhabited_localities_type", table_name="inhabited_localities")
    op.drop_index("ix_localities_name_latin", table_name="inhabited_localities")
    op.drop_index("idx_inhabited_localities_name_bg", table_name="inhabited_localities")
    op.drop_index("idx_inhabited_localities_name", table_name="inhabited_localities")
    op.create_index(
        "ix_localities_name_lower",
        "inhabited_localities",
        [sa.text("lower(name)")],
    )
    for name in (
        "inhabited_localities_type_check",
        "inhabited_localities_longitude_check",
        "inhabited_localities_latitude_check",
    ):
        op.drop_constraint(name, "inhabited_localities", type_="check")
    op.drop_column("inhabited_localities", "longitude")
    op.drop_column("inhabited_localities", "latitude")
    op.execute("ALTER TABLE inhabited_localities ALTER COLUMN id DROP DEFAULT")

    op.drop_index("idx_catalog_retailers_category", table_name="catalog_retailers")
    op.execute("ALTER TABLE product_categories ALTER COLUMN description_bg SET DEFAULT ''")
    op.execute("ALTER TABLE product_categories ALTER COLUMN description_en SET DEFAULT ''")
    op.execute("ALTER TABLE product_categories ALTER COLUMN sort_order SET DEFAULT 0")
