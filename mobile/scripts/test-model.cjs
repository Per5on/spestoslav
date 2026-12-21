const loadTS = require("./load-typescript.cjs");
const fs = require("node:fs");
const assert = require("node:assert/strict");
const moduleObject = { exports: loadTS("src/catalog/model.ts") };
const {
  changeQuantity,
  comparePublishedBasket,
  groceryBranchOffers,
  moyatMagazinOffers,
  restoreBasket,
  lowestPrice,
  indexIndicativePrices,
  indexLowestPrices,
  groupFuelResults,
  prioritizePricedProducts,
  matchesProduct,
  duplicateProductQualifiers,
  filterLocalities,
} = moduleObject.exports;
const bananas = [
  { id: "first", category_code: "groceries", name: "БАНАНИ", source_product_code: "81590" },
  { id: "second", category_code: "groceries", name: " банани ", source_product_code: "88590" },
  { id: "bio", category_code: "groceries", name: "БИО БАНАНИ" },
];
const qualifiers = duplicateProductQualifiers([...bananas, bananas[0]]);
assert.deepEqual(
  prioritizePricedProducts(bananas, new Map([["bio", 1.4], ["second", 2.4]])).map(p => p.id),
  ["second", "bio", "first"],
);
assert.equal(prioritizePricedProducts(bananas, new Map()), bananas);
assert.deepEqual([...qualifiers], [["first", "81590"], ["second", "88590"]]);
assert.equal(matchesProduct(bananas[0], "81590", "БАНАНИ · 81590"), true);
assert.equal(matchesProduct(bananas[1], "81590", "БАНАНИ · 88590"), false);
assert.equal(duplicateProductQualifiers([
  { ...bananas[0], barcode: "4006381333931" }, bananas[1],
]).get("first"), "4006381333931");
const refreshTime = Date.parse("2026-11-23T10:00:00Z");
const onlineOffer = {
  product_id: "p1", retailer_code: "local", price_eur: "2.99",
  valid_until: "2026-11-23T12:00:00Z", price_scope: "NATIONAL_ONLINE",
};
const franchiseStores = [{ id: "moyat-a", retailer_code: "moyat_magazin" },
  { id: "moyat-b", retailer_code: "moyat_magazin" }];
const maximum = { product_id: "p1", branch_id: "moyat-a", price_eur: 1.69,
  source: "RETAILER_PROMO_MAXIMUM", verified_at: "2026-11-23T09:00:00Z", expires_at: onlineOffer.valid_until };
const maxima = moyatMagazinOffers([maximum, { ...maximum, branch_id: "out-of-town" }], franchiseStores, refreshTime);
assert.equal(maxima.length, 1);
assert.equal(maxima[0].price_scope, "PROMOTIONAL_MAXIMUM");
assert.equal(indexIndicativePrices(maxima, franchiseStores, refreshTime).promotionalMaxima.has("p1"), true);
assert.equal(comparePublishedBasket([{ product: { id: "p1" }, quantity: 2 }], maxima, franchiseStores, refreshTime).cheapest.items[0].promotional_maximum, true);
const actual = moyatMagazinOffers([{ ...maximum, branch_id: "moyat-b", source: "LOCAL", price_eur: 2.39 }], franchiseStores, refreshTime);
assert.equal(comparePublishedBasket([{ product: { id: "p1" }, quantity: 2 }], [...maxima, ...actual], franchiseStores, refreshTime).cheapest.total_eur, "4.7800");
const observedPrice = {
  ...maximum,
  source: "LOCAL",
  collected_at: "2026-11-23T09:30:00Z",
  observed_at: "2026-11-23T09:00:00Z",
};
const observedOffer = moyatMagazinOffers([observedPrice], franchiseStores, refreshTime)[0];
assert.equal(observedOffer.observed_at, "2026-11-23T09:00:00Z");
assert.equal(observedOffer.collected_at, "2026-11-23T09:30:00Z");
assert.equal(observedOffer.reference_date, "2026-11-23T09:30:00Z");
const unknownObservation = moyatMagazinOffers([
  { ...maximum, source: "LOCAL", collected_at: "2026-11-23T09:30:00Z" },
], franchiseStores, refreshTime)[0];
assert.equal(unknownObservation.observed_at, undefined);
assert.equal(unknownObservation.reference_date, "2026-11-23T09:30:00Z");
const olderOffer = { ...onlineOffer, observed_at: "2026-11-21T08:00:00Z", collected_at: "2026-11-21T09:00:00Z", price_eur: "1.00" };
const collectedExact = { ...onlineOffer, collected_at: "2026-11-22T09:00:00Z", reference_date: "2026-11-22T09:00:00Z" };
assert.equal(comparePublishedBasket([{ product: { id: "p1" }, quantity: 1 }], [collectedExact],
  [{ id: "store", retailer_code: "local", retailer_name: "Local" }], refreshTime).cheapest.indicative, false);
const newerOffer = { ...onlineOffer, observed_at: "2026-11-22T08:00:00Z", collected_at: "2026-11-22T09:00:00Z", price_eur: "1.50" };
assert.equal(indexIndicativePrices([olderOffer, newerOffer], undefined, refreshTime).chains.get("local").get("p1").price_eur, "1.50");
const olderExact = { ...newerOffer, retailer_code: "exact", price_scope: "BRANCH",
  observed_at: "2026-11-21T08:00:00Z", collected_at: "2026-11-21T09:00:00Z", price_eur: "1.00" };
const newerCategory = { ...newerOffer, retailer_code: "category", price_scope: "CATEGORY_LOWEST",
  observed_at: "2026-11-22T08:00:00Z", collected_at: "2026-11-22T09:00:00Z", price_eur: "2.00" };
assert.equal(indexIndicativePrices([olderExact, newerCategory], undefined, refreshTime).products.get("p1"), 2);
assert.equal(indexIndicativePrices([newerCategory, olderExact], undefined, refreshTime).products.get("p1"), 2);
const staleCheaper = { ...newerOffer, price_eur: "0.50", valid_until: "2026-11-22T00:00:00Z", is_stale: true };
const freshDearer = { ...newerOffer, price_eur: "2.00", is_stale: false };
assert.equal(indexIndicativePrices([staleCheaper, freshDearer], undefined, refreshTime).chains.get("local").get("p1").price_eur, "2.00");

assert.equal(moyatMagazinOffers([maximum], franchiseStores, Date.parse(onlineOffer.valid_until)).length, 0);
const archiveRow = { ...maximum, branch_id: "a-local-branch", source: "KZP_OPEN_ARCHIVE" };
const archiveStores = [{ id: archiveRow.branch_id, retailer_code: "local", address: "ул. Тест 2" }];
assert.deepEqual(groceryBranchOffers([archiveRow], archiveStores, [], refreshTime), [{
  product_id: "p1", retailer_code: "local", price_eur: "1.69",
  valid_until: onlineOffer.valid_until, price_scope: "BRANCH", branch_address: "ул. Тест 2",
}]);
assert.equal(groceryBranchOffers([archiveRow], archiveStores, [onlineOffer], refreshTime).length, 0);
assert.equal(groceryBranchOffers([archiveRow], archiveStores, [{ ...onlineOffer, collected_at: "2026-11-22T00:00:00Z", reference_date: "2026-11-22T00:00:00Z" }], refreshTime).length, 0);
assert.equal(groceryBranchOffers([archiveRow], archiveStores, [{
  ...onlineOffer, price_scope: "CATEGORY_LOWEST", collected_at: "2026-11-22T00:00:00Z",
  reference_date: "2026-11-22T00:00:00Z",
}], refreshTime).length, 1);
assert.equal(groceryBranchOffers([archiveRow], [], [], refreshTime).length, 0);
assert.equal(groceryBranchOffers([archiveRow], archiveStores, [], Date.parse(onlineOffer.valid_until)).length, 0);
assert.equal(groceryBranchOffers([{ ...archiveRow, source: "LOCAL" }], archiveStores, [], refreshTime).length, 0);
assert.deepEqual([...indexIndicativePrices([
  onlineOffer,
  { ...onlineOffer, retailer_code: "other-city", price_eur: "1.01" },
  { ...onlineOffer, valid_until: "2026-11-22T12:00:00Z", price_eur: "0.99" },
], [{ id: "a-local-branch", retailer_code: "local" }], refreshTime).products], [["p1", 2.99]]);
const fuelStores = [
  { id: "fallback", retailer_code: "local", retailer_name: "Local", address: "Fallback street" },
  { id: "same", retailer_code: "local", retailer_name: "Local", address: "Same street" },
  { id: "different", retailer_code: "local", retailer_name: "Local", address: "Different street" },
  { id: "second-chain", retailer_code: "second", retailer_name: "Second", address: "Second street" },
  { id: "unknown", retailer_code: "unknown", retailer_name: "Unknown", address: "Unknown street" },
];
const fuelOffers = indexIndicativePrices([
  onlineOffer, { ...onlineOffer, retailer_code: "second" },
], fuelStores, refreshTime);
const fuelStationPrices = indexLowestPrices([
  { branch_id: "same", product_id: "p1", price_eur: 2.9900 },
  { branch_id: "different", product_id: "p1", price_eur: 2.89, collected_at: "2026-11-23T09:10:00Z" },
  { branch_id: "fallback", product_id: "p1", price_eur: 2.50, expires_at: "2026-11-22T12:00:00Z" },
], fuelStores, refreshTime);
const fuelResults = groupFuelResults(fuelStores, "p1", fuelStationPrices.branches, fuelOffers.chains, fuelStationPrices.branchDates);
assert.deepEqual(fuelResults.map(row => [row.name, row.branchCount, row.stations.map(({store, price}) => [store.address, price])]), [
  ["Local", 2, [["Different street", 2.89]]],
  ["Second", 1, []],
  ["Unknown", 0, [["Unknown street", undefined]]],
]);
assert.equal(fuelResults[0].stations[0].collected_at, "2026-11-23T09:10:00Z");
assert.equal(groupFuelResults(fuelStores, "another-fuel", fuelStationPrices.branches, fuelOffers.chains).length, 5);
assert.equal(groupFuelResults([], "p1", fuelStationPrices.branches, fuelOffers.chains).length, 0);
const p = { id: "p1", name: "Мляко", category_code: "groceries" };
let basket = changeQuantity([], p, 1);
basket = changeQuantity(basket, p, 1);
assert.equal(basket[0].quantity, 2);
assert.equal(changeQuantity(basket, p, -2).length, 0);
assert.equal(
  changeQuantity([{ product: p, quantity: 99 }], p, 1)[0].quantity,
  99,
);
assert.deepEqual(
  restoreBasket([
    { product: p, quantity: 2 },
    { product: p, quantity: 3 },
    { product: p, quantity: -1 },
  ]),
  [{ product: p, quantity: 2 }],
);
const stores = [{ id: "s1" }];
const prices = [
  { product_id: "p1", branch_id: "s1", price_eur: 2, expires_at: "2099-01-01" },
  { product_id: "p1", branch_id: "other-city", price_eur: 1 },
  {
    product_id: "p1",
    branch_id: "s1",
    price_eur: 0.5,
    expires_at: "2020-01-01",
  },
];
assert.equal(lowestPrice(p, prices, stores), 2);
assert.equal(lowestPrice({ ...p, is_demo: true }, prices, stores), null);
assert.equal(lowestPrice(p, prices, []), null);
assert.equal(
  matchesProduct({ ...p, name: "Демо: прясно мляко" }, " МЛЯКО "),
  true,
);
const cities = [
  { name: "Sofia", name_bg: "София" },
  { name: "Varna", name_bg: "Варна" },
];
assert.equal(filterLocalities(cities, "100").length, 0);
assert.equal(filterLocalities(cities, "СОФ")[0].name_bg, "София");
assert.equal(filterLocalities(cities, "1000").length, 0);
console.log(
  "Model checks passed: basket restoration/quantity bounds, demo and locality price isolation, expiry, name-only search.",
);

assert.equal(
  filterLocalities(
    [
      {
        name: "Sofija",
        name_bg: "София",
        name_latin: "Sofija",
      },
    ],
    "Sofia",
  ).length,
  1,
);
const full = Array.from({ length: 100 }, (_, i) => ({
  product: { ...p, id: `p-${i}` },
  quantity: 1,
}));
assert.equal(changeQuantity(full, p, 1).length, 100);
assert.equal(changeQuantity(full, full[0].product, 1)[0].quantity, 2);

// Reproduce prototype poisoning through both merge arguments, including null-prototype targets.
const merge = require("deepmerge");
for (const [target, source] of [
  [JSON.parse('{"__proto__":{"polluted":true}}'), {}],
  [Object.create(null), JSON.parse('{"__proto__":{"polluted":true}}')],
  [{}, JSON.parse('{"constructor":{"prototype":{"polluted":true}}}')],
]) {
  const result = merge(target, source);
  assert.equal(Object.getPrototypeOf(result), Object.prototype);
  assert.equal(result.polluted, undefined);
  assert.equal(Object.prototype.polluted, undefined);
}
assert.deepEqual(
  merge({ nested: { a: 1 }, list: [1] }, { nested: { b: 2 }, list: [2] }),
  { nested: { a: 1, b: 2 }, list: [1, 2] },
);
console.log(
  "Dependency regression checks passed: safe deep merges and ordinary config merging.",
);

assert.deepEqual(
  restoreBasket([{ product: { ...p, category_code: "home" }, quantity: 1 }]),
  [],
);
const translations = { exports: loadTS("src/i18n.ts",
  (name) =>
    name === "./workflows/messages"
      ? loadTS("src/workflows/messages.ts")
      : name === "./experienceMessages" ? loadTS("src/experienceMessages.ts") : require(name),
) };
const keys = Object.keys(translations.exports.messages.bg).sort();
assert.equal(translations.exports.languages.length, 4);
for (const value of Object.values(translations.exports.messages))
  assert.deepEqual(Object.keys(value).sort(), keys);

const { validGTIN, scannedGTIN } = loadTS("src/workflows/barcode.ts");
for (const value of [
  "4006381333931",
  "96385074",
  "012345678905",
  "04006381333931",
])
  assert.equal(validGTIN(value), true, value);
for (const value of [
  "4006381333932",
  "12345",
  "1234567890",
  "https://example.com",
  "3800000000000",
])
  assert.equal(validGTIN(value), false, value);
assert.equal(scannedGTIN("4006381333931", "qr"), null);
assert.equal(scannedGTIN("4006381333931", "ean13"), "4006381333931");
console.log(
  "Barcode checks passed: GTIN lengths/check digits, leading zeroes and rejected QR/PLU.",
);
assert(matchesProduct({id:'yogurt',name:'КИСЕЛО КРАВЕ МЛЯКО 3,6% 400ГР',category_code:'groceries'},'кисело мляко 400 г'));
assert(matchesProduct({id:'milk',name:'Мляко',category_code:'groceries',package_quantity:'1.000',package_unit:'l'},'мляко 1л'));
assert(!matchesProduct({id:'milk',name:'Мляко 2% 1Л',category_code:'groceries'},'мляко 3.6%'));
console.log('Search checks passed: reordered words, Cyrillic/Latin units, separated quantities and decimal fat content.');

const fontModule = { exports: loadTS("src/font.ts") };
for (const scale of [0.9, 1, 1.15, 1.3]) {
  for (const base of [10, 13, 14, 16, 20, 28]) {
    assert.equal(fontModule.exports.appFontSize(base, scale, 11), Math.max(11, base * scale) + 1);
  }
}
console.log("Font settings: actual text +1pt at every saved scale; minimum readable size retained.");


// Published values are independent of location. A comparison uses the town
// only for eligibility, deduplicates chains and retains four decimal places.
const sourceOffer = (product_id, retailer_code, price_eur, valid_until = "2026-11-24T12:00:00Z") => ({
  product_id, retailer_code, price_eur, valid_until, price_scope: "NATIONAL_ONLINE",
});
const sold = [
  sourceOffer("first", "outside", "0.1000"),
  sourceOffer("first", "local", "1.3333"), sourceOffer("second", "local", "0.0100"),
  sourceOffer("first", "partial", "0.5000"),
  sourceOffer("second", "partial", "0.0001", "2026-11-22T00:00:00Z"),
];
const local = [
  { retailer_code: "local", retailer_name: "Local" },
  { retailer_code: "local", retailer_name: "Local" },
  { retailer_code: "partial", retailer_name: "Partial" },
];
const basketForComparison = [
  { product: bananas[0], quantity: 3 }, { product: bananas[1], quantity: 1 },
];
const compared = comparePublishedBasket(basketForComparison, sold, local, refreshTime);
assert.equal(indexIndicativePrices(sold, undefined, refreshTime).products.get("first"), 0.1);
assert.deepEqual(compared.quotes.map(q => q.retailer_code), ["local", "partial"]);
assert.equal(compared.cheapest.total_eur, "4.0099");
assert.equal(compared.quotes[0].items[0].subtotal_eur, "3.9999");
assert.equal(compared.quotes[1].total_eur, null);

// Change the branches and eligible chains while reusing the same published feed.
const anotherTown = comparePublishedBasket(basketForComparison, sold, [
  { retailer_code: "local", retailer_name: "Local", address: "Different branch" },
  { retailer_code: "outside", retailer_name: "Outside" },
], refreshTime);
assert.deepEqual(anotherTown.quotes.map(q => q.retailer_code), ["local", "outside"]);
assert.deepEqual(anotherTown.quotes[0], compared.quotes[0]);
assert.equal(anotherTown.quotes[1].items[0].unit_price_eur, "0.1000");

const choicesModule = { exports: loadTS("src/catalog/groceryChoices.ts") };
const { groupGroceryChoices, isGroceryChoice } = choicesModule.exports;
const grocery = (id, name, rest = {}) => ({ id, name, category_code: "groceries", ...rest });
const groceryRows = [
  grocery("plain", "Банани 1 кг", { group_code: "produce" }),
  grocery("organic", "Био банани 1000 г", { group_code: "produce" }),
  grocery("organic-copy", "БИО БАНАНИ 1000 г", { group_code: "produce" }),
  grocery("mini", "Малки банани 500 г", { group_code: "produce" }),
  grocery("wide", "Дребни банани 1 кг", { group_code: "produce" }),
  grocery("ecuador", "Банани Еквадор", { group_code: "produce" }),
  grocery("peru", "Банани Перу", { group_code: "produce" }),
  grocery("baby-food", "Каша с банани 190 г", { source_category: "Каша (млечна, плодова) от 190 гр. до 250 гр." }),
  grocery("m-20", "Яйца размер М 20 бр."),
  grocery("m-10", "Яйца размер M 10 бр."),
  grocery("l-20", "Яйца размер L 20 бр."),
  { id: "tech", name: "Product 500 г", category_code: "technology" },
];
const groceryOffers = [
  sourceOffer("plain", "a", "1.70"),
  sourceOffer("plain", "a", "1.60"),
  sourceOffer("organic", "a", "1.20"),
  sourceOffer("organic-copy", "b", "1.40"),
  sourceOffer("mini", "b", "0.70"),
  sourceOffer("wide", "a", "0.80"),
  sourceOffer("wide", "b", "0.75"),
  sourceOffer("wide", "c", "0.65"),
  sourceOffer("ecuador", "b", "0.71"),
  sourceOffer("peru", "b", "0.72"),
  sourceOffer("organic", "c", "0.55", "2026-11-22T00:00:00Z"),
];
const organized = groupGroceryChoices(groceryRows, groceryOffers);
const oneKilo = organized.products.find(p => p.name === "Банани" && p.package === "1 кг");
assert(isGroceryChoice(oneKilo));
assert.equal(organized.products.find(p => p.id === "wide"), undefined);
assert.equal(organized.products.find(p => p.id === "tech"), groceryRows.at(-1));
assert.equal(organized.products.find(p => p.id === "baby-food").name, "Каша с банани 190 г");
assert.equal(organized.products.filter(p => p.name === "Банани").length, 2);
assert(organized.products.some(p => p.name === "Яйца размер M" && p.package === "20 бр."));
assert(organized.products.some(p => p.name === "Яйца размер M" && p.package === "10 бр."));
assert(organized.products.some(p => p.name === "Яйца размер L" && p.package === "20 бр."));
assert(matchesProduct(oneKilo, "био банани"));
assert(matchesProduct(oneKilo, "банани еквадор"));
const genericQuote = comparePublishedBasket([{ product: oneKilo, quantity: 2 }], organized.offers, [
  { retailer_code: "a", retailer_name: "A" },
  { retailer_code: "b", retailer_name: "B" },
], refreshTime);
assert.deepEqual(genericQuote.quotes.map(quote => quote.total_eur), ["1.4200", "1.6000"]);
assert.equal(indexIndicativePrices(organized.offers, undefined, refreshTime).products.get(oneKilo.id), 0.65);
console.log("Grocery grouping checks passed: eligible variants, same package, egg size and lowest prices per chain.");

const { comparePublishedProducts } = loadTS("src/catalog/productComparison.ts", {
  "./groceryChoices": choicesModule.exports, "./model": moduleObject.exports,
});
const tomato = (id, name) => grocery(id, name, {
  group_code: "produce", source_category: "Домати, червени, насипни 1кг",
});
const products = [
  tomato("pink", "Розови домати 1 кг"),
  tomato("red", "Червени домати 1 кг"),
  tomato("cherry", "Чери домати 250 г"),
  grocery("can", "Домати в консерва 400 г", { source_category: "Консервирани домати, от 400 гр. до 800 гр." }),
  { id: "r1", name: "TP-Link WiFi рутер", category_code: "technology", source_category: "Мрежови адаптори" },
  { id: "r2", name: "ASUS router", category_code: "technology", source_category: "Мрежови адаптори" },
  { id: "a1", name: "USB адаптор", category_code: "technology", source_category: "Мрежови адаптори" },
];
const productQuotes = [
  sourceOffer("pink", "lidl", "2.50"), sourceOffer("red", "lidl", "1.60"),
  sourceOffer("cherry", "lidl", "0.70"), sourceOffer("pink", "local", "2.30"),
  sourceOffer("red", "absent", "0.01"), sourceOffer("can", "lidl", "0.99"),
  sourceOffer("r1", "local", "29.99"), sourceOffer("r2", "local", "28.50"),
  sourceOffer("a1", "local", "12.50"),
];
const savedTomato = { id: "pink", category_code: "groceries", name: "Розови домати" };
const byProduct = comparePublishedProducts([savedTomato, products[4]], products, productQuotes, [
  { retailer_code: "lidl", retailer_name: "Lidl" }, { retailer_code: "local", retailer_name: "Local" },
], refreshTime);
const [tomatoComparison, routerComparison] = byProduct.groups;
assert.equal(tomatoComparison.title, "Домати");
assert.equal(tomatoComparison.rows.filter(row => row.retailerCode === "lidl").length, 3);
assert.equal(tomatoComparison.rows.filter(row => row.lowest).length, 1);
assert.equal(tomatoComparison.rows[0].product.id, "red");
assert.deepEqual(tomatoComparison.rows.map(row => row.product.id), ["red", "pink", "pink", "cherry"]);
assert.equal(tomatoComparison.rows[3].unitPrice, 2.8);
assert.equal(routerComparison.title, "Рутери");
assert.deepEqual(routerComparison.rows.map(row => row.product.id), ["r2", "r1"]);
console.log("Product comparisons passed: three offers from one chain, lowest per kg, locality and router filtering.");

const { merchantInk } = loadTS("src/catalog/merchantColors.ts");
const { displayOnlinePrices, startupCatalogue } = loadTS("src/catalog/startupPrices.ts", {
  "./startupPrices.json": { default: require("../src/catalog/startupPrices.json") },
});
const staleRetailer = { ...newerOffer, valid_until: "2026-11-22T00:00:00Z" };
assert.equal(displayOnlinePrices([staleRetailer], [], refreshTime)[0].is_stale, true);
const tooOldRetailer = { ...newerOffer, observed_at: "2026-11-14T08:00:00Z",
  collected_at: "2026-11-14T09:00:00Z", valid_until: "2026-11-15T00:00:00Z" };
assert.equal(displayOnlinePrices([tooOldRetailer], [], refreshTime).length, 0);

function luminance(hex) {
  return [...hex.slice(1).matchAll(/../g)].reduce((sum, [channel], index) => {
    const value = parseInt(channel, 16) / 255;
    return sum + [0.2126, 0.7152, 0.0722][index] *
      (value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4);
  }, 0);
}
for (const line of fs.readFileSync("../data/retailer_source_registry.csv", "utf8").trim().split("\n").slice(1)) {
  const [code, , category] = line.split(",");
  if (category === "fuel") continue;
  assert((luminance("#ffffff") + 0.05) / (luminance(merchantInk(code, false)) + 0.05) >= 4.5, code);
  assert((luminance(merchantInk(code, true)) + 0.05) / (luminance("#161e1a") + 0.05) >= 4.5, code);
}
assert.equal(merchantInk("future-chain", false), merchantInk("FUTURE-CHAIN", false));
assert.notEqual(merchantInk("lidl", false), merchantInk("kaufland", false));
for (const category of ["groceries", "technology"]) {
  const bundled = startupCatalogue(category, false);
  assert(bundled.offers.length > 0);
  assert(bundled.offers.every(offer => bundled.products.some(product => product.id === offer.product_id)));
  const muchLater = Date.parse("2026-12-02T00:00:00Z");
  assert(displayOnlinePrices([], bundled.offers, muchLater).every(offer => !offer.reference_date || offer.reference_date === offer.collected_at));
  const first = bundled.offers[0];
  const current = { ...first, retailer_code: "__test_current_chain__", price_eur: "999", observed_at: undefined, reference_date: undefined, valid_until: "2027-01-02T00:00:00Z" };
  const display = displayOnlinePrices([current], bundled.offers, muchLater);
  const currentChain = indexIndicativePrices(display.filter(offer => offer.retailer_code === "__test_current_chain__"), undefined, muchLater);
  assert.equal(currentChain.products.get(first.product_id), 999);
  assert.equal(currentChain.referenceDates.has(first.product_id), false);
}
assert.equal(startupCatalogue("groceries", true).offers.length, 0);

{
  const tech = startupCatalogue("technology", false);
  const later = Date.parse("2026-12-02T00:00:00Z");
  const references = displayOnlinePrices([], tech.offers, later);
  assert(new Set(references.map(row => row.product_id)).size >= 942);
  const product = tech.products.find(p => p.id === references[0].product_id);
  const national = { ...references[0], price_eur: "42", observed_at: undefined, reference_date: undefined, valid_until: "2027-01-02T00:00:00Z" };
  const shown = displayOnlinePrices([national], tech.offers, later);
  const rows = comparePublishedProducts([product], [product], shown, [], later).groups[0].rows;
  assert(rows.some(row => row.online && row.price === 42 && !row.referenceDate));
  const offline = comparePublishedProducts([product], [product], references, [], later).groups[0].rows;
  assert(offline.some(row => row.online));
  assert(offline.every(row => !row.referenceDate)); // no collection timestamp: do not show source date as refreshed-on
  const branch = { ...national, price_scope: "BRANCH" };
  assert.equal(comparePublishedProducts([product], [product], [branch], [], later).groups[0].rows.length, 0);
}

{
  const partial = compared.quotes[1];
  assert.equal(partial.subtotal_eur, "1.5000");
  assert.deepEqual(partial.items.filter(i => i.subtotal_eur === null).map(i => i.product_id), ["second"]);
  assert.equal(comparePublishedBasket(basketForComparison, sold, local.slice(-1), refreshTime).cheapest, null);
  const tech = [{ product: { id: "router", category_code: "technology" }, quantity: 2 }];
  const current = sourceOffer("router", "jar_computers", "18.95");
  const cached = { ...sourceOffer("router", "techmart", "10", "2026-11-18T00:00:00Z"), collected_at: "2026-11-18T00:00:00Z", reference_date: "2026-11-18T00:00:00Z", is_stale: true };
  const branch = { ...sourceOffer("router", "outside", "1"), price_scope: "BRANCH" };
  const result = comparePublishedBasket(tech, [cached, current, branch], [], refreshTime);
  assert.equal(result.quotes.length, 2);
  assert.equal(result.cheapest.total_eur, "37.9000");
  assert.equal(result.cheapest.indicative, false);
  assert.equal(result.quotes[1].oldest_reference, "2026-11-18T00:00:00Z");
  assert.equal(result.quotes[1].indicative, true);
  assert.equal(comparePublishedBasket([{ ...tech[0], quantity: 3 }], [cached], [], refreshTime).cheapest.total_eur, "30.0000");
  assert(genericQuote.quotes.every(q => q.indicative));
  assert(comparePublishedBasket([{ product: { id: "p1" }, quantity: 2 }], maxima, franchiseStores, refreshTime).cheapest.indicative);
  console.log("Vendor totals passed: partial lines, changed quantity, online vendors, dated estimates and promotional caps.");
}

{
  const { miniBranches, missingMiniBranches } = loadTS("src/catalog/minimart.ts", {
    "../../assets/catalogue/minimart.json": { default: require("../assets/catalogue/minimart.json") },
  });
  assert.equal(miniBranches.length, 373);
  assert.equal(missingMiniBranches(miniBranches).length, 0);
  assert.equal(missingMiniBranches([], "unlinked").length, 0);
  assert.equal(missingMiniBranches([]).some(b => b.locality_name === "Костенец"), false);
}
