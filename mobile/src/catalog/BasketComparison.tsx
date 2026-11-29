import { useState } from "react";
import { View } from "react-native";
import { Button } from "../Action";
import { Text, useUI } from "../ui";
import type { ProductComparison } from "./productComparison";
import { merchantInk } from "./merchantColors";

const pageSize = 15;

function ProductOffers({ group, prices }: {
  group: ProductComparison["groups"][number];
  prices: Intl.NumberFormat;
}) {
  const { t, styles: s, color, dark } = useUI();
  const [limit, setLimit] = useState(pageSize);
  const units = { kg: t("compareKg"), litre: t("compareLitre"), item: t("compareItem") };
  return (
    <View testID="product-offers" style={{ gap: 6 }}>
      <Text accessibilityRole="header" style={s.heading}>{group.title}</Text>
      {!group.rows.length && <Text style={s.meta}>{t("missingPrices")}</Text>}
      {group.rows.slice(0, limit).map(row => (
        <View key={row.retailerCode + ":" + row.product.id} testID="product-offer"
          style={[s.panel, row.lowest && { borderColor: color("#267133") }]}>
          <View style={s.headingRow}>
            <View style={{ flex: 1, gap: 3 }}>
              <Text style={s.productName}>{row.product.name}</Text>
              <Text style={s.meta}>
                <Text testID="comparison-merchant" style={{
                  fontSize: 13, fontWeight: "600", color: merchantInk(row.retailerCode, dark),
                }}>{row.retailerName}</Text>
                {row.packageLabel ? ` · ${row.packageLabel}` : ""}
              </Text>
            </View>
            <Text style={s.price}>{prices.format(row.price)}</Text>
          </View>
          <View style={s.headingRow}>
            {row.packageLabel && row.basis !== "package" && (
              <Text style={s.meta}>{prices.format(row.unitPrice)}/{units[row.basis]}</Text>
            )}
            {row.lowest && <Text style={s.badge}>{t("lowestComparableOffer")}</Text>}
          </View>
          {row.promotionalMaximum && <Text style={s.meta}>{t("promotionalMaximum")}</Text>}
          {row.branchAddress && <Text testID="comparison-branch-address" style={s.meta}>{row.branchAddress}</Text>}
          {!!row.referenceDate && <Text style={s.meta}>{t("fuelReference")} · {row.referenceDate}</Text>}
        </View>
      ))}
      {limit < group.rows.length && (
        <Button label={t("moreProductOffers")} onPress={() => setLimit(value => value + pageSize)} />
      )}
    </View>
  );
}

export function BasketComparison({ comparison }: { comparison: ProductComparison }) {
  const { t, language, styles: s } = useUI();
  const prices = new Intl.NumberFormat(language, {
    style: "currency", currency: "EUR", minimumFractionDigits: 2, maximumFractionDigits: 4,
  });
  const time = new Intl.DateTimeFormat(language, { dateStyle: "short", timeStyle: "short" });
  return (
    <View testID="basket-comparison" style={{ gap: 12 }}>
      <Text accessibilityRole="header" style={s.heading}>{t("comparisonByProduct")}</Text>
      <Text style={s.meta}>{t("quoteTime")} {time.format(new Date(comparison.quoted_at))}</Text>
      {comparison.groups.map(group => <ProductOffers key={group.key} group={group} prices={prices} />)}
      <Text style={s.meta}>{t("indicativePrices")}</Text>
    </View>
  );
}
