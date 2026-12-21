CREATE TABLE IF NOT EXISTS kolkostruva_categories (
    category_code SMALLINT PRIMARY KEY,
    label VARCHAR(300) NOT NULL,
    CONSTRAINT uq_kolkostruva_category_label UNIQUE (label),
    CONSTRAINT ck_kolkostruva_category_positive CHECK (category_code > 0)
);

CREATE TABLE IF NOT EXISTS category_price_observations (
    retailer_code VARCHAR(64) NOT NULL REFERENCES catalog_retailers(code),
    ekatte_code VARCHAR(5) NOT NULL,
    category_code SMALLINT NOT NULL REFERENCES kolkostruva_categories(category_code),
    price_eur NUMERIC(12, 4) NOT NULL,
    promo_price_eur NUMERIC(12, 4),
    item_count INTEGER NOT NULL,
    observed_on DATE NOT NULL,
    collected_at TIMESTAMPTZ DEFAULT now(),
    source VARCHAR(80) NOT NULL DEFAULT 'kolkostruva.bg',
    PRIMARY KEY (retailer_code, ekatte_code, category_code),
    CONSTRAINT ck_category_price_positive CHECK (price_eur > 0),
    CONSTRAINT ck_category_promo_positive CHECK (promo_price_eur IS NULL OR promo_price_eur > 0),
    CONSTRAINT ck_category_items_positive CHECK (item_count > 0),
    CONSTRAINT ck_category_ekatte_length CHECK (length(ekatte_code) = 5)
);

CREATE INDEX IF NOT EXISTS category_price_by_place
    ON category_price_observations (ekatte_code, observed_on);
