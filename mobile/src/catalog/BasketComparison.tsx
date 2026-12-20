import { useState } from "react";
import { Image, View } from "react-native";
import { Button } from "../Action";
import { Text, useUI } from "../ui";
import type { ProductComparison } from "./productComparison";
import { productName } from "./model";
import { merchantInk } from "./merchantColors";
import { formatDate } from "../date";

const pageSize = 15;
const retailerDomains: Record<string, string> = {
  lidl: "lidl.bg", kaufland: "kaufland.bg", billa: "billa.bg", cba: "cba.bg",
  fantastico: "fantastico.bg", metro: "metro.bg", t_market: "tmarket.bg",
  promarket: "promarket.bg", moyat_magazin: "moyatmagazin.bg", burlex: "burlex.com",
  klasiko: "klasiko.bg", hit_max: "hitmax.bg", abc_market: "abc-market.bg",
  mini_mart: "minimart.bg", bulmag: "bulmag.org", techmart: "techmart.bg",
  ardes: "ardes.bg", technopolis: "technopolis.bg", technomarket: "technomarket.bg",
  zora: "zora.bg", jar_computers: "jarcomputers.com", plasico: "plasico.bg",
  plesio: "plesio.bg", vali: "vali.bg",
};
type Row = ProductComparison["groups"][number]["rows"][number];

function OfferRow({ row, prices, units }: {
  row: Row;
  prices: Intl.NumberFormat;
  units: { kg: string; litre: string; item: string };
}) {
  const { t, styles: s, color, dark } = useUI();
  const [open, setOpen] = useState(false);
  const [logoFailed, setLogoFailed] = useState(false);
  // One product needs no fold: the category label already names it.
  const variants = row.variants && row.variants.length > 1 ? row.variants : undefined;
  return (
    <View testID="product-offer" style={[s.panel, row.lowest && { borderColor: color("#267133") }]}>
      <View style={{ flexDirection: "row", alignItems: "center", gap: 10 }}>
        <View style={{ width: 48, height: 48, alignItems: "center", justifyContent: "center" }}>
          {retailerDomains[row.retailerCode] && !logoFailed ? (
            <Image
              source={{ uri: `https://www.google.com/s2/favicons?domain=${retailerDomains[row.retailerCode]}&sz=128` }}
              style={{ width: 40, height: 40 }}
              resizeMode="contain"
              accessibilityLabel={`${row.retailerName} logo`}
              onError={() => setLogoFailed(true)}
            />
          ) : (
            <Text style={{ color: merchantInk(row.retailerCode, dark), fontWeight: "800", fontSize: 13 }}>
              {row.retailerName.slice(0, 3).toLocaleUpperCase()}
            </Text>
          )}
        </View>
        <View style={{ flex: 1, gap: 5 }}>
          <View style={s.headingRow}>
            <View style={{ flex: 1, gap: 3 }}>
              <Text style={s.productName}>{row.categoryLabel ?? row.product.name}</Text>
              <Text style={s.meta}>
                <Text testID="comparison-merchant" style={{
                  fontSize: 13, fontWeight: "600", color: merchantInk(row.retailerCode, dark),
                }}>{row.retailerName}</Text>
                {row.online ? " · Online" : ""}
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
        </View>
      </View>
      {row.promotionalMaximum && <Text style={s.meta}>{t("promotionalMaximum")}</Text>}
      {row.branchAddress && <Text testID="comparison-branch-address" style={s.meta}>{row.branchAddress}</Text>}
      {!!row.referenceDate && <Text style={s.meta}>{t("fuelReference")} · {formatDate(row.referenceDate)}</Text>}
      {variants && (
        <Button
          label={`${open ? t("hideVariants") : t("showVariants")} (${variants.length})`}
          onPress={() => setOpen(value => !value)}
        />
      )}
      {variants && open && variants.map(variant => (
        <Text key={variant.id} testID="category-variant" style={s.meta}>
          {productName(variant)}{variant.package ? ` · ${variant.package}` : ""}
        </Text>
      ))}
    </View>
  );
}

function ProductOffers({ group, prices }: {
  group: ProductComparison["groups"][number];
  prices: Intl.NumberFormat;
}) {
  const { t, styles: s } = useUI();
  const [limit, setLimit] = useState(pageSize);
  const units = { kg: t("compareKg"), litre: t("compareLitre"), item: t("compareItem") };
  return (
    <View testID="product-offers" style={{ gap: 6 }}>
      <Text accessibilityRole="header" style={s.heading}>{group.title}</Text>
      {!group.rows.length && <Text style={s.meta}>{t("missingPrices")}</Text>}
      {group.rows.slice(0, limit).map(row => (
        <OfferRow key={row.retailerCode + ":" + (row.categoryLabel ?? row.product.id)} row={row}
          prices={prices} units={units} />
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
