const assert = require("node:assert/strict");
const loadTS = require("./load-typescript.cjs");
const { filterReceiptsByCategory } = loadTS("src/workflows/receiptCategories.ts");
const rows = [
  { id: "food", category_code: "groceries" },
  { id: "fuel", category_code: "fuel" },
  { id: "tech", category_code: "technology" },
  { id: "unknown", category_code: null },
  { id: "legacy", category_code: "home" },
];
assert.deepEqual(filterReceiptsByCategory(rows, "all"), rows);
assert.deepEqual(filterReceiptsByCategory(rows, "groceries").map(x => x.id), ["food"]);
assert.deepEqual(filterReceiptsByCategory(rows, "fuel").map(x => x.id), ["fuel"]);
assert.deepEqual(filterReceiptsByCategory(rows, "technology").map(x => x.id), ["tech"]);
assert.deepEqual(filterReceiptsByCategory(rows, "unclassified").map(x => x.id), ["unknown", "legacy"]);
console.log("Receipt category checks passed: inferred grocery, fuel, technology and unclassified filters.");
