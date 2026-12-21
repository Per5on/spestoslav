import type { Category } from "./catalogData";
import type { OnlinePrice, Product } from "./model";
import snapshot from "./startupPrices.json";

const empty: { products: Product[]; offers: OnlinePrice[] } = { products: [], offers: [] };

export function startupCatalogue(category: Category, simulated: boolean) {
  return simulated || category === "fuel" ? empty : snapshot[category] as typeof empty;
}

const STALE_RETENTION_MS = 7 * 24 * 60 * 60 * 1000;

export function displayOnlinePrices(rows: OnlinePrice[], bundled: OnlinePrice[], now = Date.now()) {
  const key = (row: OnlinePrice) => JSON.stringify([row.product_id, row.retailer_code]);
  const current = rows.filter(row => Date.parse(row.valid_until) > now);
  const currentKeys = new Set(current.map(key));
  const references = new Map<string, OnlinePrice>();
  for (const source of [bundled, rows]) {
    for (const row of source) {
      const id = key(row);
      if (currentKeys.has(id)) continue;
      const expiry = Date.parse(row.valid_until);
      const freshnessValue = row.observed_at ?? row.collected_at;
      const freshness = freshnessValue ? Date.parse(freshnessValue) : NaN;
      if (!Number.isFinite(expiry)) continue;
      const previous = references.get(id);
      if (previous && Date.parse(previous.valid_until) > now && expiry <= now) continue;
      if (expiry > now) {
        const clean = { ...row, is_stale: false };
        delete clean.reference_date;
        references.set(id, { ...clean, ...(row.collected_at ? { reference_date: row.collected_at } : {}) });
        continue;
      }
      if (now - expiry > STALE_RETENTION_MS || !Number.isFinite(freshness) || freshness > now) continue;
      const previousFreshnessValue = previous?.observed_at ?? previous?.collected_at;
      const previousFreshness = previousFreshnessValue ? Date.parse(previousFreshnessValue) : NaN;
      if (previous && previousFreshness > freshness) continue;
      const clean = { ...row, is_stale: true };
      delete clean.reference_date;
      references.set(id, { ...clean, ...(row.collected_at ? { reference_date: row.collected_at } : {}) });
    }
  }
  return [...current, ...references.values()];
}
