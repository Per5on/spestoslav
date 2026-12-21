const assert = require("node:assert/strict");
const load = require("./load-typescript.cjs");
const model = load("src/catalog/model.ts");
const categoryPrices = load("src/catalog/categoryPrices.ts");
const choices = load("src/catalog/groceryChoices.ts", { "./model": model });
const comparison = load("src/catalog/productComparison.ts", { "./groceryChoices": choices, "./model": model });
const { flattenCategoryPrices, categoryOffers } = categoryPrices;

const butterLabel = "Краве масло от 125 гр. до 250 гр.";
const bananaLabel = "Банани 1кг";
const grocery = (id, name, source_category, extra = {}) =>
  ({ id, name, category_code: "groceries", source_category, ...extra });
const products = [
  grocery("b125", "Масло Клевър 125 г", butterLabel, { package_quantity: 125, package_unit: "г" }),
  grocery("b250", "Масло Бор Чвор 250 г", butterLabel, { package_quantity: 250, package_unit: "г" }),
  grocery("ban", "Банани", bananaLabel),
  grocery("bread", "Хляб", "Бял хляб от 500 гр. до 1 кг"),
  { ...grocery("demo", "Демо масло", butterLabel), is_demo: true },
  { id: "router", name: "Рутер", category_code: "technology", source_category: butterLabel },
];
const response = {
  categories: [
    { category_code: 12, label: butterLabel, offers: [
      { retailer_code: "billa", price_eur: "1.2900", promo_price_eur: null, item_count: 24, observed_on: "2026-12-01", collected_at: "2026-12-02T10:00:00Z", source: "kolkostruva.bg" },
      { retailer_code: "lidl", price_eur: "1.3900", promo_price_eur: "1.1000", item_count: 34, observed_on: "2026-12-01", collected_at: "2026-12-02T10:00:00Z", source: "kolkostruva.bg" },
      { retailer_code: "kaufland", price_eur: "1.4900", promo_price_eur: "2.4900", item_count: 27, observed_on: "2026-12-01", collected_at: "2026-12-02T10:00:00Z", source: "kolkostruva.bg" },
      { retailer_code: "bad", price_eur: "0", promo_price_eur: null, item_count: 1, observed_on: "2026-12-01", collected_at: "2026-12-02T10:00:00Z", source: "kolkostruva.bg" },
      { retailer_code: "undated", price_eur: "1.0000", promo_price_eur: null, item_count: 1, observed_on: "yesterday", source: "kolkostruva.bg" },
    ] },
    { category_code: 52, label: bananaLabel, offers: [
      { retailer_code: "billa", price_eur: "1.8400", promo_price_eur: null, item_count: 2, observed_on: "2026-12-01", collected_at: "2026-12-02T10:00:00Z", source: "kolkostruva.bg" },
    ] },
  ],
};

// 1. The server response becomes dated reference offers for every product of the category.
const rows = flattenCategoryPrices(response);
assert.equal(rows.length, 6);
assert.deepEqual(flattenCategoryPrices({}), []);
assert.deepEqual(flattenCategoryPrices(undefined), []);
const categoryNow = Date.parse("2026-12-05T00:00:00Z");
const offers = categoryOffers(rows, products, categoryNow);
const forProduct = id => offers.filter(offer => offer.product_id === id)
  .map(offer => [offer.retailer_code, offer.price_eur]).sort();
assert.deepEqual(forProduct("b125"), [["billa", "1.2900"], ["kaufland", "1.4900"], ["lidl", "1.1000"]]);
assert.deepEqual(forProduct("b125"), forProduct("b250"));
assert.deepEqual(forProduct("ban"), [["billa", "1.8400"]]);
assert.deepEqual(forProduct("bread"), []);
assert.deepEqual(forProduct("demo"), []);
assert.deepEqual(forProduct("router"), []);
assert(offers.every(offer => offer.price_scope === "CATEGORY_LOWEST" && offer.reference_date === "2026-12-02T10:00:00Z"));
assert(!offers.some(offer => ["bad", "undated"].includes(offer.retailer_code)));

// 2. Category snapshots age into stale references; newer exact offers win within a retailer.
const exact = { product_id: "b125", retailer_code: "billa", price_eur: "1.7000",
  observed_at: "2026-12-04T00:00:00Z", collected_at: "2026-12-04T01:00:00Z",
  valid_until: "2026-12-06T00:00:00Z", price_scope: "BRANCH" };
const index = model.indexIndicativePrices([...offers, exact], undefined, categoryNow);
const reversed = model.indexIndicativePrices([exact, ...offers], undefined, categoryNow);
assert.equal(reversed.chains.get("billa").get("b125").price_eur, "1.7000");
assert.equal(index.chains.get("billa").get("b125").price_eur, "1.7000");
assert.equal(index.chains.get("lidl").get("b125").reference_date, "2026-12-02T10:00:00Z");
assert.equal(index.referenceDates.get("b250"), "2026-12-02T10:00:00Z");
const staleOffers = categoryOffers(rows, products, Date.parse("2026-12-20T00:00:00Z"));
assert(staleOffers.every(offer => offer.is_stale));
assert(model.indexIndicativePrices(staleOffers, undefined, Date.parse("2026-12-20T00:00:00Z")).stalePrices.has("b125"));
assert.equal(categoryOffers(rows, products, Date.parse("2027-01-05T00:00:00Z")).length, 0);

// 3. Comparison: one row per chain per category, a fold for several variants, no unit price, never "lowest".
const stores = [{ retailer_code: "billa", retailer_name: "Billa" }, { retailer_code: "lidl", retailer_name: "Lidl" },
  { retailer_code: "kaufland", retailer_name: "Kaufland" }];
const staleComparison = comparison.comparePublishedProducts([products[0]], products, staleOffers, stores, Date.parse("2026-12-20T00:00:00Z"));
assert(staleComparison.groups[0].rows.every(row => row.isStale && !row.lowest));

const result = comparison.comparePublishedProducts([products[0]], products, offers, stores, categoryNow);
const butter = result.groups.find(group => group.title === "Краве масло");
assert.equal(butter.rows.length, 3);
assert.deepEqual(butter.rows.map(row => row.retailerCode), ["lidl", "billa", "kaufland"]);
assert(butter.rows.every(row => row.categoryLabel === butterLabel && row.basis === "package" &&
  row.lowest === false && row.referenceDate === "2026-12-02T10:00:00Z" && row.price === row.unitPrice));
assert.deepEqual(butter.rows[0].variants.map(variant => variant.id), ["b250", "b125"]); // sorted by name
const single = comparison.comparePublishedProducts([products[2]], products, offers, stores, categoryNow);
assert.equal(single.groups[0].rows.length, 1);
assert.equal(single.groups[0].rows[0].variants.length, 1);
const withExact = comparison.comparePublishedProducts([products[0]], products, [...offers, exact], stores, categoryNow);
const mixed = withExact.groups.find(group => group.title === "Краве масло").rows;
const billaRows = mixed.filter(row => row.retailerCode === "billa");
// Billa has an exact price for the 125 g butter only; the category price still covers the other variant.
assert.equal(billaRows.length, 2);
const billaExact = billaRows.find(row => !row.categoryLabel);
assert.equal(billaExact.price, 1.7);
assert.equal(billaExact.product.id, "b125");
assert.equal(billaExact.lowest, true);
const billaCategory = billaRows.find(row => row.categoryLabel);
assert.deepEqual(billaCategory.variants.map(variant => variant.id), ["b250"]);
assert.equal(mixed.filter(row => row.categoryLabel).length, 3);
console.log("Category price checks passed: dated reference offers, exact prices win, one row per chain and category.");

// 4. The latest downloaded snapshot is cached; catalogue display applies its own freshness window.
const saved = new Map();
const storageModule = { default: {
  getItem: async key => saved.get(key) ?? null, setItem: async (key, value) => saved.set(key, value),
  removeItem: async key => saved.delete(key), multiRemove: async keys => keys.forEach(key => saved.delete(key)),
} };
let fetchResult = async () => response;
const paths = [];
const mockApi = { API_BASE_URL: "https://fixture.invalid", httpStatus: error => error.status ?? null,
  api: async path => { paths.push(path); return fetchResult(path); } };
const modules = { "@react-native-async-storage/async-storage": storageModule, "../api": mockApi };
const catalogData = load("src/catalog/catalogData.ts", {
  ...modules, "./cache": load("src/catalog/cache.ts", modules),
  "./priceSchedule": load("src/catalog/priceSchedule.ts", {}),
  "./fuelReference": load("src/catalog/fuelReference.ts", { "./fuelReference.json": { default: require("../src/catalog/fuelReference.json") } }),
  "./categoryPrices": categoryPrices,
});
(async () => {
  const signal = new AbortController().signal;
  const scope = { category: "groceries", localityId: "veliko-tarnovo" };
  const { categoryPricesResource } = catalogData;
  const first = await categoryPricesResource.load(scope, signal);
  assert.deepEqual(first.map(row => row.retailer_code), ["billa", "lidl", "kaufland", "billa"]);
  assert.deepEqual(paths, ["/api/v1/category-prices?locality_id=veliko-tarnovo"]);

  // A month later the server is unreachable: the last download is still returned.
  const key = [...saved.keys()].find(name => name.includes("category:groceries"));
  const snapshot = JSON.parse(saved.get(key));
  snapshot.savedAt = Date.now() - 30 * 24 * 3600 * 1000;
  snapshot.checkedAt = snapshot.savedAt;
  saved.set(key, JSON.stringify(snapshot));
  fetchResult = async () => { throw new Error("Server unreachable"); };
  let shown;
  const kept = await categoryPricesResource.load(scope, signal, true, rows => { shown = rows; });
  assert.deepEqual(shown, first);
  assert.deepEqual(kept, first);

  fetchResult = async () => ({ categories: [] });
  assert.deepEqual(await categoryPricesResource.load(scope, signal, true), first);
  fetchResult = async () => { throw new Error("Server unreachable"); };

  // Another place never sees these rows, and a failure with nothing saved is still an error.
  await assert.rejects(categoryPricesResource.load({ ...scope, localityId: "plovdiv" }, signal), /unreachable/);
  await categoryPricesResource.clear();
  assert.equal(saved.size, 0);
  console.log("Category price cache checks passed: shown immediately, a month-old download kept, failed refresh keeps the latest prices.");
})();

{
  const label = "Кисело мляко от 2 % до 3.6 % в кофички от 370 гр. до 500 гр.";
  const yogurt = grocery("y400", "КИС МЛЯКО 3.6%% 400ГР", label.replaceAll("%", "%%"),
    { package_quantity: "400", package_unit: "g" });
  const retailers = ["kaufland", "lidl", "billa", "metro", "burlex"];
  const rows = retailers.map(retailer_code => ({ retailer_code, category_code: 7, label,
    price_eur: "0.45", promo_price_eur: null, observed_on: "2026-12-09", item_count: 1 }));
  const grouped = choices.groupGroceryChoices([yogurt], categoryOffers(rows, [yogurt]));
  const compared = comparison.comparePublishedProducts(grouped.products, grouped.products, grouped.offers,
    retailers.map(retailer_code => ({ retailer_code, retailer_name: retailer_code })), Date.now());
  assert.equal(compared.groups[0].rows.length, 5);
  assert(compared.groups[0].rows.every(row => row.categoryLabel === label));
  assert.equal(categoryOffers(rows, [{ ...yogurt, source_category: label.replace("3.6", "4") }]).length, 0);
}
