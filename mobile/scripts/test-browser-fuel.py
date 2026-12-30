"""Measure first fuel price and check locality isolation and older-host fallback."""

import argparse
import asyncio
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import median
from urllib.request import urlopen

from playwright.async_api import async_playwright, expect

API = "http://127.0.0.1:8774"
WEB = "http://127.0.0.1:8775"
PRICE = "1.45 €/L"
NOTICE = "Няма налични цени за това гориво."


async def trial(browser, locality, delay, legacy=False):
    context = await browser.new_context(viewport={"width": 390, "height": 844})
    await context.add_init_script(
        f"localStorage.setItem('spestovnik-preview-001', {json.dumps(json.dumps({'locality': locality, 'basket': []}))})"
    )
    page = await context.new_page()
    requests = []

    async def intercept(route):
        path = route.request.url.split("/api/v1/")[1]
        if path.startswith("fuel-snapshot?") or "category_code=fuel" in path:
            requests.append(path.split("?")[0])
            if legacy and path.startswith("fuel-snapshot?"):
                await route.fulfill(status=404, json={"detail": "Older fixture API"})
                return
            await asyncio.sleep(delay / 1000)
        await route.continue_()

    try:
        await page.route(API + "/api/v1/**", intercept)
        await page.route("https://bg.fuelo.net/img/logos/**", lambda route: route.abort())
        await page.goto(WEB, wait_until="domcontentloaded")
        tab = page.get_by_role("tab", name="Горива", exact=True)
        await page.evaluate("window.fuelStart = performance.now()")
        await tab.click()
        # The app intentionally opens with Автогаз selected. Select petrol before
        # asserting the petrol fixture price so this measures the intended UI path.
        await page.get_by_role("radio", name="Бензин 95", exact=True).click()
        await page.wait_for_function(
            """price => {
                if (!window.fuelResult && document.body.innerText.includes(price)) {
                    window.fuelResult = {
                        fromTab: Math.round(performance.now() - window.fuelStart),
                        fromNavigation: Math.round(performance.now())
                    };
                }
                return Boolean(window.fuelResult);
            }""",
            arg=PRICE,
            timeout=10000,
        )
        await expect(page.get_by_test_id("brand-mark").first).to_be_visible()
        await expect(page.get_by_test_id("brand-mark-fallback").first).to_be_visible()
        if delay:
            # Current station prices do not carry the "last reference price" label.
            await expect(page.get_by_text(PRICE, exact=True)).to_be_visible()
            await expect(page.get_by_text(NOTICE, exact=True)).to_have_count(0)
        result = await page.evaluate("window.fuelResult")
        expected = (
            ["fuel-snapshot", "national-offers", "prices/current", "products", "stores"]
            if legacy else ["fuel-snapshot"]
        )
        assert sorted(requests) == expected, requests
        if legacy:
            await page.get_by_test_id("location-search").fill("Пловдив")
            await page.get_by_role("button", name="Пловдив", exact=False).first.click()
            await expect(page.get_by_text(PRICE, exact=True)).to_have_count(0)
        return result
    finally:
        await context.close()


async def check_online_and_empty_states(browser, locality):
    context = await browser.new_context(viewport={"width": 390, "height": 844})
    await context.add_init_script(
        f"localStorage.setItem('spestovnik-preview-001', {json.dumps(json.dumps({'locality': locality, 'basket': []}))})"
    )
    page = await context.new_page()

    async def online_only(route):
        response = await route.fetch()
        payload = await response.json()
        payload["prices"] = []
        product = next(row for row in payload["products"] if row["fuel_type"] == "petrol")
        store = payload["stores"][0]
        payload["online"] = [{
            "product_id": product["id"],
            "retailer_code": store["retailer_code"],
            "price_eur": "1.87",
            "price_scope": "NATIONAL_ONLINE",
            "valid_until": (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat(),
        }]
        await route.fulfill(response=response, json=payload)

    try:
        await page.route(API + "/api/v1/fuel-snapshot?*", online_only)
        await page.goto(WEB, wait_until="domcontentloaded")
        await page.get_by_role("tab", name="Горива", exact=True).click()
        await expect(page.get_by_text("1.87 €/L", exact=True)).to_be_visible()
        await expect(page.get_by_text("1 клон", exact=True)).to_be_visible()
        await expect(page.get_by_text(NOTICE, exact=True)).to_have_count(0)
        await page.get_by_role("radio", name="Дизел", exact=True).click()
        # This fixture has no collection timestamp; never relabel the source date as refreshed-on.
        await expect(page.get_by_text("Обновено на", exact=False)).to_have_count(0)
        await expect(page.get_by_role("button", name="KARAI", exact=True)).to_have_count(0)
        await expect(page.get_by_text(NOTICE, exact=True)).to_have_count(0)
        await page.get_by_role("radio", name="Бензин 98+", exact=True).click()
        await expect(page.get_by_role("button", name="Виж цените във Fuelo", exact=True)).to_have_count(0)
        await expect(page.get_by_text(NOTICE, exact=True)).to_have_count(0)
    finally:
        await context.close()


async def check_cold_offline_fallback(browser):
    context = await browser.new_context(viewport={"width": 390, "height": 844})
    page = await context.new_page()
    try:
        # Keep this fallback test deterministic as the bundled reference ages.
        reference = json.loads(
            (Path(__file__).resolve().parents[1] / "src/catalog/fuelReference.json").read_text()
        )
        reference_time = datetime.fromisoformat(reference["observed_at"]) + timedelta(days=1)
        await page.add_init_script(
            f"Date.now = () => {int(reference_time.timestamp() * 1000)}"
        )
        await page.route(API + "/api/v1/**", lambda route: route.abort())
        await page.goto(WEB, wait_until="domcontentloaded")
        tab = page.get_by_role("tab", name="Горива", exact=True)
        await page.evaluate("window.fuelStart = performance.now()")
        await tab.click()
        try:
            await page.wait_for_function(
                "() => document.body.innerText.includes('1.43 €/L')",
                timeout=2000,
            )
        except Exception as exc:
            from playwright.async_api import TimeoutError as PlaywrightTimeoutError
            if not isinstance(exc, PlaywrightTimeoutError):
                raise
            raise AssertionError("Bundled offline fuel price did not render") from exc
        elapsed = await page.evaluate(
            "Math.round(performance.now() - window.fuelStart)"
        )
        assert elapsed is not None
        for grade, price in [("Дизел", "1.73 €/L"), ("Автогаз", "0.77 €/L"), ("Дизел +", "1.96 €/L"), ("Бензин 98+", "1.65 €/L")]:
            await page.get_by_role("radio", name=grade, exact=True).click()
            await expect(page.get_by_text(price, exact=True).first).to_be_visible()
        await expect(page.get_by_text(NOTICE, exact=True)).to_have_count(0)
        return elapsed
    finally:
        await context.close()


async def main(output):
    with urlopen(API + "/api/v1/localities?q=Sofija", timeout=10) as response:
        sofia = json.load(response)[0]
    with urlopen(
        API + "/api/v1/fuel-snapshot?locality_id=" + sofia["id"], timeout=10
    ) as response:
        snapshot = json.load(response)

    petrol = next(
        (product for product in snapshot["products"] if product.get("fuel_type") == "petrol"),
        None,
    )
    assert petrol is not None, "Fuel snapshot has no petrol product"
    petrol_price = next(
        (
            price for price in snapshot["prices"]
            if price["product_id"] == petrol["id"]
            and abs(float(price["price_eur"]) - 1.45) < 0.0001
        ),
        None,
    )
    assert petrol_price is not None, (
        "Fuel snapshot does not contain the expected synthetic 1.45 €/L petrol price"
    )
    branch = next(
        (store for store in snapshot["stores"] if store["id"] == petrol_price["branch_id"]),
        None,
    )
    assert branch is not None, "Fuel price references a branch absent from the snapshot"
    runtime_trace = {
        "locality": sofia.get("name_bg") or sofia["name"],
        "locality_id": sofia["id"],
        "request": "/api/v1/fuel-snapshot",
        "http_status": 200,
        "product": petrol["name"],
        "product_id": petrol["id"],
        "price_eur_per_litre": petrol_price["price_eur"],
        "branch": branch["retailer_name"],
        "branch_id": branch["id"],
        "source": petrol_price["source"],
    }
    output.mkdir(parents=True)
    (output / "runtime-trace.json").write_text(json.dumps(runtime_trace, indent=2) + "\n")
    print("Fuel runtime trace: " + json.dumps(runtime_trace), flush=True)
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(args=["--no-sandbox"])
        await check_online_and_empty_states(browser, sofia)
        results = {"cold-offline": {"firstBundledPriceFromTabMs": await check_cold_offline_fallback(browser)}}
        for label, delay, legacy, count in [
            ("loopback", 0, False, 5), ("100-ms", 100, False, 5),
            ("300-ms", 300, False, 5), ("legacy-100-ms", 100, True, 1),
        ]:
            trials = [await trial(browser, sofia, delay, legacy) for _ in range(count)]
            results[label] = {
                "trials": trials,
                "medianFromTabMs": median(entry["fromTab"] for entry in trials),
                "medianFromNavigationMs": median(entry["fromNavigation"] for entry in trials),
            }
        (output / "timings.json").write_text(json.dumps(results, indent=2) + "\n")
        print(json.dumps(results))
        await browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    asyncio.run(main(args.output_dir))
