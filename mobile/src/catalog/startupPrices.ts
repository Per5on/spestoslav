import type { Category } from "./catalogData";
import type { OnlinePrice, Product } from "./model";
import snapshot from "./startupPrices.json";

export const referenceAge = 7 * 24 * 60 * 60 * 1000;
const empty: { products: Product[]; offers: OnlinePrice[] } = { products: [], offers: [] };

export function startupCatalogue(category: Category, simulated: boolean) {
  return simulated || category === "fuel" ? empty : snapshot[category] as typeof empty;
}

export function displayOnlinePrices(rows: OnlinePrice[], bundled: OnlinePrice[], now = Date.now()) {
  const key = (row: OnlinePrice) => JSON.stringify([row.product_id, row.retailer_code]);
  const current = rows.filter(row => Date.parse(row.valid_until) > now);
  const currentKeys = new Set(current.map(key));
  const references = new Map<string, OnlinePrice>();
  for (const [source, oldest] of [[bundled, -Infinity], [rows, now - referenceAge]] as const) {
    for (const row of source) {
      const id = key(row);
      if (currentKeys.has(id)) continue;
      const timestamp = row.observed_at ?? row.valid_until;
      const date = Date.parse(timestamp);
      if (!(oldest <= date && date <= now)) continue;
      const previous = references.get(id);
      if (previous && Date.parse(previous.observed_at ?? previous.valid_until) > date) continue;
      references.set(id, { ...row, reference_date: timestamp.slice(0, 10) });
    }
  }
  return [...current, ...references.values()];
}
