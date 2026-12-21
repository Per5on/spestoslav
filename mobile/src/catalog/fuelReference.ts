import type { OnlinePrice } from "./model";
import reference from "./fuelReference.json";

export const fuelIds = {
  petrol: "c78f9be1-95b7-5b96-9cfc-821c7510b962",
  petrol98: "25298fba-db11-5f15-b832-3fa92f1c1fcf",
  diesel: "c91fa7ec-60d1-53b9-b8b3-8a9294f118f2",
  dieselPlus: "35be7f4a-f9a2-51fc-9fb0-f2d5c0da0307",
  lpg: "6e2ddbe5-e1ba-58de-9dec-3571bc66557a",
};
type Grade = keyof typeof fuelIds;
export const fuelOfferKey = (row: OnlinePrice) => JSON.stringify([row.retailer_code, row.product_id]);

const STALE_RETENTION_MS = 14 * 24 * 60 * 60 * 1000;

export function countryFuelReference(grade: Grade, now = Date.now()) {
  const price = (reference.country as Partial<Record<Grade, number>>)[grade];
  const observed = Date.parse(reference.observed_at);
  if (price === undefined || !Number.isFinite(observed) || now - observed > STALE_RETENTION_MS) return undefined;
  return { price, date: undefined as string | undefined, is_stale: true };
}

const bundled: OnlinePrice[] = Object.entries(reference.chains).flatMap(([retailer_code, prices]) =>
  Object.entries(prices).map(([grade, amount]) => ({
    retailer_code, product_id: fuelIds[grade as Grade], price_eur: String(amount),
    observed_at: reference.observed_at, valid_until: reference.observed_at,
    source_reference: reference.source, price_scope: "NATIONAL_ONLINE",
  })));

export function fuelDisplayOffers(rows: OnlinePrice[], now = Date.now()) {
  const selected = new Map<string, OnlinePrice>();
  for (const row of [...bundled, ...rows]) {
    const key = fuelOfferKey(row);
    const expiry = Date.parse(row.valid_until);
    const current = Number.isFinite(expiry) && expiry > now;
    const freshnessValue = row.observed_at ?? row.collected_at;
    const freshness = freshnessValue ? Date.parse(freshnessValue) : NaN;
    if (!current && (!Number.isFinite(expiry) || now - expiry > STALE_RETENTION_MS ||
        !Number.isFinite(freshness) || freshness > now)) continue;
    const previous = selected.get(key);
    const previousExpiry = previous ? Date.parse(previous.valid_until) : NaN;
    const previousCurrent = Number.isFinite(previousExpiry) && previousExpiry > now;
    if (previousCurrent && !current) continue;
    if (!current && previous) {
      const previousFreshnessValue = previous.observed_at ?? previous.collected_at;
      const previousFreshness = previousFreshnessValue ? Date.parse(previousFreshnessValue) : NaN;
      if (previousFreshness > freshness) continue;
    }
    selected.set(key, row);
  }
  return Array.from(selected.values(), row => {
    const current = Date.parse(row.valid_until) > now;
    if (current) return row;
    const clean = { ...row, is_stale: true };
    delete clean.reference_date;
    return { ...clean, ...(row.collected_at ? { reference_date: row.collected_at } : {}) };
  });
}
