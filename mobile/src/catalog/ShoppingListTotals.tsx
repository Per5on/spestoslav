import { useState } from "react";
import { View } from "react-native";
import { Button } from "../Action";
import { SIMULATION_MODE } from "../api";
import { Text, useUI } from "../ui";
import { merchantInk } from "./merchantColors";
import { comparePublishedBasket, type BasketItem, type Product } from "./model";
import { pricedCatalogue } from "./pricedCatalogue";
import { useCatalog } from "./useCatalog";

type Props = {
  basket: BasketItem[];
  localityId?: string;
  radiusKm?: 5 | 10;
  displayName: (product: Product) => string;
};

function VendorTotals({
  category, basket, localityId, radiusKm, displayName,
}: Props & { category: "groceries" | "technology" }) {
  const { t, styles: s, dark, language } = useUI();
  const catalog = useCatalog(category, localityId, SIMULATION_MODE, {}, radiusKm);
  const { offers } = pricedCatalogue(category, catalog);
  const { quotes, cheapest } = comparePublishedBasket(basket, offers, catalog.stores);
  const eur = new Intl.NumberFormat(language, { style: "currency", currency: "EUR", maximumFractionDigits: 4 });
  const pending = catalog.loading || catalog.pricesLoading || catalog.refreshing;
  const failed = catalog.error || catalog.onlineError || (category === "groceries" && catalog.storeError);
  return <View style={{ gap: 8 }}>
    <Text accessibilityRole="header" style={s.heading}>
      {category === "groceries" ? t("food") : t("technology") + " · Online"}
    </Text>
    {pending && <Text style={s.meta}>{t("comparing")}</Text>}
    {!pending && failed && <Button label={t("retry")} onPress={catalog.refresh} />}
    {!pending && !quotes.length && <Text style={s.notice}>{t(failed ? "compareError" : "missingPrices")}</Text>}
    {!pending && quotes.length > 0 && !cheapest && <Text style={s.notice}>{t("incomplete")}</Text>}
    {quotes.map(quote => {
      const missing = basket.filter((_, i) => quote.items[i].subtotal_eur === null);
      const best = !pending && !failed && quote.complete && quote.indicative === cheapest?.indicative &&
        quote.total_eur === cheapest?.total_eur;
      return <View key={quote.retailer_code} style={s.panel}>
        <Text style={[s.productName, { color: merchantInk(quote.retailer_code, dark) }]}>
          {quote.retailer_name} · {basket.length - missing.length}/{basket.length}
        </Text>
        <Text style={s.price}>
          {t(quote.complete ? "basketTotal" : "subtotal")} · {quote.indicative ? "≈ " : ""}
          {eur.format(Number(quote.total_eur ?? quote.subtotal_eur))}
        </Text>
        {best && <Text style={s.badge}>{t(quote.indicative ? "bestEstimate" : "bestBasket")}</Text>}
        {quote.indicative && <Text style={s.meta}>{t("indicativePrices")} {quote.oldest_reference}</Text>}
        {quote.items.some(item => item.promotional_maximum) && <Text style={s.meta}>{t("promotionalMaximum")}</Text>}
        {missing.length > 0 && <Text style={s.meta}>
          {t("missingPrices")} · {missing.map(item => displayName(item.product)).join(", ")}
        </Text>}
      </View>;
    })}
  </View>;
}

export function ShoppingListTotals(props: Props) {
  const { t, styles: s } = useUI();
  const [open, setOpen] = useState(false);
  return <View style={{ gap: 12 }}>
    <Button label={t("compare")} primary expanded={open} onPress={() => setOpen(value => !value)} />
    {open && <>
      {props.basket.some(item => item.product.is_demo) && <Text style={s.notice}>{t("demoCompare")}</Text>}
      {(["groceries", "technology"] as const).map(category => {
        const basket = props.basket.filter(item => item.product.category_code === category && !item.product.is_demo);
        if (!basket.length) return null;
        if (category === "groceries" && !props.localityId) {
          return <Text key={category} style={s.notice}>{t("compareLocation")}</Text>;
        }
        return <VendorTotals key={category} {...props} category={category} basket={basket} />;
      })}
      <Text style={s.meta}>{t("travelExcluded")}</Text>
    </>}
  </View>;
}
