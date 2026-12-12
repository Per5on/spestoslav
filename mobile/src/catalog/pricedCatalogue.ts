import { SIMULATION_MODE } from "../api";
import { groceryBranchOffers } from "./model";
import { groupGroceryChoices } from "./groceryChoices";
import { categoryOffers } from "./categoryPrices";
import { displayOnlinePrices, startupCatalogue } from "./startupPrices";
import type { useCatalog } from "./useCatalog";

export function pricedCatalogue(category: "groceries" | "technology", catalog: ReturnType<typeof useCatalog>) {
  const online = displayOnlinePrices(catalog.online, startupCatalogue(category, SIMULATION_MODE).offers);
  if (category !== "groceries") return { products: catalog.products, offers: online };
  return groupGroceryChoices(catalog.products, [
    ...online, ...groceryBranchOffers(catalog.prices, catalog.stores, online),
    ...categoryOffers(catalog.categoryPrices, catalog.products),
  ]);
}
