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
export function isPricedFuelChoice(value: string): value is Grade {
  return Object.prototype.hasOwnProperty.call(fuelIds, value);
}
export const cachedFuelAge = 7 * 24 * 60 * 60 * 1000;
export const fuelOfferKey = (row: OnlinePrice) => JSON.stringify([row.retailer_code, row.product_id]);

export function countryFuelReference(grade: Grade) {
  const price = (reference.country as Partial<Record<Grade, number>>)[grade];
  return price === undefined ? undefined : { price, date: reference.observed_at.slice(0, 10) };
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
    const previous = selected.get(key);
    const current = Date.parse(row.valid_until) > now;
    const previousCurrent = previous && Date.parse(previous.valid_until) > now;
    if (previousCurrent && !current) continue;
    if (!current && previous && Date.parse(previous.observed_at ?? previous.valid_until) >
        Date.parse(row.observed_at ?? row.valid_until)) continue;
    selected.set(key, row);
  }
  // Extend the display window only for marked last-known estimates. The
  // original validity and observation time stay intact in persistent storage.
  return Array.from(selected.values(), row => Date.parse(row.valid_until) > now ? row : {
    ...row, valid_until: "9999-12-31T00:00:00Z",
    reference_date: (row.observed_at ?? row.valid_until).slice(0, 10),
  });
}
