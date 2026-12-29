const assert = require("node:assert/strict");
const loadTS = require("./load-typescript.cjs");
const load = (name, dependencies) => loadTS("src/catalog/" + name + ".ts", dependencies);

const saved = new Map();
const storage = {
  getItem: async key => saved.get(key) ?? null,
  setItem: async (key, value) => saved.set(key, value),
  removeItem: async key => saved.delete(key),
  multiRemove: async keys => keys.forEach(key => saved.delete(key)),
};
const storageModule = { default: storage };
const scope = { category: "fuel", localityId: "sofia" };
const price = {
  product_id: "a95", branch_id: "sofia-1", price_eur: 1.31, verified_at: new Date().toISOString(),
  expires_at: new Date(Date.now() + 60000).toISOString(),
};
const offer = {
  product_id: "a95", retailer_code: "chain", price_eur: "1.31",
  valid_until: price.expires_at, price_scope: "NATIONAL_ONLINE",
};
const station = { id: "sofia-1", address: "Test address", retailer_name: "Test", retailer_code: "chain" };
const paths = [];
let fetchResult = async path => path.includes("stores?") ? [station] :
  path.includes("national-offers?") ? [offer] : [price];
const mockApi = {
  API_BASE_URL: "https://fixture.invalid",
  httpStatus: error => error.status ?? null,
  api: async path => {
    paths.push(path);
    if (path.startsWith("/api/v1/fuel-snapshot?")) throw Object.assign(new Error("HTTP 404"), { status: 404 });
    return fetchResult(path);
  },
};
const modules = { "@react-native-async-storage/async-storage": storageModule, "../api": mockApi };
const schedule = load("priceSchedule", {});
const fuelReference = load("fuelReference", { "./fuelReference.json": { default: require("../src/catalog/fuelReference.json") } });
const catalogue = load("catalogData", {
  ...modules, "./cache": load("cache", modules), "./priceSchedule": schedule, "./fuelReference": fuelReference,
  "./categoryPrices": load("categoryPrices", {}),
});

(async () => {
  const signal = new AbortController().signal;
  const { pricesResource, storesResource, onlineResource, clearLocalCatalogs } = catalogue;
  await pricesResource.load(scope, signal);
  await storesResource.load(scope, signal);
  await onlineResource.load(scope, signal);

  let cached;
  let respond;
  fetchResult = () => new Promise(resolve => { respond = resolve; });
  const before = paths.length;
  const first = pricesResource.load(scope, signal, true, rows => { cached = rows; });
  const second = pricesResource.load(scope, signal, true);
  await new Promise(resolve => setImmediate(resolve));
  assert.deepEqual(cached, [price]);
  assert.equal(paths.length - before, 1);
  const replacement = { ...price, price_eur: 1.43 };
  respond([replacement]);
  assert.deepEqual(await Promise.all([first, second]), [[replacement], [replacement]]);

  fetchResult = async () => { throw new Error("Server unreachable"); };
  cached = undefined;
  await assert.rejects(pricesResource.load({ ...scope, localityId: "plovdiv" }, signal, false,
    rows => { cached = rows; }), /unreachable/);
  assert.equal(cached, undefined);

  await assert.rejects(pricesResource.load(scope, signal, true, rows => { cached = rows; }), /unreachable/);
  assert.deepEqual(cached, [replacement]);
  const onlineKey = Array.from(saved.keys()).find(key => key.endsWith(":online:fuel"));
  const retained = { ...offer, collected_at: "2026-12-20T10:00:00Z", reference_date: "2026-12-20T10:00:00Z", valid_until: new Date(Date.now() - 60000).toISOString() };
  const cachedFuel = JSON.parse(saved.get(onlineKey));
  saved.set(onlineKey, JSON.stringify({ ...cachedFuel, rows: [retained] }));
  const { fuelDisplayOffers, fuelIds } = fuelReference;
  const bundledFuelObserved = Date.parse(require("../src/catalog/fuelReference.json").observed_at);
  assert.equal(fuelReference.countryFuelReference("petrol", bundledFuelObserved + 6 * 86400000).is_stale, true);
  assert.equal(fuelReference.countryFuelReference("petrol", bundledFuelObserved + 13 * 86400000).is_stale, true);
  assert.equal(fuelReference.countryFuelReference("petrol", bundledFuelObserved + 15 * 86400000), undefined);
  assert.equal(fuelDisplayOffers([retained]).find(row => row.retailer_code === "chain").reference_date,
    retained.collected_at);
  assert.equal(fuelDisplayOffers([retained]).find(row => row.retailer_code === "chain").is_stale, true);
  assert.equal(fuelDisplayOffers([], Date.parse("2026-12-20T00:00:00+02:00")).some(row => row.product_id === fuelIds.petrol && row.is_stale && !row.reference_date), true);
  const retainedAsStale = { ...retained, is_stale: true };
  assert.deepEqual(await onlineResource.load(scope, signal, true), [retainedAsStale]);
  fetchResult = async () => [];
  assert.deepEqual(await onlineResource.load(scope, signal, true), [retainedAsStale]);
  fetchResult = async () => { throw new Error("Server unreachable"); };
  const expired = JSON.parse(saved.get(onlineKey));
  expired.rows[0].valid_until = "2020-01-01";
  saved.set(onlineKey, JSON.stringify(expired));
  await assert.rejects(onlineResource.load(scope, signal, true, rows => { cached = rows; }), /unreachable/);
  assert.deepEqual(cached, []);

  const dateNow = Date.now;
  let time = Date.parse("2026-11-26T04:59:59Z"); // 06:59:59 in Sofia (winter)
  const reference = { ...offer, source_reference: "https://retailer.example/published", valid_until: "2026-11-27T04:30:00.000Z" };
  const publishedScope = { category: "groceries", localityId: "" };
  Date.now = () => time;
  try {
    assert.equal(schedule.publishedPriceWindow(time), "2026-11-25:07");
    assert.equal(schedule.publishedPriceWindow(Date.parse("2026-11-26T05:00:00Z")), "2026-11-26:07");
    assert.equal(schedule.publishedPriceWindow(Date.parse("2026-07-08T03:59:59Z")), "2026-07-07:07");
    assert.equal(schedule.publishedPriceWindow(Date.parse("2026-07-08T04:00:00Z")), "2026-07-08:07");
    assert.equal(schedule.publishedPriceWindow(Date.parse("2027-01-01T01:00:00Z")), "2026-12-31:07");
    fetchResult = async () => [reference];
    await onlineResource.load(publishedScope, signal);
    let earlier = paths.length;
    assert.deepEqual(await onlineResource.load(publishedScope, signal, false), [reference]);
    assert.equal(paths.length, earlier);
    await onlineResource.load(publishedScope, signal, true);
    assert.equal(paths.length, earlier + 1);

    // There is no 18:00 refresh boundary: both sides of 18:00 share one daily window.
    const beforeEvening = Date.parse("2026-11-26T15:59:59Z"); // 17:59:59 Sofia
    const afterEvening = Date.parse("2026-11-26T16:00:00Z"); // 18:00 Sofia
    const lateEvening = Date.parse("2026-11-26T21:00:00Z"); // 23:00 Sofia
    assert.equal(schedule.publishedPriceWindow(beforeEvening), "2026-11-26:07");
    assert.equal(schedule.publishedPriceWindow(afterEvening), "2026-11-26:07");
    assert.equal(schedule.publishedPriceWindow(lateEvening), "2026-11-26:07");
    time = beforeEvening;
    Date.now = () => time;
    earlier = paths.length;
    assert.deepEqual(await onlineResource.load(publishedScope, signal), [reference]);
    // Crossing 07:00 starts the new daily window; 18:00 must not start another one.
    assert.equal(paths.length, earlier + 1);
    time = afterEvening;
    assert.deepEqual(await onlineResource.load(publishedScope, signal), [reference]);
    assert.equal(paths.length, earlier + 1);

    fetchResult = async () => { throw new Error("Server unreachable"); };
    assert.deepEqual(await onlineResource.load(publishedScope, signal, false, rows => { cached = rows; }), [reference]);
    assert.deepEqual(cached, [reference]);
    fetchResult = async () => [];
    assert.deepEqual(await onlineResource.load(publishedScope, signal), [reference]);
    earlier = paths.length;
    assert.deepEqual(await onlineResource.load(publishedScope, signal), [reference]);
    assert.equal(paths.length, earlier);
    time = Date.parse(reference.valid_until);
    assert.deepEqual(await onlineResource.load(publishedScope, signal), [{ ...reference, is_stale: true }]);
    earlier = paths.length;
    const recovered = { ...reference, valid_until: "2026-11-27T19:00:00.000Z" };
    fetchResult = async () => [recovered];
    assert.deepEqual(await onlineResource.load(publishedScope, signal), [{ ...reference, is_stale: true }]);
    assert.equal(paths.length, earlier);
    assert.deepEqual(await onlineResource.load(publishedScope, signal, true), [recovered]);
    assert.equal(paths.length, earlier + 1);
    assert.deepEqual(await onlineResource.load(publishedScope, signal, false), [recovered]);
    assert.equal(paths.length, earlier + 1);
  } finally {
    Date.now = dateNow;
  }

  await clearLocalCatalogs();
  assert.equal(saved.size, 0);

  let task;
  let registered = { name: "spestovnik-catalog-sync", minimumInterval: 60 };
  let unregistered = false;
  saved.set("spestovnik-catalog-sync:schedule-version", "1");
  const product = { id: "a95", name: "A95", category_code: "fuel", fuel_type: "petrol" };
  saved.set("saved-locality", JSON.stringify({ locality: { id: "sofia" } }));
  fetchResult = async path => {
    if (path.includes("products?")) return [product];
    if (path.includes("/catalog/")) return { schema_version: 1, products: [] };
    if (path.includes("stores?")) return [station];
    return path.includes("national-offers?") ? [offer] : [price];
  };
  const background = load("backgroundSync", {
    ...modules, "react-native": { Platform: { OS: "android" } },
    "expo-task-manager": {
      defineTask: (_name, perform) => { task = perform; },
      isAvailableAsync: async () => true,
      isTaskRegisteredAsync: async () => Boolean(registered),
    },
    "expo-background-task": {
      getStatusAsync: async () => 2, BackgroundTaskStatus: { Available: 2 },
      BackgroundTaskResult: { Success: 1, Failed: 2 },
      unregisterTaskAsync: async name => {
        assert.equal(name, "spestovnik-catalog-sync");
        registered = undefined;
        unregistered = true;
      },
      registerTaskAsync: async (name, options) => { registered = { name, ...options }; },
    },
    "../localData": { savedListKey: "saved-locality" }, "./catalogData": catalogue, "./dailySync": load("dailySync", {}),
  });
  await background.enableCatalogSync();
  assert.equal(unregistered, true);
  assert.deepEqual(registered, { name: "spestovnik-catalog-sync", minimumInterval: 15 });
  assert.equal(saved.get("spestovnik-catalog-sync:schedule-version"), "2");
  paths.length = 0;
  const beforeTask = Date.now;
  Date.now = () => Date.parse("2026-11-26T08:00:00Z");
  try {
    assert.equal(await task(), 1);
    assert.equal(saved.get("spestovnik-catalog-sync:last-successful-day"), "2026-11-26");
    const requestsAfterFirstRun = paths.length;
    assert.equal(await task(), 1);
    assert.equal(paths.length, requestsAfterFirstRun);
  } finally {
    Date.now = beforeTask;
  }
  // The scheduled task also reads the category prices of the saved place.
  assert.equal(paths.length, 11);
  assert.equal(paths.filter(path => path.includes("locality_id=sofia")).length, 6);
  assert.equal(paths.filter(path => path.startsWith("/api/v1/category-prices?locality_id=sofia")).length, 1);
  assert(Array.from(saved.values()).some(value => value.includes('"fuel_type":"petrol"')));
  console.log("Catalogue sync checks passed: scoped first paint, shared reads, outage fallback, offer expiry, local reset and scheduled Android task.");
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
