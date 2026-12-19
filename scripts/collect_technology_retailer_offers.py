"""Collect exact-GTIN technology offers from official retailer brochure pages."""

from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from html.parser import HTMLParser
import json
import time
from urllib.parse import urljoin, urlsplit
from urllib.robotparser import RobotFileParser

import httpx

from collect_techmart_offers import AGENT


STOREFRONTS = {
    "technomarket": {
        "base": "https://www.technomarket.bg",
        "landing": "https://www.technomarket.bg/promocii/ot-broshurata",
        "delay": 2,
    },
    "zora": {
        "base": "https://zora.bg",
        "landing": "https://zora.bg/page/natsionalna-broshura",
        "delay": 3,
    },
}


class ProductData(HTMLParser):
    def __init__(self):
        super().__init__()
        self.scripts = []
        self._parts = None

    def handle_starttag(self, tag, attrs):
        if tag == "script" and dict(attrs).get("type", "").lower() == "application/ld+json":
            self._parts = []

    def handle_data(self, data):
        if self._parts is not None:
            self._parts.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._parts is not None:
            raw = "".join(self._parts)
            self._parts = None
            try:
                self.scripts.append(json.loads(raw))
            except ValueError:
                pass


def product_nodes(value):
    """Find Product objects anywhere in JSON-LD, including graphs and item lists."""
    if isinstance(value, list):
        for item in value:
            yield from product_nodes(item)
    elif isinstance(value, dict):
        kind = value.get("@type", [])
        if isinstance(kind, str):
            kind = [kind]
        if "Product" in kind:
            yield value
        for key, child in value.items():
            if key not in ("@context",):
                yield from product_nodes(child)


def valid_gtin(value):
    value = str(value or "").strip()
    if not value.isdigit() or len(value) not in (8, 12, 13, 14):
        return None
    digits = [int(x) for x in value]
    check = digits.pop()
    total = sum(d * (3 if (len(digits) - i) % 2 else 1)
                for i, d in enumerate(digits))
    return value if (10 - total % 10) % 10 == check else None


def page_products(html):
    parser = ProductData()
    parser.feed(html)
    for document in parser.scripts:
        yield from product_nodes(document)


def product_gtin(product):
    for field in ("gtin14", "gtin13", "gtin12", "gtin8", "gtin"):
        value = valid_gtin(product.get(field))
        if value:
            return value
    return None


def extract_offer(product, page_url):
    offer = product.get("offers")
    if isinstance(offer, list):
        offer = offer[0] if len(offer) == 1 else None
    if not isinstance(offer, dict) or offer.get("@type") != "Offer":
        return None
    if offer.get("priceCurrency") != "EUR":
        return None
    if offer.get("availability") not in (
        "https://schema.org/InStock",
        "http://schema.org/InStock",
    ):
        return None

    published_url = offer.get("url")
    if published_url and urljoin(page_url, published_url) != page_url:
        return None

    try:
        price = Decimal(str(offer.get("price")))
    except (InvalidOperation, TypeError):
        return None
    if not price.is_finite() or not 0 < price <= 9999999:
        return None
    if price.as_tuple().exponent < -2:
        return None
    return str(price)


def collect(retailer, client, failed_sku=None, max_products=150):
    # Technomarket's brochure links currently resolve to campaign pages,
    # not verified product pages. Do not collect from them yet.
    if retailer != "zora":
        return

    config = STOREFRONTS[retailer]
    base = config["base"]
    landing_urls = [
        config["landing"],
        base + "/page/uredi-v-akciya",
    ]

    try:
        robots_response = client.get(base + "/robots.txt")
        robots_response.raise_for_status()
        robots = RobotFileParser()
        robots.parse(robots_response.text.splitlines())
    except httpx.HTTPError:
        return

    crawl_delay = max(
        config["delay"],
        robots.crawl_delay(AGENT) or robots.crawl_delay("*") or 0,
    )

    class ProductLinks(HTMLParser):
        def __init__(self):
            super().__init__()
            self.urls = set()

        def handle_starttag(self, tag, attrs):
            if tag != "a":
                return
            href = dict(attrs).get("href")
            if not href:
                return
            url = urljoin(base, href)
            parsed = urlsplit(url)
            if (
                parsed.scheme == "https"
                and parsed.netloc == urlsplit(base).netloc
                and parsed.path.startswith("/product/")
            ):
                self.urls.add(url.split("#", 1)[0])

    product_urls = set()
    for landing in landing_urls:
        if not robots.can_fetch(AGENT, landing):
            continue
        time.sleep(crawl_delay)
        try:
            response = client.get(landing)
            response.raise_for_status()
        except httpx.HTTPError:
            continue

        links = ProductLinks()
        links.feed(response.text)
        product_urls.update(links.urls)

    seen_gtins = set()
    for url in sorted(product_urls)[:max_products]:
        if not robots.can_fetch(AGENT, url):
            continue

        time.sleep(crawl_delay)
        try:
            client.cookies.clear()
            response = client.get(url)
            response.raise_for_status()

            products = [
                product for product in page_products(response.text)
                if product_gtin(product)
            ]
            if len(products) != 1:
                continue

            product = products[0]
            gtin = product_gtin(product)
            if gtin in seen_gtins:
                continue

            price = extract_offer(product, str(response.url))
            if price is None:
                if failed_sku:
                    failed_sku(gtin)
                continue

        except (httpx.HTTPError, ValueError):
            continue

        seen_gtins.add(gtin)
        observed = datetime.now(timezone.utc)
        yield {
            "code": gtin,
            "gtin": gtin,
            "retailer": retailer,
            "url": str(response.url),
            "price": price,
            "observed": observed.isoformat(),
            "expires": (observed + timedelta(hours=24)).isoformat(),
        }
