import { comparableGroceryMeasure, groceryFamilyLabel } from "./groceryChoices";
import { indexIndicativePrices, searchText, type ComparableOffer, type Product, type Store } from "./model";

type Basis = "kg" | "litre" | "item" | "package";
type ComparisonRow = {
  product: Product;
  online?: boolean;
  retailerCode: string;
  retailerName: string;
  price: number;
  unitPrice: number;
  basis: Basis;
  packageLabel?: string;
  promotionalMaximum: boolean;
  referenceDate?: string;
  isStale: boolean;
  branchAddress?: string;
  // Category rows are one row per chain and basket category, not one per product variant.
  categoryLabel?: string;
  variants?: Product[];
  lowest: boolean;
};
type ProductGroup = { key: string; title: string; rows: ComparisonRow[] };
export type ProductComparison = { groups: ProductGroup[]; quoted_at: string };

export function comparisonFamily(product: Product) {
  const label = product.category_code === "groceries" ? groceryFamilyLabel(product) :
    /(?<!\p{L})(рутер|рутери|routers?)(?!\p{L})/iu.test(product.name) ? "Рутери" :
      product.source_category?.trim();
  return {
    key: label ? JSON.stringify([product.category_code, searchText(label)]) : product.id,
    title: label || product.name,
  };
}

function unitPrice(product: Product, price: number): Pick<ComparisonRow, "basis" | "unitPrice" | "packageLabel"> {
  if (product.category_code !== "groceries") return { basis: "item", unitPrice: price };
  const measure = comparableGroceryMeasure(product);
  if (!measure) return { basis: "package", unitPrice: price, packageLabel: product.package };
  const [quantity, unit] = measure;
  const packageLabel = quantity + " " + unit;
  switch (unit) {
    case "кг": return { basis: "kg", unitPrice: price / quantity, packageLabel };
    case "г": return { basis: "kg", unitPrice: (price * 1000) / quantity, packageLabel };
    case "л": return { basis: "litre", unitPrice: price / quantity, packageLabel };
    case "мл": return { basis: "litre", unitPrice: (price * 1000) / quantity, packageLabel };
    default: return { basis: "item", unitPrice: price / quantity, packageLabel };
  }
}

export function comparePublishedProducts(
  selected: Product[], catalogue: Product[], offers: ComparableOffer[], stores: Store[], now = Date.now(),
): ProductComparison {
  const groups = new Map<string, ProductGroup>();
  const catalogueById = new Map(catalogue.map(product => [product.id, product]));
  for (const saved of selected) {
    const product = catalogueById.get(saved.id) ?? saved;
    const { key, title } = comparisonFamily(product);
    if (!groups.has(key)) groups.set(key, { key, title, rows: [] });
  }
  const matching = new Map<string, { product: Product; group: ProductGroup }>();
  for (const product of [...selected, ...catalogue]) {
    if (product.is_demo) continue;
    const group = groups.get(comparisonFamily(product).key);
    if (group) matching.set(product.id, { product, group });
  }
  const names = new Map(stores.map(store => [store.retailer_code, store.retailer_name]));
  // Physical branches are local. National technology quotes do not imply local stock.
  const eligible = offers.filter(offer => names.has(offer.retailer_code) ||
    (offer.price_scope === "NATIONAL_ONLINE" && matching.get(offer.product_id)?.product.category_code === "technology"));
  const { chains } = indexIndicativePrices(eligible, undefined, now);
  const categoryRows = new Map<string, ComparisonRow>();
  for (const [retailerCode, retailerOffers] of chains) {
    for (const offer of retailerOffers.values()) {
      const match = matching.get(offer.product_id);
      if (!match) continue;
      const { product, group } = match;
      const price = Number(offer.price_eur);
      if (offer.price_scope === "CATEGORY_LOWEST") {
        // A category price is the lowest in a whole category, so it is shown once per chain with no unit price.
        const key = JSON.stringify([group.key, retailerCode, offer.category_label]);
        let row = categoryRows.get(key);
        if (!row) {
          row = {
            product, retailerCode, retailerName: names.get(retailerCode) ?? retailerCode.replace(/_/g, " ").toUpperCase(), price,
            basis: "package", unitPrice: price, promotionalMaximum: false, lowest: false,
            referenceDate: offer.reference_date, isStale: Boolean(offer.is_stale), categoryLabel: offer.category_label, variants: [],
          };
          categoryRows.set(key, row);
          group.rows.push(row);
        }
        row.variants!.push(product);
        continue;
      }
      group.rows.push({
        product, retailerCode, retailerName: names.get(retailerCode) ?? retailerCode.replace(/_/g, " ").toUpperCase(), price,
        online: product.category_code === "technology" && offer.price_scope === "NATIONAL_ONLINE",
        ...unitPrice(product, price), lowest: false,
        referenceDate: offer.reference_date,
        isStale: Boolean(offer.is_stale),
        branchAddress: offer.branch_address,
        promotionalMaximum: offer.price_scope === "PROMOTIONAL_MAXIMUM",
      });
    }
  }
  for (const row of categoryRows.values()) row.variants!.sort((a, b) => a.name.localeCompare(b.name));
  for (const group of groups.values()) {
    const lowest = new Map<string, number>();
    const comparableKey = (row: ComparisonRow) => row.basis === "package" ? row.product.id : row.basis;
    for (const row of group.rows) {
      if (row.isStale || row.categoryLabel || row.promotionalMaximum) continue;
      const key = comparableKey(row);
      lowest.set(key, Math.min(lowest.get(key) ?? Infinity, row.unitPrice));
    }
    for (const row of group.rows) {
      row.lowest = !row.isStale && !row.categoryLabel && !row.promotionalMaximum &&
        Math.abs(row.unitPrice - (lowest.get(comparableKey(row)) ?? Infinity)) < 1e-8;
    }
    group.rows.sort((a, b) => Number(a.isStale) - Number(b.isStale) ||
      Number(b.lowest) - Number(a.lowest) ||
      a.basis.localeCompare(b.basis) || a.unitPrice - b.unitPrice || a.product.name.localeCompare(b.product.name));
  }
  return { groups: [...groups.values()], quoted_at: new Date(now).toISOString() };
}
