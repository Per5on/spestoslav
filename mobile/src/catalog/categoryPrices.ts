import type { ComparableOffer, Product } from "./model";

export type CategoryOfferRow = {
  category_code: number;
  label: string;
  retailer_code: string;
  price_eur: string;
  promo_price_eur: string | null;
  item_count: number;
  observed_on: string;
  collected_at?: string | null;
};
export type CategoryPricesResponse = {
  categories?: {
    category_code: number;
    label: string;
    offers?: Omit<CategoryOfferRow, "category_code" | "label">[];
  }[];
};

export function flattenCategoryPrices(body: CategoryPricesResponse): CategoryOfferRow[] {
  return (body?.categories ?? []).flatMap(category => (category.offers ?? []).map(offer => ({
    ...offer, category_code: category.category_code, label: category.label,
  })));
}

// The indicative price is the lower of the shelf and the promotional price. The original text is kept so
// published decimals are never altered.
function indicativePrice(row: CategoryOfferRow) {
  const shelf = Number(row.price_eur);
  if (!Number.isFinite(shelf) || shelf <= 0 || !/^\d{4}-\d{2}-\d{2}$/.test(row.observed_on)) return;
  const promo = row.promo_price_eur === null ? NaN : Number(row.promo_price_eur);
  return promo > 0 && promo < shelf ? row.promo_price_eur! : row.price_eur;
}

// Older catalogue snapshots escaped percentage signs twice. Keep the published label for display.
const categoryKey = (label: string) => label.trim().replace(/%%/g, "%");

// One reference offer per retailer for every grocery product in the category. The source date is kept for
// ranking; the visible refresh date comes from collected_at. Snapshots become stale after seven days and are dropped after 30.
const CATEGORY_CURRENT_MS = 7 * 24 * 60 * 60 * 1000;
const CATEGORY_RETENTION_MS = 30 * 24 * 60 * 60 * 1000;

export function categoryOffers(rows: CategoryOfferRow[], products: Product[], now = Date.now()): ComparableOffer[] {
  const byLabel = new Map<string, { row: CategoryOfferRow; price: string; sourceDate: number; age: number }[]>();
  for (const row of rows) {
    const price = indicativePrice(row);
    const sourceDate = Date.parse(row.observed_on + "T00:00:00Z");
    const age = now - sourceDate;
    if (price === undefined || !Number.isFinite(sourceDate) || age < -24 * 60 * 60 * 1000 ||
        age > CATEGORY_RETENTION_MS || typeof row.label !== "string" || typeof row.retailer_code !== "string") continue;
    const label = categoryKey(row.label);
    byLabel.set(label, [...(byLabel.get(label) ?? []), { row, price, sourceDate, age }]);
  }
  return products.flatMap(product => {
    if (product.category_code !== "groceries" || product.is_demo || !product.source_category) return [];
    return (byLabel.get(categoryKey(product.source_category)) ?? []).map(({ row, price, sourceDate, age }): ComparableOffer => ({
      product_id: product.id,
      retailer_code: row.retailer_code,
      price_eur: price,
      valid_until: new Date(sourceDate + CATEGORY_CURRENT_MS).toISOString(),
      price_scope: "CATEGORY_LOWEST",
      observed_at: row.observed_on,
      is_stale: age > CATEGORY_CURRENT_MS,
      ...(row.collected_at ? { collected_at: row.collected_at, reference_date: row.collected_at } : {}),
      category_label: row.label.trim(),
    }));
  });
}
