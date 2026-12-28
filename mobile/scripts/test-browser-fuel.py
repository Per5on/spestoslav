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
        await page.goto(WEB, wait_until="domcontentloaded")
        tab = page.get_by_role("tab", name="Горива", exact=True)
        await tab.evaluate(
            """(el, price) => {
                const start = performance.now();
                function inspect() {
                    if (document.body.innerText.includes(price)) {
                        window.fuelResult = {
                            fromTab: Math.round(performance.now() - start),
                            fromNavigation: Math.round(performance.now())
                        };
                    } else requestAnimationFrame(inspect);
                }
                el.click();
                requestAnimationFrame(inspect);
            }""",
            PRICE,
        )
        if delay:
            await expect(page.get_by_text("Последна ориентировъчна цена", exact=False).first).to_be_visible()
            await expect(page.get_by_text(NOTICE, exact=True)).to_have_count(0)
        await page.wait_for_function("window.fuelResult", timeout=10000)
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
        await expect(page.get_by_test_id("fuel-row-1").get_by_role("radio")).to_have_count(3)
        await expect(page.get_by_test_id("fuel-row-2").get_by_role("radio")).to_have_count(4)
        toolbar_box = await page.get_by_test_id("catalog-toolbar").bounding_box()
        row_boxes = []
        for row_id, count in (("fuel-row-1", 3), ("fuel-row-2", 4)):
            row = page.get_by_test_id(row_id).get_by_role("radio")
            boxes = [await row.nth(index).bounding_box() for index in range(count)]
            assert all(box is not None for box in boxes)
            widths = [box["width"] for box in boxes]
            heights = [box["height"] for box in boxes]
            assert max(widths) - min(widths) <= 1, widths
            assert max(heights) - min(heights) <= 1, heights
            assert 34 <= min(heights) <= 42, heights
            row_boxes.append(boxes)
        assert toolbar_box is not None
        assert row_boxes[0][0]["x"] > toolbar_box["x"] + 2
        assert row_boxes[0][0]["y"] > toolbar_box["y"] + 2
        row_gap = row_boxes[1][0]["y"] - (row_boxes[0][0]["y"] + row_boxes[0][0]["height"])
        assert 2 <= row_gap <= 8, row_gap
        assert row_boxes[1][0]["y"] > row_boxes[0][0]["y"]
        await expect(page.get_by_role("radio", name="Метан", exact=True)).to_be_visible()
        await expect(page.get_by_role("radio", name="EV", exact=True)).to_be_visible()
        await expect(page.get_by_text("1.87 €/L", exact=True)).to_be_visible()
        await expect(page.get_by_text("1 клон", exact=True)).to_be_visible()
        await expect(page.get_by_text(NOTICE, exact=True)).to_have_count(0)
        await page.get_by_role("radio", name="Дизел", exact=True).click()
        await expect(page.get_by_text("Последна ориентировъчна цена", exact=False).first).to_be_visible()
        await expect(page.get_by_role("button", name="KARAI", exact=True)).to_have_count(0)
        await expect(page.get_by_text(NOTICE, exact=True)).to_have_count(0)
        await page.get_by_role("radio", name="Бензин 98+", exact=True).click()
        await expect(page.get_by_role("button", name="Виж цените във Fuelo", exact=True)).to_have_count(0)
        await expect(page.get_by_text(NOTICE, exact=True)).to_have_count(0)
        for fuel in ("Метан", "EV"):
            await page.get_by_role("radio", name=fuel, exact=True).click()
            await expect(page.get_by_test_id("fuel-price-unavailable")).to_have_text(
                "За този вид гориво все още няма проверени цени."
            )
            await expect(page.get_by_text("Последна ориентировъчна цена", exact=False)).to_have_count(0)
            await expect(page.get_by_text("1.87 €/L", exact=True)).to_have_count(0)
    finally:
        await context.close()


async def check_cold_offline_fallback(browser):
    context = await browser.new_context(viewport={"width": 390, "height": 844})
    page = await context.new_page()
    try:
        await page.route(API + "/api/v1/**", lambda route: route.abort())
        await page.goto(WEB, wait_until="domcontentloaded")
        tab = page.get_by_role("tab", name="Горива", exact=True)
        elapsed = await tab.evaluate(
            """el => new Promise(resolve => {
                const started = performance.now();
                el.click();
                function inspect() {
                    if (document.body.innerText.includes('1.44 €/L')) {
                        resolve(Math.round(performance.now() - started));
                    } else requestAnimationFrame(inspect);
                }
                requestAnimationFrame(inspect);
                setTimeout(() => resolve(null), 2000);
            })"""
        )
        assert elapsed is not None
        for grade, price in [("Дизел", "1.78 €/L"), ("Автогаз", "0.78 €/L")]:
            await page.get_by_role("radio", name=grade, exact=True).click()
            await expect(page.get_by_text(price, exact=True).first).to_be_visible()
        await expect(page.get_by_text(NOTICE, exact=True)).to_have_count(0)
        return elapsed
    finally:
        await context.close()


async def main(output):
    with urlopen(API + "/api/v1/localities?q=Sofija", timeout=5) as response:
        sofia = json.load(response)[0]
    output.mkdir(parents=True)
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
