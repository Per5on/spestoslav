import directory from "../../assets/catalogue/minimart.json";
import type { Store } from "./model";

export const miniBranches = directory.branches;

// The original Sofia directory has nine rows without chain store numbers.
// Prefer its addresses for these entries, including the two disputed suffixes.
const existing = new Map([
  ["1001", /вешин.*\b41\b/i], ["1002", /цар борис.*\b7\b/i],
  ["1004", /вишнева.*\b12\b/i], ["1006", /вакарелски.*\b11\b/i],
  ["1008", /дондуков.*\b53\b/i], ["1010", /витоша.*\b99\b/i],
  ["1011", /патриарх евтимий.*\b61\b/i], ["1015", /раковски.*\b68\b/i],
  ["1017", /алабин.*\b1\b/i],
]);

export function missingMiniBranches(stores: (Omit<Store, "branch_name"> & { branch_name?: string | null; locality_id?: string | null })[], localityId?: string) {
  const known = stores.filter(s => s.retailer_code === "mini_mart" || /^mini mart$/i.test(s.retailer_name));
  return miniBranches.filter(b => {
    if (localityId && b.locality_id !== localityId) return false;
    const pattern = existing.get(b.id.split(":")[1]);
    return !known.some(s => s.id === b.id || (s.locality_id === b.locality_id && s.address === b.address) ||
      (s.branch_name === b.branch_name && b.branch_name.startsWith("№ ")) || pattern?.test(s.address));
  });
}
