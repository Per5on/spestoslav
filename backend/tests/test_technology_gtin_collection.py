import json
from pathlib import Path
import sys

import httpx

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(SCRIPTS))

import collect_techmart_offers as techmart
from gtin import valid_gtin
from refresh_live_prices import render_product_offers

GTIN = "6932554493271"


def product_page(gtin=GTIN, url="https://techmart.bg/test-phone"):
    product = {
        "@type": "Product",
        "sku": "46637",
        "name": "Test phone",
        "gtin13": gtin,
        "offers": {
            "@type": "Offer",
            "price": "199.99",
            "priceCurrency": "EUR",
            "availability": "https://schema.org/InStock",
            "url": url,
        },
    }
    return '<script type="application/ld+json">' + json.dumps(product) + '</script>'


def test_gtin_checksum_and_length():
    assert valid_gtin(GTIN) == GTIN
    assert valid_gtin("6932554493272") is None
    assert valid_gtin("12345") is None
    assert valid_gtin("６９３２５５４４９３２７１") is None


def test_techmart_parser_extracts_only_valid_gtin():
    html = product_page()
    assert techmart.offer_details(
        html, "46637", source_url="https://techmart.bg/test-phone",
        product_name="Test phone",
    ) == ("199.99", GTIN)

    assert techmart.offer_details(
        product_page("6932554493272"), "46637",
        source_url="https://techmart.bg/test-phone",
        product_name="Test phone",
    ) == ("199.99", None)


def test_collector_emits_gtin(monkeypatch, tmp_path):
    catalogue = tmp_path / "catalogue.json"
    catalogue.write_text(json.dumps({"products": [{
        "source_product_code": "46637",
        "source_url": "https://techmart.bg/test-phone",
        "name": "Test phone",
    }]}))
    monkeypatch.setattr(techmart, "CATALOGUE", catalogue)
    monkeypatch.setattr(techmart.time, "sleep", lambda _: None)

    def respond(request):
        if request.url.path == "/robots.txt":
            return httpx.Response(200, text="User-agent: *\\nAllow: /")
        return httpx.Response(200, text=product_page())

    with httpx.Client(transport=httpx.MockTransport(respond)) as client:
        rows = list(techmart.collect(["46637"], client))

    assert len(rows) == 1
    assert rows[0]["gtin"] == GTIN
    assert rows[0]["price"] == "199.99"


def test_publication_sql_registers_verified_gtin_without_ambiguous_mapping():
    sql = render_product_offers("technology", [{
        "code": "46637",
        "retailer": "techmart",
        "url": "https://techmart.bg/test-phone",
        "price": "199.99",
        "gtin": GTIN,
        "observed": "2026-12-19T10:00:00+00:00",
        "expires": "2026-12-19T22:00:00+00:00",
    }])

    assert "INSERT INTO product_barcodes" in sql
    assert "'TECHMART_JSONLD',TRUE" in sql
    assert "ON CONFLICT (barcode) DO NOTHING" in sql
    assert "count(DISTINCT other.product_id)" in sql
    assert "i.source_product_code=o.code AND i.source_url=o.url" in sql
    assert "pb.verified IS TRUE" in sql
    assert "barcode_inserted" in sql
