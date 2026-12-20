export type ReceiptCategoryFilter = "all" | "groceries" | "fuel" | "technology" | "unclassified";
export type CategorizedReceipt = { category_code: string | null };

export function filterReceiptsByCategory<T extends CategorizedReceipt>(
  receipts: T[],
  filter: ReceiptCategoryFilter,
): T[] {
  if (filter === "all") return receipts;
  if (filter === "unclassified") return receipts.filter(receipt => !["groceries", "fuel", "technology"].includes(receipt.category_code ?? ""));
  return receipts.filter(receipt => receipt.category_code === filter);
}
