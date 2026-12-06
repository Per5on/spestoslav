import type { ComparableOffer, Product } from "./model";

const prefix = "grocery-choice:";
export const isGroceryChoice = (product: Product) => product.id.startsWith(prefix);

const units: Record<string, string> = {
  кг: "кг", kg: "кг", гр: "г", г: "г", g: "г", мл: "мл", ml: "мл",
  л: "л", l: "л", бр: "бр.", pcs: "бр.", unit: "бр.", units: "бр.",
};

export function groceryMeasure(product: Product) {
  // A multipack total does not make it equivalent to a single package.
  if (/\d\s*[xх×]\s*\d/iu.test(product.name)) return;
  const quantity = Number(product.package_quantity);
  const unit = units[(product.package_unit ?? "").toLowerCase().replace(/\.$/, "")];
  if (quantity > 0 && Number.isFinite(quantity) && unit) return [quantity, unit] as const;

  for (const text of [product.package, product.name, product.source_category]) {
    if (!text) continue;
    const amounts = Array.from(text.toLowerCase().matchAll(
      /(\d+(?:[.,]\d+)?)\s*(кг|kg|гр|г|g|мл|ml|л|l|бр|pcs)(?![а-яa-z])/gu,
    ));
    if (amounts.length > 1) return;
    if (amounts.length === 1) {
      const [, amount, foundUnit] = amounts[0];
      return [Number(amount.replace(",", ".")), units[foundUnit]] as const;
    }
  }
  if (product.group_code === "produce" && !product.package && !product.package_quantity &&
      /(?<!\p{L})(?:кг|kg)(?!\p{L})/iu.test(product.name)) return [1, "кг"] as const;
}

export function groceryFamilyLabel(product: Product) {
  const source = product.source_category?.trim() ?? "";
  const name = product.name.normalize("NFKC").trim();
  const bananas = /^банани(?:\s|$)/iu.test(source) ||
    (product.group_code === "produce" &&
      /^(?:(?:био|малки|мини|дребни|органични)\s+)*банани(?=$|[^\p{L}])/iu.test(name));
  if (bananas) return "Банани";
  if (/^яйца(?:\s|$)/iu.test(name)) {
    const size = /(?:^|\s)(?:размер\s+)?(xl|l|m|м|s|с)(?=\s|$)/iu.exec(name)?.[1]?.toUpperCase();
    if (size) return "Яйца размер " + ({ М: "M", С: "S" }[size] ?? size);
  }
  if (!source) return;
  const label = source.split(/\s+(?:от\s+(?=\d)|за\s+(?=\d)|\d+[.,]?\d*\s*(?:кг|гр|г|мл|л)(?![а-я]))/u)[0]
    .replace(/[,\s]+$/u, "");
  return product.group_code === "produce" ? label.split(",")[0].trim() : label;
}

export function comparableGroceryMeasure(product: Product) {
  return groceryMeasure(product) ??
    (groceryFamilyLabel(product) === "Банани" && !/\d/u.test(product.name) &&
      !product.package && !product.package_quantity ? [1, "кг"] as const : undefined);
}

function family(product: Product) {
  const amount = comparableGroceryMeasure(product);
  let label = groceryFamilyLabel(product);
  if (!amount || !label || /^(?:Каша|Колбаси|Риба|Чай|Адаптирани млека|Минерална вода|Спагети)/iu.test(label)) return;
  if (/^яйца(?:\s|$)/iu.test(label) && amount[1] !== "бр.") return;
  const strength = product.name.match(/\d+(?:[.,]\d+)?\s*%/u)?.[0];
  if (strength) label += " " + strength.replace(/\s+/g, "").replace(",", ".");
  const [quantity, unit] = amount;
  const canonicalAmount = unit === "кг" || unit === "л" ? quantity * 1000 : quantity;
  const canonicalUnit = unit === "кг" ? "г" : unit === "л" ? "мл" : unit;
  return {
    key: JSON.stringify([label, product.group_code, canonicalAmount, canonicalUnit]),
    label,
    package: `${quantity} ${unit}`,
  };
}

export function groupGroceryChoices(products: Product[], offers: ComparableOffer[]) {
  const definitions = new Map(products.flatMap(product => {
    if (product.category_code !== "groceries" || product.is_demo) return [];
    const match = family(product);
    if (!match) return [];
    return [[product.id, match] as const];
  }));

  const choices = new Map<string, Product>();
  const aliases = new Map<string, string>();
  const visible = products.flatMap(product => {
    const match = definitions.get(product.id);
    if (!match) return [product];
    const id = prefix + match.key;
    aliases.set(product.id, id);
    const existing = choices.get(id);
    if (existing) {
      existing.groceryAliases?.push(product.name, product.source_product_code ?? "");
      return [];
    }
    const choice: Product = {
      ...product, id, name: match.label, package: match.package,
      barcode: undefined, identityQualifier: undefined, groceryAliases: [product.name, product.source_product_code ?? ""],
    };
    choices.set(id, choice);
    return [choice];
  });

  const groupedOffers = offers.flatMap(offer => {
    const id = aliases.get(offer.product_id);
    return id ? [{ ...offer, product_id: id }] : [];
  });
  return { products: visible, offers: [...offers, ...groupedOffers] };
}
