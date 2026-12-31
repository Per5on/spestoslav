import { missingMiniBranches } from "./minimart";
import { useEffect, useMemo, useRef, useState } from "react";
import { AppState } from "react-native";
import type { MessageKey } from "../i18n";
import type { Product, Store, Price, OnlinePrice, Retailer } from "./model";
import type { CategoryOfferRow } from "./categoryPrices";
import {
  categoryPricesResource, fuelChainsResource, loadAlternativeFuelStations, loadCatalogProducts, onlineResource, pricesResource, storesResource, warmOtherCatalogs, type AlternativeFuelStation, type Category,
} from "./catalogData";
import { publishedPriceWindow } from "./priceSchedule";
import { sampleProducts } from "./samples";
import { startupCatalogue } from "./startupPrices";
import { isExcludedFuelRetailerCode, isExcludedFuelStation } from "./fuelExclusions";

const noProducts: Product[] = [];
const noStores: Store[] = [];
const noPrices: Price[] = [];
const noOnline: OnlinePrice[] = [];
const noRetailers: Retailer[] = [];
const noCategoryRows: CategoryOfferRow[] = [];
const noAlternativeFuelStations: AlternativeFuelStation[] = [];
type Products = { rows: Product[]; cached: boolean };
type LocalData = {
  localityId: string; stores?: Store[]; prices?: Price[]; online?: OnlinePrice[]; categoryPrices?: CategoryOfferRow[];
  alternativeFuelStations?: AlternativeFuelStation[];
};

export function useCatalog(
  category: Category,
  localityId: string | undefined,
  demo: boolean,
  { active = true, includePrices = true }: { active?: boolean; includePrices?: boolean } = {},
) {
  const [revision, setRevision] = useState(0);
  const [resumeRevision, setResumeRevision] = useState(0);
  const [products, setProducts] = useState<Partial<Record<Category, Products>>>({});
  const [published, setPublished] = useState<Partial<Record<Category, OnlinePrice[]>>>({});
  const [onlineError, setOnlineError] = useState(false);
  const [locals, setLocals] = useState<Partial<Record<Category, LocalData>>>({});
  const [chains, setChains] = useState<Retailer[]>();
  const [finished, setFinished] = useState("");
  const [error, setError] = useState<MessageKey | "">("");
  const [storeError, setStoreError] = useState<MessageKey | "">("");
  const [alternativeFuelError, setAlternativeFuelError] = useState(false);
  const [chainError, setChainError] = useState(false);
  const manual = useRef<{ category: Category; localityId?: string; revision: number }>(null);
  const [refreshing, setRefreshing] = useState(false);
  const loadKey = `${category}:${localityId ?? ""}:${resumeRevision}:${revision}`;
  const loaded = finished === loadKey;
  const data = locals[category]?.localityId === localityId ? locals[category] : undefined;

  useEffect(() => {
    let previous = AppState.currentState;
    const subscription = AppState.addEventListener("change", state => {
      if (state === "active" && previous !== "active") setResumeRevision(value => value + 1);
      previous = state;
    });
    return () => subscription.remove();
  }, []);

  useEffect(() => {
    if (!active || !includePrices || category === "fuel") return;
    let priceWindow = publishedPriceWindow(Date.now());
    const timer = setInterval(() => {
      if (AppState.currentState !== "active") return;
      const next = publishedPriceWindow(Date.now());
      if (next === priceWindow) return;
      priceWindow = next;
      setResumeRevision(value => value + 1);
    }, 60000);
    return () => clearInterval(timer);
  }, [active, category, includePrices]);

  useEffect(() => {
    if (!active) {
      setRefreshing(false);
      return;
    }
    const controller = new AbortController();
    const { signal } = controller;
    const requested = manual.current;
    const force = requested !== null && requested.category === category &&
      requested.localityId === localityId && requested.revision === revision;
    if (requested && !force) manual.current = null;
    setRefreshing(force);
    setError("");
    setStoreError("");
    setAlternativeFuelError(false);
    setOnlineError(false);
    setChainError(false);

    const showProducts = (rows: Product[], cached: boolean) => {
      if (!signal.aborted) setProducts(previous =>
        previous[category]?.rows === rows && previous[category]?.cached === cached
          ? previous : { ...previous, [category]: { rows, cached } });
    };
    function show<K extends "stores" | "prices" | "online" | "categoryPrices" | "alternativeFuelStations">(field: K, rows: LocalData[K]) {
      if (!localityId || signal.aborted) return;
      let visibleRows: LocalData[K] = rows;
      if (category === "fuel" && field === "stores") {
        visibleRows = (rows as Store[]).filter(
          row => !isExcludedFuelRetailerCode(row.retailer_code),
        ) as LocalData[K];
      } else if (category === "fuel" && field === "online") {
        visibleRows = (rows as OnlinePrice[]).filter(
          row => !isExcludedFuelRetailerCode(row.retailer_code),
        ) as LocalData[K];
      } else if (field === "alternativeFuelStations") {
        visibleRows = (rows as AlternativeFuelStation[]).filter(
          row => !isExcludedFuelStation(row.operator_name, row.venue_name),
        ) as LocalData[K];
      }
      setLocals(previous => {
        const current = previous[category]?.localityId === localityId ? previous[category] : undefined;
        if (current?.[field] === visibleRows) return previous;
        return { ...previous, [category]: { ...current, localityId, [field]: visibleRows } };
      });
    }

    const showChains = (rows: Retailer[]) => {
      if (!signal.aborted) {
        setChains(rows.filter(row => !isExcludedFuelRetailerCode(row.code)));
      }
    };

    const productRead = category !== "fuel" || localityId
      ? loadCatalogProducts({ category, localityId }, signal, force, rows => showProducts(rows, true))
        .then(result => showProducts(result.products, result.cached))
        .catch(() => {
          if (!signal.aborted) setError("catalogError");
        })
      : Promise.resolve();

    const loadLocal = async (id: string) => {
      const scope = { category, localityId: id };
      const fuelPrices = includePrices && category === "fuel";
      const storesRead = storesResource.load(scope, signal, force, rows => show("stores", rows));
      const stationRead = category === "fuel"
        ? loadAlternativeFuelStations(id, signal)
            .then(rows => show("alternativeFuelStations", rows))
            .catch(() => { if (!signal.aborted) setAlternativeFuelError(true); })
        : Promise.resolve();
      const readPrices = () => pricesResource.load(scope, signal, force, rows => show("prices", rows))
        .then(rows => show("prices", rows));
      // Indicative category prices never block the screen or raise an error: cached rows stay shown.
      const categoryRead = category === "groceries" && includePrices
        ? categoryPricesResource.load(scope, signal, force, rows => show("categoryPrices", rows))
          .then(rows => show("categoryPrices", rows)).catch(() => undefined)
        : Promise.resolve();
      const [stores, prices, online] = await Promise.allSettled([
        storesRead.then(rows => show("stores", rows)),
        includePrices && category !== "technology" ? readPrices() : Promise.resolve(),
        fuelPrices ? onlineResource.load(scope, signal, force, rows => show("online", rows))
          .then(rows => show("online", rows)) : Promise.resolve(),
        stationRead,
      ]);
      await categoryRead;
      if (signal.aborted) return;
      if (stores.status === "rejected") setStoreError("storesError");
      else if (prices.status === "rejected" || online.status === "rejected") setStoreError("pricesError");
    };
    const localRead = localityId
      ? loadLocal(localityId)
      : category === "fuel"
        ? fuelChainsResource.load({ category, localityId: "" }, signal, force, showChains)
          .then(showChains).catch(() => {
            if (!signal.aborted) setChainError(true);
          })
        : Promise.resolve();

    const showPublished = (rows: OnlinePrice[]) => {
      const visibleRows = category === "fuel"
        ? rows.filter(row => !isExcludedFuelRetailerCode(row.retailer_code))
        : rows;
      if (!signal.aborted) setPublished(previous =>
        previous[category] === visibleRows
          ? previous : { ...previous, [category]: visibleRows });
    };

    const onlineRead = includePrices && (category !== "fuel" || !localityId)
      ? onlineResource.load({ category, localityId: "" }, signal, force, showPublished)
        .then(showPublished)
        .catch(() => { if (!signal.aborted) setOnlineError(true); })
      : Promise.resolve();

    void Promise.all([productRead, localRead, onlineRead]).then(() => {
      if (signal.aborted) return;
      if (manual.current === requested) manual.current = null;
      setFinished(loadKey);
      setRefreshing(false);
    });
    return () => controller.abort();
  }, [active, category, localityId, revision, loadKey, includePrices]);

  const warm = active && includePrices && loaded && !refreshing && !error && !storeError && !onlineError;
  useEffect(() => {
    if (!warm) return;
    const controller = new AbortController();
    // Let the selected tab render and settle before fetching other tabs.
    const timer = setTimeout(() => void warmOtherCatalogs(category, localityId, controller.signal), 700);
    return () => {
      clearTimeout(timer);
      controller.abort();
    };
  }, [warm, category, localityId]);

  const stores = useMemo(() => {
    const rows = data?.stores ?? noStores;
    return !demo && localityId && category === "groceries"
      ? [...rows, ...missingMiniBranches(rows, localityId)] : rows;
  }, [data?.stores, demo, localityId, category]);

  const real = products[category]?.rows.length ? products[category].rows :
    category === "fuel" ? noProducts : startupCatalogue(category, demo).products;
  const visibleProducts = useMemo(() => demo && category !== "fuel"
    ? [...sampleProducts.filter(row => row.category_code === category), ...real]
    : real, [demo, category, real]);
  return {
    cached: products[category]?.cached ?? real.length > 0,
    retailers: chains ?? noRetailers,
    chainLoading: !chains && !loaded,
    chainError,
    products: visibleProducts,
    loading: category !== "fuel" && !products[category] && visibleProducts.length === 0 && !loaded,
    error,
    stores,
    prices: data?.prices ?? noPrices,
    categoryPrices: data?.categoryPrices ?? noCategoryRows,
    online: (category === "fuel" && localityId ? data?.online : published[category]) ?? noOnline,
    alternativeFuelStations: data?.alternativeFuelStations ?? noAlternativeFuelStations,
    alternativeFuelError,
    onlineError,
    storeLoading: Boolean(localityId) && (category === "fuel" || !includePrices) && !loaded &&
      (!data?.stores || (category === "fuel" && includePrices && (!data.prices || !data.online)) ||
        (category === "fuel" && !products.fuel)),
    storeError,
    pricesLoading: includePrices && !loaded,
    fuelLoading: Boolean(localityId) && !loaded,
    revision,
    refreshing,
    refresh: () => {
      manual.current = { category, localityId, revision: revision + 1 };
      setRefreshing(true);
      setRevision(revision + 1);
    },
  };
}
