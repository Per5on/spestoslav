import uuid
from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    Index,
    ForeignKey,
    Integer,
    Numeric,
    SmallInteger,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from .db import Base


class Category(Base):
    __tablename__ = "product_categories"
    code: Mapped[str] = mapped_column(String(40), primary_key=True)
    name_bg: Mapped[str] = mapped_column(String(120), nullable=False)
    name_en: Mapped[str] = mapped_column(String(120), nullable=False)
    description_bg: Mapped[str] = mapped_column(String(300), nullable=False, default="")
    description_en: Mapped[str] = mapped_column(String(300), nullable=False, default="")
    sort_order: Mapped[int] = mapped_column(nullable=False, default=0)
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)


class Locality(Base):
    __tablename__ = "inhabited_localities"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    source: Mapped[str] = mapped_column(String(40), nullable=False)
    source_id: Mapped[str] = mapped_column(String(100), nullable=False)
    name: Mapped[str] = mapped_column(String(180), nullable=False)
    name_bg: Mapped[str | None] = mapped_column(String(180))
    name_latin: Mapped[str | None] = mapped_column(String(180))
    municipality_code: Mapped[str | None] = mapped_column(String(20))
    region_code: Mapped[str | None] = mapped_column(String(12))
    type: Mapped[str] = mapped_column(String(24), nullable=False, default="OTHER")
    municipality: Mapped[str | None] = mapped_column(String(160))
    region: Mapped[str | None] = mapped_column(String(160))
    on_map: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    __table_args__ = (
        UniqueConstraint("source", "source_id", name="uq_inhabited_locality_source"),
        Index("ix_localities_name_lower", func.lower(name)),
    )


class LocalityEkatte(Base):
    __tablename__ = "locality_ekatte"
    locality_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("inhabited_localities.id"), primary_key=True
    )
    ekatte_code: Mapped[str] = mapped_column(String(5), nullable=False)
    source_reference: Mapped[str] = mapped_column(String(500), nullable=False)
    source_as_of: Mapped[date] = mapped_column(Date, nullable=False)
    __table_args__ = (
        UniqueConstraint("ekatte_code", name="uq_locality_ekatte_code"),
        CheckConstraint("length(ekatte_code) = 5", name="ck_locality_ekatte_length"),
    )


class KolkostruvaCategory(Base):
    """Basket category number used by kolkostruva.bg, with the app's category label."""

    __tablename__ = "kolkostruva_categories"
    category_code: Mapped[int] = mapped_column(SmallInteger, primary_key=True)
    label: Mapped[str] = mapped_column(String(300), nullable=False)
    __table_args__ = (
        UniqueConstraint("label", name="uq_kolkostruva_category_label"),
        CheckConstraint("category_code > 0", name="ck_kolkostruva_category_positive"),
    )


class CategoryPriceObservation(Base):
    """Lowest shelf and promo price of one retailer in one settlement for one basket category.

    Only the latest observation is kept per key; observed_on tells how old it is.
    """

    __tablename__ = "category_price_observations"
    retailer_code: Mapped[str] = mapped_column(
        ForeignKey("catalog_retailers.code"), primary_key=True
    )
    ekatte_code: Mapped[str] = mapped_column(String(5), primary_key=True)
    category_code: Mapped[int] = mapped_column(
        ForeignKey("kolkostruva_categories.category_code"), primary_key=True
    )
    price_eur: Mapped[Decimal] = mapped_column(Numeric(12, 4), nullable=False)
    promo_price_eur: Mapped[Decimal | None] = mapped_column(Numeric(12, 4))
    item_count: Mapped[int] = mapped_column(Integer, nullable=False)
    observed_on: Mapped[date] = mapped_column(Date, nullable=False)
    source: Mapped[str] = mapped_column(
        String(80), nullable=False, default="kolkostruva.bg", server_default="kolkostruva.bg"
    )
    __table_args__ = (
        CheckConstraint("price_eur > 0", name="ck_category_price_positive"),
        CheckConstraint(
            "promo_price_eur IS NULL OR promo_price_eur > 0", name="ck_category_promo_positive"
        ),
        CheckConstraint("item_count > 0", name="ck_category_items_positive"),
        CheckConstraint("length(ekatte_code) = 5", name="ck_category_ekatte_length"),
        Index("category_price_by_place", "ekatte_code", "observed_on"),
    )


class Retailer(Base):
    __tablename__ = "catalog_retailers"
    code: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    category_code: Mapped[str] = mapped_column(
        ForeignKey("product_categories.code"), nullable=False
    )
    website_url: Mapped[str | None] = mapped_column(String(500))
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)


class Product(Base):
    __tablename__ = "products"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    category_code: Mapped[str] = mapped_column(
        ForeignKey("product_categories.code"), nullable=False
    )
    barcode: Mapped[str | None] = mapped_column(String(64), index=False)
    __table_args__ = (Index("ix_products_barcode", "barcode"),)
    brand: Mapped[str | None] = mapped_column(String(160))
    name: Mapped[str] = mapped_column(String(300), nullable=False)
    variant: Mapped[str | None] = mapped_column(String(200))
    package_quantity: Mapped[Decimal | None] = mapped_column(Numeric(12, 3))
    package_unit: Mapped[str | None] = mapped_column(String(32))
    normalized_name: Mapped[str] = mapped_column(String(400), nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)


class StoreBranch(Base):
    __tablename__ = "store_branches"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    retailer_code: Mapped[str] = mapped_column(
        ForeignKey("catalog_retailers.code"), nullable=False
    )
    locality_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("inhabited_localities.id"), nullable=False
    )
    branch_name: Mapped[str | None] = mapped_column(String(160))
    address: Mapped[str] = mapped_column(String(300), nullable=False)
    latitude: Mapped[Decimal | None] = mapped_column(Numeric(9, 6))
    longitude: Mapped[Decimal | None] = mapped_column(Numeric(9, 6))
    source: Mapped[str] = mapped_column(String(40), nullable=False, default="MANUAL")
    source_id: Mapped[str | None] = mapped_column(String(100))
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    __table_args__ = (Index("ix_branch_locality", "locality_id", "active"),)


class PriceObservation(Base):
    __tablename__ = "price_observations"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    product_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("products.id"), nullable=False
    )
    branch_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("store_branches.id"), nullable=False
    )
    price_eur: Mapped[Decimal] = mapped_column(Numeric(12, 4), nullable=False)
    regular_price_eur: Mapped[Decimal | None] = mapped_column(Numeric(12, 4))
    source: Mapped[str] = mapped_column(String(80), nullable=False)
    source_reference: Mapped[str | None] = mapped_column(String(500))
    verified: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    valid_from: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    valid_until: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    collected_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    __table_args__ = (CheckConstraint("price_eur > 0", name="ck_price_positive"),)


class UserSubmission(Base):
    __tablename__ = "user_submissions"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    submission_type: Mapped[str] = mapped_column(String(40), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    locality_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("inhabited_localities.id")
    )
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="PENDING")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class FeedbackSubmission(Base):
    """Durable feedback inbox; delivery can be enabled independently later."""

    __tablename__ = "feedback_submissions"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    email: Mapped[str] = mapped_column(String(254), nullable=False)
    phone: Mapped[str | None] = mapped_column(String(40))
    message: Mapped[str] = mapped_column(Text, nullable=False)
    source: Mapped[str] = mapped_column(
        String(40), nullable=False, default="mobile_app", server_default="mobile_app"
    )
    email_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    source_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    delivery_status: Mapped[str] = mapped_column(
        String(16), nullable=False, default="PENDING", server_default="PENDING"
    )
    delivery_attempts: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=0, server_default="0"
    )
    next_attempt_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    last_attempt_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    last_error: Mapped[str | None] = mapped_column(String(300))
    submitted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    __table_args__ = (
        CheckConstraint(
            "delivery_status IN ('PENDING', 'SENT', 'FAILED')",
            name="ck_feedback_delivery_status",
        ),
        CheckConstraint("delivery_attempts >= 0", name="ck_feedback_attempts_nonnegative"),
        Index("ix_feedback_delivery_due", "delivery_status", "next_attempt_at", "submitted_at"),
        Index("ix_feedback_email_recent", "email_hash", "submitted_at"),
        Index("ix_feedback_source_recent", "source_hash", "submitted_at"),
    )
