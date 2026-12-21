import type { Category } from "./catalogData";
import type { OnlinePrice, Product } from "./model";
import snapshot from "./startupPrices.json";

const empty: { products: Product[]; offers: OnlinePrice[] } = { products: [], offers: [] };

export function startupCatalogue(category: Category, simulated: boolean) {
  return simulated || category === "fuel" ? empty : snapshot[category] as typeof empty;
}

export function displayOnlinePrices(rows: OnlinePrice[], bundled: OnlinePrice[], now = Date.now()) {
  const key = (row: OnlinePrice) => JSON.stringify([row.product_id, row.retailer_code]);
  const current = rows.filter(row => Date.parse(row.valid_until) > now);
  const currentKeys = new Set(current.map(key));
  const references = new Map<string, OnlinePrice>();
  for (const source of [bundled, rows]) {
    for (const row of source) {
      const id = key(row);
      if (currentKeys.has(id)) continue;
      const timestamp = row.observed_at ?? row.valid_until;
      const date = Date.parse(timestamp);
      if (!(date <= now)) continue;
      const previous = references.get(id);
      if (previous && Date.parse(previous.observed_at ?? previous.valid_until) > date) continue;
      const clean = { ...row };
      delete clean.reference_date;
      references.set(id, { ...clean, ...(row.collected_at ? { reference_date: row.collected_at } : {}) });
    }
  }
  return [...current, ...references.values()];
}
