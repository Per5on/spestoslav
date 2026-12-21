export type Retailer = { code: string; name: string; category_code: string; website_url?: string | null };
export type Product = {
  id: string;
  name: string;
  category_code: string;
  brand?: string | null;
  barcode?: string | null;
  identityQualifier?: string;
  image_url?: string | null;
  package?: string;
  package_quantity?: string | number | null;
  package_unit?: string | null;
  is_demo?: boolean;
  fuel_type?: string | null;
  group_code?: string | null;
  source_url?: string | null;
  source_product_code?: string | null;
  source_category?: string | null;
  groceryAliases?: string[];
};
export const MAX_BASKET_ITEMS = 100;
export type BasketItem = { product: Product; quantity: number };
export type Store = {
  id: string;
  retailer_name: string;
  retailer_code?: string;
  category_code?: string;
  branch_name?: string;
  address: string;
};
export type Price = {
  product_id: string;
  branch_id: string;
  price_eur: number;
  observed_at?: string | null;
  collected_at?: string | null;
  verified_at: string;
  valid_until?: string | null;
  expires_at?: string | null;
  source?: string;
};
export type OnlinePrice = {
  product_id: string;
  retailer_code: string;
  price_eur: string;
  valid_until: string;
  source_reference?: string;
  price_scope: "NATIONAL_ONLINE";
  observed_at?: string | null;
  collected_at?: string | null;
  verified_at?: string;
  reference_date?: string;
  is_stale?: boolean;
};
export type ComparableOffer = Omit<OnlinePrice, "price_scope"> & {
  price_scope: "NATIONAL_ONLINE" | "BRANCH" | "PROMOTIONAL_MAXIMUM" | "CATEGORY_LOWEST";
  branch_address?: string;
  category_label?: string;
  is_stale?: boolean;
};

export function moyatMagazinOffers(rows: Price[], stores: Store[], now = Date.now()): ComparableOffer[] {
  const franchise = new Set(stores.filter(store => store.retailer_code === "moyat_magazin").map(store => store.id));
  return rows.flatMap(row => {
    if (!franchise.has(row.branch_id) || !(Date.parse(row.verified_at) <= now) ||
        !Number.isFinite(row.price_eur) || row.price_eur <= 0) return [];
    const maximum = row.source === "RETAILER_PROMO_MAXIMUM";
    if (maximum && !row.expires_at) return [];
    const expiry = row.expires_at ?? "9999-12-31T00:00:00Z";
    if (!(Date.parse(expiry) > now)) return [];
    return [{ product_id: row.product_id, retailer_code: "moyat_magazin", price_eur: String(row.price_eur),
      valid_until: expiry, price_scope: maximum ? "PROMOTIONAL_MAXIMUM" : "BRANCH",
      ...(row.observed_at ? { observed_at: row.observed_at } : {}),
      ...(row.collected_at ? { collected_at: row.collected_at, reference_date: row.collected_at } : {}) }];
  });
}

export function groceryBranchOffers(rows: Price[], stores: Store[], online: ComparableOffer[], now = Date.now()): ComparableOffer[] {
  const branches = new Map(stores.map(store => [store.id, store]));
  const currentOnline = new Set(online.filter(row => row.price_scope === "NATIONAL_ONLINE" &&
    !row.is_stale && Date.parse(row.valid_until) > now)
    .map(row => JSON.stringify([row.retailer_code, row.product_id])));
  const local = rows.flatMap((row): ComparableOffer[] => {
    if (row.source !== "KZP_OPEN_ARCHIVE" || !row.expires_at ||
        !(Date.parse(row.verified_at) <= now && Date.parse(row.expires_at) > now) ||
        !Number.isFinite(row.price_eur) || row.price_eur <= 0) return [];
    const branch = branches.get(row.branch_id);
    if (!branch?.retailer_code || branch.retailer_code === "moyat_magazin" ||
        currentOnline.has(JSON.stringify([branch.retailer_code, row.product_id]))) return [];
    return [{ product_id: row.product_id, retailer_code: branch.retailer_code, price_eur: String(row.price_eur),
      valid_until: row.expires_at, price_scope: "BRANCH", branch_address: branch.address,
      ...(row.observed_at ? { observed_at: row.observed_at } : {}),
      ...(row.collected_at ? { collected_at: row.collected_at, reference_date: row.collected_at } : {}) }];
  });
  return [...moyatMagazinOffers(rows, stores, now), ...local];
}

function offerFreshness(row: ComparableOffer): number {
  const value = row.observed_at ?? row.collected_at ?? row.reference_date;
  const parsed = value ? Date.parse(value) : NaN;
  return Number.isFinite(parsed) ? parsed : Number.NEGATIVE_INFINITY;
}

function offerSourceRank(row: ComparableOffer): number {
  if (row.price_scope === "CATEGORY_LOWEST") return 1;
  if (row.price_scope === "PROMOTIONAL_MAXIMUM") return 2;
  return 3;
}

function preferWithinRetailer(candidate: ComparableOffer, previous: ComparableOffer): boolean {
  if (Boolean(candidate.is_stale) !== Boolean(previous.is_stale)) return !candidate.is_stale;
  const candidateFreshness = offerFreshness(candidate);
  const previousFreshness = offerFreshness(previous);
  if (candidateFreshness !== previousFreshness) return candidateFreshness > previousFreshness;
  const candidateRank = offerSourceRank(candidate);
  const previousRank = offerSourceRank(previous);
  if (candidateRank !== previousRank) return candidateRank > previousRank;
  const candidateMaximum = candidate.price_scope === "PROMOTIONAL_MAXIMUM";
  const previousMaximum = previous.price_scope === "PROMOTIONAL_MAXIMUM";
  if (candidateMaximum !== previousMaximum) return !candidateMaximum;
  return Number(candidate.price_eur) < Number(previous.price_eur);
}

function preferProductPrice(candidate: ComparableOffer, previous: ComparableOffer): boolean {
  if (Boolean(candidate.is_stale) !== Boolean(previous.is_stale)) return !candidate.is_stale;
  const candidateFreshness = offerFreshness(candidate);
  const previousFreshness = offerFreshness(previous);
  if (candidateFreshness !== previousFreshness) return candidateFreshness > previousFreshness;
  const candidateRank = offerSourceRank(candidate);
  const previousRank = offerSourceRank(previous);
  if (candidateRank !== previousRank) return candidateRank > previousRank;
  return Number(candidate.price_eur) < Number(previous.price_eur);
}

export function indexIndicativePrices(offers: ComparableOffer[], stores?: Store[], now = Date.now()) {
  const retailers = stores && new Set(stores.map(store => store.retailer_code));
  const products = new Map<string, number>();
  const chains = new Map<string, Map<string, ComparableOffer>>();
  for (const row of offers) {
    const price = Number(row.price_eur);
    const expiry = Date.parse(row.valid_until);
    const expired = expiry <= now;
    if ((retailers && !retailers.has(row.retailer_code)) ||
        !Number.isFinite(price) || price <= 0 || !Number.isFinite(expiry) || (expired && !row.is_stale)) continue;
    const chain = chains.get(row.retailer_code) ?? new Map<string, ComparableOffer>();
    const previous = chain.get(row.product_id);
    if (!previous || preferWithinRetailer(row, previous)) chain.set(row.product_id, row);
    chains.set(row.retailer_code, chain);
  }
  const promotionalMaxima = new Set<string>();
  const referenceDates = new Map<string, string>();
  const stalePrices = new Set<string>();
  const selectedProducts = new Map<string, ComparableOffer>();
  chains.forEach(chain => chain.forEach((row, id) => {
    const previous = selectedProducts.get(id);
    if (previous && !preferProductPrice(row, previous)) return;
    selectedProducts.set(id, row);
    products.set(id, Number(row.price_eur));
    const displayDate = row.collected_at ?? row.reference_date;
    if (displayDate) referenceDates.set(id, displayDate);
    else referenceDates.delete(id);
    if (row.price_scope === "PROMOTIONAL_MAXIMUM") promotionalMaxima.add(id);
    else promotionalMaxima.delete(id);
    if (row.is_stale) stalePrices.add(id);
    else stalePrices.delete(id);
  }));
  return { products, chains, promotionalMaxima, referenceDates, stalePrices };
}

type OnlineQuoteItem = {
  product_id: string;
  quantity: number;
  unit_price_eur: string | null;
  subtotal_eur: string | null;
  promotional_maximum?: boolean;
};
type OnlineQuote = {
  retailer_code: string;
  retailer_name: string;
  complete: boolean;
  total_eur: string | null;
  subtotal_eur: string;
  indicative: boolean;
  oldest_reference?: string;
  items: OnlineQuoteItem[];
};
export type Comparison = { quotes: OnlineQuote[]; cheapest: OnlineQuote | null; quoted_at: string };

export function comparePublishedBasket(basket: BasketItem[], offers: ComparableOffer[], localStores: Store[], now = Date.now()): Comparison {
  const technology = basket.length > 0 && basket.every(item => item.product.category_code === "technology");
  const { chains } = technology
    ? indexIndicativePrices(offers.filter(row => row.price_scope === "NATIONAL_ONLINE"), undefined, now)
    : indexIndicativePrices(offers, localStores, now);
  const names = new Map(localStores.map(store => [store.retailer_code, store.retailer_name]));
  // National offers have at most four decimal places. Multiply in integer
  // units so each line and basket total preserve the published amount.
  const scale = BigInt(10000);
  const toEUR = (amount: bigint) => `${amount / scale}.${String(amount % scale).padStart(4, "0")}`;
  const candidates = Array.from(chains, ([retailer_code, retailerOffers]) => {
    let total = BigInt(0);
    let complete = true;
    let priced = false;
    let indicative = false;
    let oldest_reference: string | undefined;
    const addresses = new Set<string>();
    const items = basket.map(({ product, quantity }) => {
      const offer = retailerOffers.get(product.id);
      const match = offer && /^(\d{1,8})(?:\.(\d{1,4}))?$/.exec(offer.price_eur);
      if (!match) {
        complete = false;
        return { product_id: product.id, quantity, unit_price_eur: null, subtotal_eur: null };
      }
      priced = true;
      const offerIndicative = Boolean(offer.is_stale) || offer.price_scope === "CATEGORY_LOWEST" ||
        offer.price_scope === "PROMOTIONAL_MAXIMUM" || product.id.startsWith("grocery-choice:");
      if (offerIndicative) indicative = true;
      if (offer.branch_address) addresses.add(offer.branch_address);
      if (offerIndicative && offer.reference_date && (!oldest_reference || offer.reference_date < oldest_reference)) {
        oldest_reference = offer.reference_date;
      }
      const amount = BigInt(match[1]) * scale + BigInt((match[2] ?? "").padEnd(4, "0"));
      const subtotal = amount * BigInt(quantity);
      total += subtotal;
      return {
        product_id: product.id, quantity, unit_price_eur: toEUR(amount),
        subtotal_eur: toEUR(subtotal),
        ...(offer.price_scope === "PROMOTIONAL_MAXIMUM" ? { promotional_maximum: true } : {}),
      };
    });
    const quote: OnlineQuote = {
      retailer_code, retailer_name: names.get(retailer_code) ?? retailer_code.replace(/_/g, " ").toUpperCase(), complete,
      subtotal_eur: toEUR(total), indicative: indicative || addresses.size > 1, oldest_reference,
      total_eur: complete ? toEUR(total) : null, items,
    };
    return { total, quote, priced };
  });
  const quotes = candidates.filter(row => row.priced).sort((a, b) => {
    if (a.quote.complete !== b.quote.complete) return a.quote.complete ? -1 : 1;
    if (a.quote.indicative !== b.quote.indicative) return a.quote.indicative ? 1 : -1;
    if (a.quote.complete && a.total !== b.total) return a.total < b.total ? -1 : 1;
    return a.quote.retailer_code.localeCompare(b.quote.retailer_code);
  }).map(row => row.quote);
  return { quotes, cheapest: quotes[0]?.complete ? quotes[0] : null, quoted_at: new Date(now).toISOString() };
}

export function groupFuelResults(
  stores: Store[],
  productId: string | undefined,
  branchPrices: ReadonlyMap<string, ReadonlyMap<string, number>>,
  chainPrices: ReadonlyMap<string, ReadonlyMap<string, ComparableOffer>>,
  branchDates: ReadonlyMap<string, ReadonlyMap<string, string>> = new Map(),
) {
  type FuelResult = {
    key: string;
    name: string;
    estimate?: ComparableOffer;
    branchCount: number;
    stations: { store: Store; price: number | undefined; collected_at?: string }[];
  };
  const results = new Map<string, FuelResult>();
  for (const store of stores) {
    const price = productId ? branchPrices.get(store.id)?.get(productId) : undefined;
    const estimate = productId && store.retailer_code
      ? chainPrices.get(store.retailer_code)?.get(productId)
      : undefined;
    const key = estimate ? `chain:${estimate.retailer_code}` : `station:${store.id}`;
    const result = results.get(key) ?? {
      key, name: store.retailer_name, estimate, branchCount: 0, stations: [],
    };
    if (estimate && (price === undefined || price.toFixed(2) === Number(estimate.price_eur).toFixed(2))) {
      result.branchCount += 1;
    } else {
      result.stations.push({ store, price, collected_at: productId ? branchDates.get(store.id)?.get(productId) : undefined });
    }
    results.set(key, result);
  }
  return Array.from(results.values());
}

export function changeQuantity(
  items: BasketItem[],
  product: Product,
  delta: number,
): BasketItem[] {
  const existing = items.find((i) => i.product.id === product.id);
  if (!existing && items.length >= MAX_BASKET_ITEMS) return items;
  const quantity = Math.max(0, Math.min(99, (existing?.quantity ?? 0) + delta));
  return existing
    ? items.flatMap((i) =>
        i.product.id !== product.id
          ? [i]
          : quantity
            ? [{ ...i, quantity }]
            : [],
      )
    : quantity
      ? [...items, { product, quantity }]
      : items;
}
export function restoreBasket(value: unknown): BasketItem[] {
  if (!Array.isArray(value)) return [];
  const seen = new Set<string>();
  return value
    .filter((i): i is BasketItem => {
      if (
        !i ||
        typeof i.product?.id !== "string" ||
        typeof i.product?.name !== "string" ||
        i.product.category_code === "home" ||
        !Number.isInteger(i.quantity) ||
        i.quantity < 1 ||
        i.quantity > 99 ||
        seen.has(i.product.id)
      )
        return false;
      seen.add(i.product.id);
      return true;
    })
    .slice(0, MAX_BASKET_ITEMS);
}
// Never treat demo fixtures or prices for another locality as purchasable offers.
export function lowestPrice(
  product: Product,
  prices: Price[],
  stores: Store[],
  now = Date.now(),
): number | null {
  if (product.is_demo) return null;
  return indexLowestPrices(prices, stores, now).products.get(product.id) ?? null;
}

export function indexLowestPrices(prices: Price[], stores: Store[], now = Date.now()) {
  const ids = new Set(stores.map(store => store.id));
  const products = new Map<string, number>();
  const branches = new Map<string, Map<string, number>>();
  const branchDates = new Map<string, Map<string, string>>();
  for (const row of prices) {
    const price = Number(row.price_eur);
    if (!ids.has(row.branch_id) || !Number.isFinite(price) || price <= 0 ||
        (row.expires_at && !(Date.parse(row.expires_at) > now))) continue;
    products.set(row.product_id, Math.min(price, products.get(row.product_id) ?? Infinity));
    const branch = branches.get(row.branch_id) ?? new Map<string, number>();
    branch.set(row.product_id, Math.min(price, branch.get(row.product_id) ?? Infinity));
    branches.set(row.branch_id, branch);
    if (row.collected_at) {
      const dates = branchDates.get(row.branch_id) ?? new Map<string, string>();
      const previous = dates.get(row.product_id);
      if (!previous || Date.parse(row.collected_at) > Date.parse(previous))
        dates.set(row.product_id, row.collected_at);
      branchDates.set(row.branch_id, dates);
    }
  }
  return { products, branches, branchDates };
}

export function prioritizePricedProducts(
  products: Product[],
  published: ReadonlyMap<string, number>,
) {
  if (!published.size) return products;
  const priced: Product[] = [];
  const remaining: Product[] = [];
  for (const product of products) {
    const available = !product.is_demo && published.has(product.id);
    (available ? priced : remaining).push(product);
  }
  return [...priced, ...remaining];
}

export function productName(p: Product) {
  return p.name.replace(/^Демо:\s*/i, "");
}
export function duplicateProductQualifiers(products: Product[]) {
  const groups = new Map<string, Map<string, Product>>();
  for (const product of products) {
    const key = `${product.category_code}:${productName(product).normalize("NFKC").trim().replace(/\s+/g, " ").toLowerCase()}`;
    const group = groups.get(key) ?? new Map<string, Product>();
    group.set(product.id, product);
    groups.set(key, group);
  }
  const qualifiers = new Map<string, string>();
  for (const group of Array.from(groups.values())) {
    if (group.size < 2) continue;
    const rows = Array.from(group.values());
    const details = rows.map(product => [
      product.brand,
      product.package || [product.package_quantity, product.package_unit].filter(Boolean).join(" "),
    ].filter(Boolean).join(" · "));
    const barcodes = rows.map(product => product.barcode);
    const codes = rows.map(product => product.source_product_code);
    rows.forEach((product, index) => {
      const detail = details[index];
      const barcode = barcodes[index];
      const code = codes[index];
      const qualifier = detail && details.indexOf(detail) === details.lastIndexOf(detail)
        ? detail
        : barcode && barcodes.indexOf(barcode) === barcodes.lastIndexOf(barcode)
          ? barcode
          : code && codes.indexOf(code) === codes.lastIndexOf(code)
            ? code
            : product.id;
      qualifiers.set(product.id, qualifier);
    });
  }
  return qualifiers;
}

const units: Record<string, string> = {
  "кг": "kg", "гр": "g", "г": "g", "мл": "ml", "л": "l", kg: "kg", g: "g", ml: "ml", l: "l",
};

export function searchText(value: string) {
  return value.normalize("NFKC").toLocaleLowerCase("bg").replace(/,/g,".").replace(/[–—-]/g," ").replace(/(\d)\s*(кг|гр|мл|г|л|kg|ml|g|l)(?=\s|$|[.,;%()])/g,(_,number:string,unit:string)=>number+units[unit]).replace(/\s+/g," ").trim();
}
export function productSearchText(p: Product, name = productName(p)) {
  return searchText([
    name, ...(p.groceryAliases ?? []), p.package, p.package_quantity == null ? "" : Number(p.package_quantity), p.package_unit,
  ].filter(Boolean).join(" "));
}

export function matchesSearchText(text: string, tokens: string[]) {
  return tokens.every(token => text.includes(token));
}

export function matchesProduct(p: Product, query: string, name = productName(p)) {
  return matchesSearchText(productSearchText(p, name), searchText(query).split(" "));
}
export function filterLocalities<
  T extends {
    name: string;
    name_bg?: string | null;
    name_latin?: string | null;
  },
>(rows: T[], query: string): T[] {
  const normalize = (name: string) =>
    name.trim().toLocaleLowerCase("bg").replace(/ia/g, "ija");
  const q = normalize(query);
  return rows.filter((l) =>
    [l.name, l.name_bg, l.name_latin].some(
      (n) => n && normalize(n).includes(q),
    ),
  );
}
