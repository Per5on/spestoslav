const excludedFuelBrands = new Set(["benita", "sng"]);

export function isExcludedFuelRetailerCode(code?: string | null): boolean {
  return typeof code === "string" && excludedFuelBrands.has(code.trim().toLowerCase());
}

export function isExcludedFuelStation(
  ...values: Array<string | null | undefined>
): boolean {
  return values.some(value =>
    typeof value === "string" &&
    value.toLowerCase().split(/[^a-z0-9]+/).some(token => excludedFuelBrands.has(token)),
  );
}
