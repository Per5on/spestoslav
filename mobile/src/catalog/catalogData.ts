import AsyncStorage from "@react-native-async-storage/async-storage";
import { api, API_BASE_URL, httpStatus } from "../api";
import { loadProducts } from "./cache";
import { publishedPriceWindow } from "./priceSchedule";
import { fuelOfferKey, fuelIds } from "./fuelReference";
import type { OnlinePrice, Price, Product, Retailer, Store } from "./model";
import { flattenCategoryPrices, type CategoryOfferRow, type CategoryPricesResponse } from "./categoryPrices";

export type AlternativeFuelStation = {
  id: string;
  station_type: "CNG" | "EV";
  operator_name?: string | null;
  venue_name?: string | null;
  location_description?: string | null;
  address?: string | null;
  power_kw?: number | null;
  connector_details: Array<Record<string, unknown>>;
  access_details?: string | null;
  source_url?: string | null;
  latitude?: number | null;
  longitude?: number | null;
  match_scope: "locality" | "settlement" | "municipality";
  matched_locality: string;
  municipality?: string | null;
};

const categories = ["groceries", "technology", "fuel"] as const;
export type Category = typeof categories[number];

const prefix = "spestovnik-local-catalog-v1:" + API_BASE_URL + ":";
const freshFor = 10 * 60 * 1000;
const day = 24 * 60 * 60 * 1000;
type Scope = { category: Category; localityId: string };
type Snapshot<T> = { localityId: string; savedAt: number; rows: T[]; checkedAt?: number };

async function allPages<T>(path: string, signal: AbortSignal, pageSize = 500): Promise<T[]> {
  const result: T[] = [];
  for (let offset = 0; offset < 10000; offset += pageSize) {
    const page = await api<T[]>(path + `&limit=${pageSize}&offset=${offset}`, { signal });
    result.push(...page);
    if (page.length < pageSize) return result;
  }
  throw new Error("Catalogue pagination capacity exceeded");
}

function catalogResource<T>(
  slot: string,
  fetchRows: (scope: Scope, signal: AbortSignal) => Promise<T[]>,
  prepare: (rows: T[], savedAt: number, now: number, scope: Scope) => T[] = rows => rows,
  maxAge = day,
  retainMissing?: (fresh: T[], previous: T[], scope: Scope) => T[],
  isCurrent = (_row: T, _now: number) => true,
) {
  const pending = new Map<string, Promise<T[]>>();
  const latest = new Map<string, Promise<T[]>>();
  let generation = 0;
  return {
    async clear() {
      generation += 1;
      latest.clear();
      await AsyncStorage.multiRemove(categories.map(category => prefix + slot + ":" + category));
    },
    async load(
      scope: Scope,
      signal: AbortSignal,
      force = false,
      onCached: (rows: T[]) => void = () => {},
    ): Promise<T[]> {
      const key = prefix + slot + ":" + scope.category;
      const scheduled = slot === "online" && scope.category !== "fuel";
      const startedIn = generation;
      let saved: Snapshot<T> | null = null;
      try {
        const raw = await AsyncStorage.getItem(key);
        if (raw) {
          const candidate: Snapshot<T> = JSON.parse(raw);
          const now = Date.now();
          if (candidate?.localityId === scope.localityId &&
              Number.isFinite(candidate.savedAt) && candidate.savedAt <= now &&
              now - candidate.savedAt < maxAge && Array.isArray(candidate.rows)) {
            const rows = prepare(candidate.rows, candidate.savedAt, now, scope);
            saved = { ...candidate, rows };
            if (rows.length !== candidate.rows.length) force = true;
            if (!signal.aborted && startedIn === generation) onCached(rows);
          }
        }
      } catch {
        // A storage error shouldn't prevent live catalogue loading.
      }
      if (signal.aborted || startedIn !== generation) throw new Error("Catalogue read cancelled");
      const now = Date.now();
      if (saved) {
        const checkedAt = saved.checkedAt ?? saved.savedAt;
        const reusable = !force && scheduled && saved.rows.some(row => isCurrent(row, now))
          ? publishedPriceWindow(checkedAt) === publishedPriceWindow(now)
          : !force && now - checkedAt < freshFor &&
            !(scheduled && saved.rows.some(row => isCurrent(row, checkedAt)));
        if (reusable) return saved.rows;
      }

      const requestKey = key + ":" + scope.localityId;
      let request = pending.get(requestKey);
      if (!request) {
        const previous = saved;
        // Share the read across screens and the Android job. Leaving a tab
        // stops delivery to that screen while the bounded read warms its cache.
        const controller = new AbortController();
        const timer = setTimeout(() => controller.abort(), 35000);
        const started = fetchRows(scope, controller.signal).then(async rows => {
          if (controller.signal.aborted) throw new Error("Catalogue refresh timed out");
          const savedAt = Date.now();
          const prepared = prepare(rows, savedAt, savedAt, scope);
          const snapshot: Snapshot<T> = { localityId: scope.localityId, savedAt, rows: prepared };
          if (previous && retainMissing) snapshot.rows = retainMissing(
            prepared, prepare(previous.rows, previous.savedAt, savedAt, scope), scope);
          if (scheduled && !prepared.length && previous?.rows.length) {
            // A publisher gap should not erase still-valid local prices.
            snapshot.savedAt = previous.savedAt;
            snapshot.rows = prepare(previous.rows, previous.savedAt, savedAt, scope);
            snapshot.checkedAt = savedAt;
          }
          const raw = JSON.stringify(snapshot);
          if (latest.get(key) === started) {
            // Leave room for Android's per-entry cursor limit.
            if (raw.length < 750000) await AsyncStorage.setItem(key, raw).catch(() => undefined);
          }
          return snapshot.rows;
        }).finally(() => {
          clearTimeout(timer);
          pending.delete(requestKey);
          if (latest.get(key) === started) latest.delete(key);
        });
        pending.set(requestKey, started);
        latest.set(key, started);
        request = started;
      }
      return scheduled || slot === "stores" || slot === "category" || (scope.category === "fuel" && retainMissing) ? request.catch(error => {
        const retained = saved && prepare(saved.rows, saved.savedAt, Date.now(), scope);
        if (retained?.length) return retained;
        throw error;
      }) : request;
    },
  };
}

function localPath(path: string, { category, localityId }: Scope) {
  const locality = localityId ? `locality_id=${encodeURIComponent(localityId)}&` : "";
  return `/api/v1/${path}?${locality}category_code=${category}`;
}

type FuelSnapshot = {
  schema_version: number;
  locality_id: string;
  products: Product[];
  stores: Store[];
  prices: Price[];
  online: OnlinePrice[];
};
const fuelRequests = new Map<string, Promise<FuelSnapshot | undefined>>();
let fuelSnapshotUnavailableUntil = 0;

async function fuelSnapshotField<K extends "products" | "stores" | "prices" | "online">(
  field: K, scope: Scope, signal: AbortSignal,
): Promise<FuelSnapshot[K] | undefined> {
  if (scope.category !== "fuel" || !scope.localityId || Date.now() < fuelSnapshotUnavailableUntil) return;
  const localityId = scope.localityId;
  let request = fuelRequests.get(localityId);
  if (!request) {
    // Each consumer has its own cache and cancellation. The shared HTTP request
    // is bounded by the API timeout even if all consumers leave the screen.
    request = api<FuelSnapshot>(`/api/v1/fuel-snapshot?locality_id=${encodeURIComponent(localityId)}`, {}, 5000)
      .then(result => {
        if (result?.schema_version !== 1 || result.locality_id !== localityId ||
            !Array.isArray(result.products) || !Array.isArray(result.stores) ||
            !Array.isArray(result.prices) || !Array.isArray(result.online)) return undefined;
        return result;
      })
      .catch(error => {
        if (httpStatus(error) === 404) fuelSnapshotUnavailableUntil = Date.now() + freshFor;
        return undefined; // Older hosts and failed snapshots retain the independent reads.
      })
      .finally(() => fuelRequests.delete(localityId));
    fuelRequests.set(localityId, request);
  }
  const result = await request;
  if (signal.aborted) throw new Error("Catalogue read cancelled");
  return result?.[field];
}

export function loadCatalogProducts(
  scope: { category: Category; localityId?: string }, signal: AbortSignal, force: boolean,
  onCached: (rows: Product[]) => void,
) {
  const localityId = scope.localityId;
  return loadProducts(signal, force, onCached, scope.category,
    scope.category === "fuel" && localityId
      ? requestSignal => fuelSnapshotField("products", { category: "fuel", localityId }, requestSignal)
      : undefined);
}

export const storesResource = catalogResource<Store>("stores",
  async (scope, signal) => await fuelSnapshotField("stores", scope, signal) ?? allPages(localPath("stores", scope), signal),
  (rows, _savedAt, _now, scope) => rows.flatMap(row => {
    if (typeof row?.id !== "string" || typeof row.retailer_name !== "string" ||
        typeof row.address !== "string") return [];
    const { id, retailer_name, retailer_code, branch_name, address } = row;
    const category_code = scope.category;
    return [{ id, retailer_name, retailer_code, category_code, branch_name, address }];
  }), 7 * day);

export const pricesResource = catalogResource<Price>("prices",
  async (scope, signal) => await fuelSnapshotField("prices", scope, signal) ?? allPages(localPath("prices/current", scope), signal),
  (rows, savedAt, now) => rows.flatMap(row => {
    if (typeof row?.product_id !== "string" || typeof row.branch_id !== "string" ||
        !Number.isFinite(Number(row.price_eur)) || Number(row.price_eur) <= 0) return [];
    const expiry = row.expires_at ?? new Date(savedAt + day).toISOString();
    if (!(Date.parse(expiry) > now)) return [];
    const { product_id, branch_id, price_eur, observed_at, collected_at, verified_at, source } = row;
    return [{ product_id, branch_id, price_eur,
      ...(observed_at ? { observed_at } : {}),
      ...(collected_at ? { collected_at } : {}),
      verified_at, expires_at: expiry, ...(source ? { source } : {}) }];
  }),
);

const NATIONAL_LAST_KNOWN_RETENTION_MS = 7 * day;
const FUEL_LAST_KNOWN_RETENTION_MS = 14 * day;
const FUEL_PRODUCT_IDS = new Set(Object.values(fuelIds));

export const onlineResource = catalogResource<OnlinePrice>("online",
  async (scope, signal) => await fuelSnapshotField("online", scope, signal) ?? allPages(localPath("national-offers", scope), signal, 100),
  (rows, _savedAt, now) => rows.flatMap(row => {
    if (row?.price_scope !== "NATIONAL_ONLINE" || typeof row.product_id !== "string" ||
        typeof row.retailer_code !== "string" || !Number.isFinite(Number(row.price_eur)) ||
        Number(row.price_eur) <= 0 ||
        !Number.isFinite(Date.parse(row.valid_until))) return [];
    const expiry = Date.parse(row.valid_until);
    const is_stale = expiry <= now;
    const retention = FUEL_PRODUCT_IDS.has(row.product_id) ? FUEL_LAST_KNOWN_RETENTION_MS : NATIONAL_LAST_KNOWN_RETENTION_MS;
    if (is_stale && now - expiry > retention) return [];
    const { product_id, retailer_code, price_eur, valid_until, source_reference, price_scope,
      observed_at, collected_at, verified_at } = row;
    return [{ product_id, retailer_code, price_eur, valid_until, price_scope,
      ...(source_reference ? { source_reference } : {}),
      ...(observed_at ? { observed_at } : {}),
      ...(collected_at ? { collected_at, reference_date: collected_at } : {}),
      ...(verified_at ? { verified_at } : {}),
      ...(is_stale ? { is_stale: true } : {}) }];
  }),
  Infinity,
  (fresh, previous) => {
    const latest = new Map<string, OnlinePrice>();
    for (const row of [...fresh, ...previous]) {
      const key = fuelOfferKey(row);
      const current = latest.get(key);
      if (!current || Date.parse(row.observed_at ?? row.collected_at ?? row.valid_until) >
          Date.parse(current.observed_at ?? current.collected_at ?? current.valid_until)) latest.set(key, row);
    }
    return [...latest.values()];
  },
  (row, now) => Date.parse(row.valid_until) > now,
);

// Lowest retailer prices per basket category (kolkostruva.bg). The last download is
// kept when a refresh fails, so the most recent prices are always shown.
export const categoryPricesResource = catalogResource<CategoryOfferRow>("category", async ({ localityId }, signal) => {
  if (!localityId) return [];
  return flattenCategoryPrices(await api<CategoryPricesResponse>(
    `/api/v1/category-prices?locality_id=${encodeURIComponent(localityId)}`, { signal }));
}, rows => rows.filter(row => Number(row?.price_eur) > 0 && Number.isFinite(Date.parse(row.observed_on))),
Infinity, (fresh, previous) => {
  const key = (row: CategoryOfferRow) => JSON.stringify([row.category_code, row.retailer_code]);
  const latest = new Map(previous.map(row => [key(row), row]));
  for (const row of fresh) {
    const saved = latest.get(key(row));
    if (!saved || saved.observed_on <= row.observed_on) latest.set(key(row), row);
  }
  return [...latest.values()];
});

export const fuelChainsResource = catalogResource<Retailer>("retailers", async ({ category }, signal) => {
  const result = await api<{ retailers: Retailer[] }>(`/api/v1/catalog?category_code=${category}`, { signal });
  return result.retailers;
}, rows => rows.filter(row => row?.category_code === "fuel" &&
  typeof row.code === "string" && typeof row.name === "string"), 7 * day);

export async function loadAlternativeFuelStations(
  localityId: string, signal: AbortSignal,
): Promise<AlternativeFuelStation[]> {
  return api<AlternativeFuelStation[]>(
    `/api/v1/alternative-fuel-stations?locality_id=${encodeURIComponent(localityId)}`,
    { signal },
  );
}

async function refreshCategory(
  category: Category, localityId: string | undefined, signal: AbortSignal, force: boolean,
) {
  const products = loadCatalogProducts({ category, localityId }, signal, force, () => {});
  const scope = { category, localityId: localityId ?? "" };
  const reads: Promise<unknown>[] = [products];
  if (category !== "fuel") {
    reads.push(onlineResource.load({ category, localityId: "" }, signal));
  } else if (!localityId) {
    reads.push(fuelChainsResource.load(scope, signal), onlineResource.load(scope, signal, force));
  }
  if (localityId) {
    reads.push(storesResource.load(scope, signal));
    if (category === "groceries") reads.push(categoryPricesResource.load(scope, signal, force));
    if (category === "fuel") {
      reads.push(pricesResource.load(scope, signal), onlineResource.load(scope, signal));
    }
  }
  const outcomes = await Promise.allSettled(reads);
  return !signal.aborted && outcomes.every(result => result.status === "fulfilled");
}

export async function syncCatalogs(localityId: string | undefined, signal: AbortSignal) {
  const outcomes = await Promise.all(categories.map(category => refreshCategory(category, localityId, signal, true)));
  return outcomes.every(Boolean);
}

export async function warmOtherCatalogs(category: Category, localityId: string | undefined, signal: AbortSignal) {
  for (const next of ["fuel", "groceries", "technology"] as const) {
    if (signal.aborted) return;
    if (next !== category && (next !== "fuel" || localityId)) await refreshCategory(next, localityId, signal, false);
  }
}

export async function clearLocalCatalogs() {
  await Promise.all([storesResource.clear(), pricesResource.clear(), onlineResource.clear(), categoryPricesResource.clear()]);
}
