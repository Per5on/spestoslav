import { ShoppingListTotals } from "./src/catalog/ShoppingListTotals";
import { BasketComparison } from "./src/catalog/BasketComparison";
import { BrandMark } from "./src/catalog/BrandMark";
import { contrastingInk } from "./src/appearance";
import { CategoryGroups } from "./src/catalog/CategoryGroups";
import { MerchantDirectoryScreen } from "./src/catalog/MerchantDirectoryScreen";
import { WorkingHoursScreen } from "./src/catalog/WorkingHoursScreen";
import { DeleteDataScreen } from "./src/navigation/DeleteDataScreen";
import { eraseLocalData, savedListKey as storageKey, type CloudErasure } from "./src/localData";
import { LegalDocument } from "./src/legal/LegalDocument";
import { productArtwork } from "./src/catalog/samples";
import { useThumbnailManifest } from "./src/catalog/thumbnailManifest";
import { ProductThumbnail } from "./src/catalog/ProductThumbnail";
import { AppearanceScreen } from "./src/navigation/AppearanceScreen";
import { SettingsChoices } from "./src/navigation/SettingsChoices";
import { FeedbackScreen } from "./src/workflows/FeedbackScreen";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  ActivityIndicator,
  FlatList,
  Image,
  Platform,
  RefreshControl,
  ScrollView,
  View,
} from "react-native";
import * as SplashScreen from "expo-splash-screen";
import { StatusBar } from "expo-status-bar";
import {
  SafeAreaProvider,
  SafeAreaView,
  useSafeAreaInsets,
} from "react-native-safe-area-context";
import Ionicons from "@expo/vector-icons/Ionicons";
import AsyncStorage from "@react-native-async-storage/async-storage";
import { LocationPicker, Locality } from "./src/location/LocationPicker";
import { formatDate } from "./src/date";
import { API_BASE_URL, SIMULATION_MODE } from "./src/api";
import {
  BasketItem,
  MAX_BASKET_ITEMS,
  Product,
  type Retailer,
  changeQuantity,
  restoreBasket,
  indexLowestPrices, indexIndicativePrices, groupFuelResults,
  prioritizePricedProducts,
  matchesSearchText, productSearchText, searchText,
  duplicateProductQualifiers,
  productName,
} from "./src/catalog/model";
import { isGroceryChoice } from "./src/catalog/groceryChoices";
import { pricedCatalogue } from "./src/catalog/pricedCatalogue";
import { comparePublishedProducts } from "./src/catalog/productComparison";
import { countryFuelReference, fuelDisplayOffers, fuelIds } from "./src/catalog/fuelReference";
import {
  type Category,
} from "./src/catalog/catalogData";
import { enableCatalogSync } from "./src/catalog/backgroundSync";
import { useCatalog } from "./src/catalog/useCatalog";
import { Language, languages, MessageKey } from "./src/i18n";
import { Pressable, Input, Text, UIProvider, useUI, AutoFitLabel } from "./src/ui";
import { Screen } from "./src/navigation/menu";
import { OverflowMenu } from "./src/navigation/OverflowMenu";
import { AboutScreen } from "./src/navigation/AboutScreen";
import { ThirdPartiesScreen } from "./src/navigation/ThirdPartiesScreen";
import {
  CatalogToolbar,
  FuelChoice,
} from "./src/catalog/CatalogToolbar";
import { Button } from "./src/Action";
import { SessionProvider } from "./src/workflows/session";
import { AccountScreen } from "./src/workflows/AccountScreen";
import { ScanScreen } from "./src/workflows/ScanScreen";
import { ReceiptsScreen } from "./src/workflows/ReceiptsScreen";

if (Platform.OS !== "web") {
  void SplashScreen.preventAutoHideAsync().catch(() => undefined);
}

const tabs = [
  { id: "groceries", label: "food", icon: "cart-outline" },
  { id: "fuel", label: "fuel", icon: "car-outline" },
  { id: "technology", label: "technology", icon: "laptop-outline" },
] as const;
function AddButton({
  name,
  onAdd,
  disabled,
}: {
  name: string;
  onAdd: () => boolean;
  disabled: boolean;
}) {
  const { t, styles: s, color } = useUI();
  const [added, setAdded] = useState(false);
  const timer = useRef<ReturnType<typeof setTimeout> | undefined>(undefined);
  useEffect(() => () => clearTimeout(timer.current), []);
  return (
    <Pressable
      accessibilityRole="button"
      accessibilityLabel={`${t("add")} ${name}`}
      disabled={disabled}
      onPress={() => {
        if (!onAdd()) return;
        clearTimeout(timer.current);
        setAdded(true);
        timer.current = setTimeout(() => setAdded(false), 1000);
      }}
      style={[s.add, added && s.added]}
    >
      <Ionicons
        name="cart-outline"
        size={22}
        color={added ? "#fff" : color("#f48100")}
      />
    </Pressable>
  );
}
const FUEL_STATION_LOGOS: Record<string, string> = {
  "eko": "https://bg.fuelo.net/img/logos/eko-gr-small.png",
  "еко": "https://bg.fuelo.net/img/logos/eko-gr-small.png",
  "lukoil": "https://bg.fuelo.net/img/logos/lukoil-small.png",
  "лукойл": "https://bg.fuelo.net/img/logos/lukoil-small.png",
  "omv": "https://bg.fuelo.net/img/logos/omv-new-small.png",
  "омв": "https://bg.fuelo.net/img/logos/omv-new-small.png",
  "rompetrol": "https://bg.fuelo.net/img/logos/rompetrol-small.png",
  "ромпетрол": "https://bg.fuelo.net/img/logos/rompetrol-small.png",
  "shell": "https://bg.fuelo.net/img/logos/shell-small.png",
  "шелл": "https://bg.fuelo.net/img/logos/shell-small.png",
  "petrol": "https://bg.fuelo.net/img/logos/petrol-small.png",
  "петрол": "https://bg.fuelo.net/img/logos/petrol-small.png",
  "dieselor": "https://bg.fuelo.net/img/logos/dieselor-small.png",
  "круиз": "https://bg.fuelo.net/img/logos/cruise-small.png",
  "poweroil": "https://bg.fuelo.net/img/logos/poweroil-small.png",
  "бенита": "https://bg.fuelo.net/img/logos/benita-small.png",
  "vmpetroleum": "https://bg.fuelo.net/img/logos/vm-small.png",
  "avia": "https://bg.fuelo.net/img/logos/avia-small.png",
  "insaoil": "https://bg.fuelo.net/img/logos/insaoil-small.png",
  "топливо": "https://bg.fuelo.net/img/logos/toplivo-small.png",
  "екопетрол": "https://bg.fuelo.net/img/logos/ecopetrol-small.png",
  "eldrive": "https://bg.fuelo.net/img/logos/eldrive-small.png",
  "fines": "https://bg.fuelo.net/img/logos/fines-small.png",
  "gigacharger": "https://bg.fuelo.net/img/logos/gigacharger-small.png",
  "petrolgo": "https://bg.fuelo.net/img/logos/petrolgo-small.png",
};
const FUEL_STATION_BRANDS = Object.entries(FUEL_STATION_LOGOS)
  .sort(([a], [b]) => b.length - a.length);

function fuelStationLogo(retailerName: string): string | undefined {
  const normalized = retailerName.toLocaleLowerCase("bg-BG").replace(/[^a-zа-я0-9]/g, "");
  const match = FUEL_STATION_BRANDS.find(([brand]) => normalized.includes(brand));
  return match?.[1];
}

export default function App() {
  const [reset, setReset] = useState<Promise<CloudErasure> | null>(null);
  const [resetNotice, setResetNotice] = useState<MessageKey | "">("");
  useEffect(() => {
    if (!reset) return;
    // Main and both providers are unmounted before clearing their persisted state.
    void (async () => {
      const cloud = await reset.catch(() => "unconfirmed");
      const local = await eraseLocalData().catch(() => false);
      setResetNotice(!local ? "deleteDataFailed" : cloud === "unconfirmed"
        ? "deleteDataPartial" : cloud === "deleted" ? "deleteDataDone" : "deleteDataLocal");
      setReset(null);
    })();
  }, [reset]);
  return (
    <SafeAreaProvider>
      {reset ? <View style={{ flex: 1, justifyContent: "center" }}>
        <ActivityIndicator accessibilityRole="progressbar" color="#195b27" />
      </View> : <UIProvider>
        <SessionProvider>
          <Main initialNotice={resetNotice} onErase={setReset} />
        </SessionProvider>
      </UIProvider>}
    </SafeAreaProvider>
  );
}
const mockBatch = SIMULATION_MODE && Platform.OS === "web" && typeof location !== "undefined"
  ? Number(new URLSearchParams(location.search).get("batch"))
  : 0;
const tabBatchSize = mockBatch === 10 || mockBatch === 20 ? mockBatch : 15;
type TabRow =
  | { kind: "product"; key: string; value: Product }
  | { kind: "basket"; key: string; value: BasketItem }
  | { kind: "fuel"; key: string; value: ReturnType<typeof groupFuelResults>[number] }
  | { kind: "retailer"; key: string; value: Retailer };

function Main({ initialNotice, onErase }: {
  initialNotice: MessageKey | "";
  onErase: (cloud: Promise<CloudErasure>) => void;
}) {
  const startupShown = useRef(false);
  const { t, language, setLanguage, fontScale, setFontScale, styles: s, color, palette } = useUI();
  const insets = useSafeAreaInsets();
  const [headerHeight, setHeaderHeight] = useState(48);
  const headerInk = palette === 0 ? "#fff" : contrastingInk(color("#195b27", true));
  const selectedInk = palette === 0 ? "#fff" : contrastingInk(color("#ff8500", true));
  const contentRef = useRef<ScrollView>(null);
  const tabList = useRef<FlatList<TabRow>>(null);
  const [category, setCategory] = useState<Category>("groceries"),
    [screen, setScreen] = useState<Screen>("catalog");
  const [locality, setLocality] = useState<Locality | null>(null),
    [basket, setBasket] = useState<BasketItem[]>([]),
    [restored, setRestored] = useState(false);
  const [fuel, setFuel] = useState<FuelChoice>("petrol");
  const [appliedQuery, setAppliedQuery] = useState("");
  const [selectedProductId, setSelectedProductId] = useState<string>();
  const [query, setQuery] = useState(""),
    [searchOpen, setSearchOpen] = useState(false),
    [suggestionLimit, setSuggestionLimit] = useState(tabBatchSize),
    [group, setGroup] = useState<string | null>(null);
  const [notice, setNotice] = useState<MessageKey | "">(initialNotice);
  const [expandedId, setExpandedId] = useState<string>();
  const catalog = useCatalog(category, locality?.id, SIMULATION_MODE, {
    active: restored && screen === "catalog",
  });
  const thumbnailUrls = useThumbnailManifest(catalog.revision, restored);
  useEffect(() => {
    if (restored) void enableCatalogSync().catch(error => console.warn("Could not schedule catalogue sync", error));
  }, [restored]);
  useEffect(() => {
    contentRef.current?.scrollTo({ y: 0, animated: false });
    tabList.current?.scrollToOffset({ offset: 0, animated: false });
  }, [screen, category]);
  useEffect(() => {
    let alive = true;
    AsyncStorage.getItem(storageKey)
      .then((raw) => {
        if (!alive || !raw) return;
        const saved = JSON.parse(raw);
        setBasket(restoreBasket(saved.basket));
        const l = saved.locality;
        if (l && typeof l.id === "string" && typeof l.name === "string")
          setLocality({
            id: l.id,
            name: l.name,
            name_bg: l.name_bg,
            name_latin: l.name_latin,
            type: l.type,
            municipality: l.municipality,
            region: l.region,
          });
      })
      .catch(() => {
        if (alive) setNotice("savedError");
      })
      .finally(() => {
        if (alive) setRestored(true);
      });
    return () => {
      alive = false;
    };
  }, []);
  useEffect(() => {
    if (restored)
      AsyncStorage.setItem(
        storageKey,
        JSON.stringify({ basket, locality }),
      ).catch(() => setNotice("saveError"));
  }, [basket, locality, restored]);
  const qualifiers = useMemo(() => duplicateProductQualifiers([
    ...basket.map(item => item.product), ...catalog.products,
  ]), [basket, catalog.products]);
  const displayName = useCallback((p: Product) => {
    if (p.is_demo) {
      if (p.id === "demo-milk") return t("demoMilk");
      if (p.id === "demo-oil") return t("demoOil");
      if (p.id === "demo-sugar") return t("demoSugar");
    }
    const qualifier = isGroceryChoice(p) ? p.package : qualifiers.get(p.id) ?? p.identityQualifier;
    return qualifier ? `${productName(p)} · ${qualifier}` : productName(p);
  }, [qualifiers, t]);
  function change(p: Product, delta: number) {
    if (delta > 0 && !restored) return false;
    if (
      delta > 0 &&
      basket.length >= MAX_BASKET_ITEMS &&
      !basket.some((i) => i.product.id === p.id)
    ) {
      setNotice("limit");
      return false;
    }
    const qualifier = qualifiers.get(p.id) ?? p.identityQualifier;
    setBasket((items) => changeQuantity(items, qualifier ? { ...p, identityQualifier: qualifier } : p, delta));
    return true;
  }
  function switchTab(id: Category) {
    setNotice("");
    setExpandedId(undefined);
    if (category !== id) {
      setGroup(null);
      setQuery("");
      setAppliedQuery("");
      setSelectedProductId(undefined);
      setSearchOpen(false);
    }
    setCategory(id);
    setScreen("catalog");
  }
  const active = screen === "catalog" ? category : null;
  const title = screen === "basket" ? "list" : screen === "catalog" ? "products" : screen;
  const alternativeFuelMode = fuel === "cng" || fuel === "ev";
  const fuelProductId = alternativeFuelMode ? "" : catalog.products.find(p => p.fuel_type === fuel)?.id ?? fuelIds[fuel as keyof typeof fuelIds];
  const [priceRevision, setPriceRevision] = useState(0);
  useEffect(() => {
    const now = Date.now();
    let next = Infinity;
    for (const row of catalog.prices) {
      const expiry = row.expires_at ? Date.parse(row.expires_at) : NaN;
      if (expiry > now) next = Math.min(next, expiry);
    }
    for (const row of catalog.online) {
      const expiry = Date.parse(row.valid_until);
      if (expiry > now) next = Math.min(next, expiry);
    }
    if (!Number.isFinite(next)) return;
    const timer = setTimeout(() => setPriceRevision(v => v + 1), Math.min(next - now, 2147483647));
    return () => clearTimeout(timer);
  }, [catalog.prices, catalog.online, priceRevision]);
  const priceIndex = useMemo(
    () => indexLowestPrices(catalog.prices, catalog.stores),
    [catalog.prices, catalog.stores, priceRevision],
  );
  const catalogue = useMemo(() => {
    if (category === "fuel") return { products: catalog.products, offers: fuelDisplayOffers(catalog.online) };
    return pricedCatalogue(category, catalog);
  },
    [catalog.products, catalog.online, catalog.prices, catalog.stores, catalog.categoryPrices, category, priceRevision],
  );
  const indicativePrices = useMemo(
    () => indexIndicativePrices(catalogue.offers, category === "fuel" ? catalog.stores : undefined),
    [catalogue.offers, catalog.stores, category, priceRevision],
  );
  const fuelResults = useMemo(() => category === "fuel" && !alternativeFuelMode
    ? groupFuelResults(catalog.stores, fuelProductId, priceIndex.branches, indicativePrices.chains, priceIndex.branchDates)
    : [], [category, alternativeFuelMode, catalog.stores, fuelProductId, priceIndex.branches, priceIndex.branchDates, indicativePrices.chains]);
  const fuelBranchLabel = useMemo(
    () => typeof Intl.PluralRules === "function" ? new Intl.PluralRules(language) : undefined,
    [language],
  );
  const availableVendors = useMemo(() => {
    const vendors = new Map<string, { name: string; branches: number }>();
    for (const store of catalog.stores) {
      const key = store.retailer_code ?? store.retailer_name;
      const current = vendors.get(key);
      vendors.set(key, {
        name: store.retailer_name,
        branches: (current?.branches ?? 0) + 1,
      });
    }
    return [...vendors.values()].sort((a, b) => a.name.localeCompare(b.name, language));
  }, [catalog.stores, language]);
  const hasFuelPrices = fuelResults.some(row =>
    row.branchCount > 0 || row.stations.some(station => station.price !== undefined));
  const fuelReference = !alternativeFuelMode && !hasFuelPrices ? countryFuelReference(fuel as keyof typeof fuelIds) : undefined;
  const selectedAlternativeStations = alternativeFuelMode
    ? catalog.alternativeFuelStations.filter(station => station.station_type === (fuel === "cng" ? "CNG" : "EV"))
    : [];
  const searchActive = searchOpen || Boolean(appliedQuery);
  const searchIndex = useMemo(() => searchActive
    ? new Map(catalogue.products.map(p => [p.id, productSearchText(p, displayName(p))]))
    : undefined, [catalogue.products, displayName, searchActive]);
  const visible = useMemo(() => {
    if (selectedProductId) return catalogue.products.filter(p => p.id === selectedProductId);
    if (appliedQuery && searchIndex) {
      const tokens = appliedQuery.split(" ");
      return catalogue.products.filter(p => matchesSearchText(searchIndex.get(p.id) ?? "", tokens));
    }
    const filtered = group ? catalogue.products.filter(p => p.group_code === group) : catalogue.products;
    return prioritizePricedProducts(filtered, indicativePrices.products);
  }, [catalogue.products, group, appliedQuery, selectedProductId, searchIndex, indicativePrices.products]);
  const groups = useMemo(() => {
    const available = new Set(catalogue.products.map(p => p.group_code).filter(
      (code): code is string => Boolean(code),
    ));
    const configured = category === "groceries"
      ? ["pantry", "produce", "meat-fish", "dairy-eggs", "bakery-breakfast", "spices-drinks"]
      : category === "technology"
        ? ["mobile", "major-appliances", "small-appliances", "tv-computing", "smart-home-mobility"]
        : [];
    return [...new Set([...configured, ...available])];
  }, [catalogue.products, category]);
  const groupNames: Record<string, MessageKey> = {"mobile":"groupMobile","major-appliances":"groupMajor","small-appliances":"groupSmall","tv-computing":"groupComputing","smart-home-mobility":"groupSmart","dairy-eggs":"groupDairy","bakery-breakfast":"groupBakery",produce:"groupProduce","meat-fish":"groupMeat",pantry:"groupPantry","spices-drinks":"groupSpices"};
  const suggestions = useMemo(() => {
    const normalizedQuery = searchText(query);
    if (!searchOpen || !normalizedQuery || !searchIndex) return [];
    const tokens = normalizedQuery.split(" ");
    return catalogue.products.filter(p => matchesSearchText(searchIndex.get(p.id) ?? "", tokens));
  }, [catalogue.products, query, searchIndex, searchOpen]);
  useEffect(() => setSuggestionLimit(tabBatchSize), [query, category]);
  function thumbnail(p: Product, compact = false) {
    const art = productArtwork(p.groceryAliases ? { ...p, name: p.groceryAliases[0] } : p);
    return <ProductThumbnail key={catalog.revision} id={p.id} name={displayName(p)}
      uri={p.image_url} representativeUri={art.code ? thumbnailUrls[art.code] : undefined}
      fallback={art.source} symbolic={art.symbolic} compact={compact} />;
  }
  const comparison = useMemo(() => {
    if (!expandedId || !locality || category === "fuel") return null;
    const product = catalogue.products.find(item => item.id === expandedId);
    if (!product) return null;
    return comparePublishedProducts([product], [product], catalogue.offers, catalog.stores);
  }, [expandedId, locality, category, catalogue, catalog.stores]);
  function productCard(p: Product) {
    const expanded = p.id === expandedId;
    const price = p.is_demo ? null : indicativePrices.products.get(p.id) ?? null;
    const referenceDate = indicativePrices.referenceDates.get(p.id);
    return (
      <View key={p.id}>
        <View style={[s.card, { paddingVertical: 6, minHeight: 108 }]}>
          {thumbnail(p)}
          <Pressable
            accessibilityRole="button"
            accessibilityLabel={displayName(p)}
            accessibilityState={{ expanded }}
            style={{ flex: 1, flexDirection: "row", alignItems: "center", gap: 8 }}
            disabled={p.is_demo}
            onPress={() => setExpandedId(expanded ? undefined : p.id)}
          >
            <View style={{ flex: 1, gap: 4 }}>
              {p.is_demo && <Text style={s.badge}>{t("demo")}</Text>}
              <Text style={s.productName}>{displayName(p)}</Text>
              <Text style={price === null ? s.meta : s.price}>
                {price === null
                  ? t(catalog.onlineError ? "priceUnavailable" : "noPrice")
                  : `${t("from")} ${price.toFixed(2)} €`}
              </Text>
              {indicativePrices.stalePrices.has(p.id)
                ? <Text numberOfLines={1} ellipsizeMode="tail" style={s.meta}>{t("lastKnownPrice")}{referenceDate ? ` · ${formatDate(referenceDate)}` : ""}</Text>
                : !!referenceDate && <Text numberOfLines={1} ellipsizeMode="tail" style={s.meta}>{t("fuelReference")} {formatDate(referenceDate)}</Text>}
              {price !== null && indicativePrices.promotionalMaxima.has(p.id) &&
                <Text style={s.meta}>{t("promotionalMaximum")}</Text>}
            </View>
            {!p.is_demo && <Ionicons name={expanded ? "chevron-up" : "chevron-down"} size={18} color={color("#19562a")} />}
          </Pressable>
          <AddButton
            name={displayName(p)}
            disabled={!restored}
            onAdd={() => change(p, 1)}
          />
        </View>
        {expanded && (!locality ? <Text style={s.notice}>{t("compareLocation")}</Text> :
          comparison && <BasketComparison comparison={comparison} />)}
      </View>
    );
  }
  const photoFooter = screen === "catalog" && category !== "fuel";
  const tabRows = useMemo<TabRow[]>(() => {
    if (screen === "basket") {
      return basket.map(value => ({ kind: "basket", key: value.product.id, value }));
    }
    if (screen !== "catalog") return [];
    if (category !== "fuel") {
      return visible.map(value => ({ kind: "product", key: value.id, value }));
    }
    return alternativeFuelMode ? [] : locality
      ? fuelResults.map(value => ({ kind: "fuel", key: value.key, value }))
      : catalog.retailers.map(value => ({ kind: "retailer", key: value.code, value }));
  }, [screen, basket, category, visible, locality, fuelResults, catalog.retailers, alternativeFuelMode]);
  function renderTabRow({ item }: { item: TabRow }) {
    switch (item.kind) {
      case "product":
        return productCard(item.value);
      case "retailer": {
        const chain = item.value;
        const estimate = catalogue.offers.find(offer => offer.retailer_code === chain.code && offer.product_id === fuelProductId);
        const logo = fuelStationLogo(`${chain.name} ${chain.code}`);
        return (
          <View style={s.store}>
            <BrandMark name={chain.name} code={chain.code} uri={logo} size={48} />
            <View style={{ flex: 1, gap: 5 }}>
              <Text style={s.productName}>{chain.name}</Text>
              <Text style={s.meta}>{t("chainOverview")}</Text>
              {estimate && <Text style={s.price}>{Number(estimate.price_eur).toFixed(2)} €/L</Text>}
              {estimate?.is_stale
                ? <Text numberOfLines={1} ellipsizeMode="tail" style={s.meta}>{t("lastKnownPrice")}{estimate.reference_date ? ` · ${formatDate(estimate.reference_date)}` : ""}</Text>
                : !!estimate?.reference_date && <Text numberOfLines={1} ellipsizeMode="tail" style={s.meta}>{t("fuelReference")} {formatDate(estimate.reference_date)}</Text>}
            </View>
          </View>
        );
      }
      case "fuel": {
        const row = item.value;
        const count = fuelBranchLabel?.select(row.branchCount) ?? (row.branchCount === 1 ? "one" : "other");
        const label = count === "one" ? "fuelBranchOne" : count === "few" ? "fuelBranchFew" : "fuelBranchMany";
        return <View key={row.key} style={s.store}>
          <BrandMark name={row.name} code={row.key} uri={fuelStationLogo(row.name)} size={48} />
          <View style={{ flex: 1, gap: 5 }}>
            <Text style={s.productName}>{row.name}</Text>
            {row.branchCount > 0 && row.estimate && (
              <>
                <Text style={s.price}>{Number(row.estimate.price_eur).toFixed(2)} €/L</Text>
                <Text style={s.meta}>{row.branchCount} {t(label)}</Text>
                {row.estimate.is_stale
                  ? <Text numberOfLines={1} ellipsizeMode="tail" style={s.meta}>{t("lastKnownPrice")}{row.estimate.reference_date ? ` · ${formatDate(row.estimate.reference_date)}` : ""}</Text>
                  : !!row.estimate.reference_date && <Text numberOfLines={1} ellipsizeMode="tail" style={s.meta}>{t("fuelReference")} {formatDate(row.estimate.reference_date)}</Text>}
              </>
            )}
            {row.stations.map(({ store, price, collected_at }) => {
              const logo = fuelStationLogo(`${store.retailer_name} ${store.retailer_code ?? ""}`);
              return (
                <View key={store.id} style={{ gap: 4 }}>
                  <Text style={s.meta}>{store.address}</Text>
                  <View style={{ flexDirection: "row", alignItems: "center", gap: 8 }}>
                    <BrandMark name={store.retailer_name} code={store.retailer_code ?? store.retailer_name}
                      uri={logo} size={36} />
                    {price !== undefined && <Text style={s.price}>{price.toFixed(2)} €/L</Text>}
                  </View>
                  {!!collected_at && <Text numberOfLines={1} ellipsizeMode="tail" style={s.meta}>{t("fuelReference")} {formatDate(collected_at)}</Text>}
                </View>
              );
            })}
          </View>
        </View>;
      }
      case "basket": {
        const { product: p, quantity } = item.value;
        return (
          <View key={p.id} testID="basket-item" style={[s.panel, { padding: 8, gap: 6, borderRadius: 11 }]}>
            <View
              style={{
                flexDirection: "row",
                alignItems: "center",
                gap: 12,
              }}
            >
              {(p.category_code === "groceries" || p.category_code === "technology") && thumbnail(p, true)}
              <View style={{ flex: 1, gap: 2 }}>
                <Text numberOfLines={2} style={[s.productName, { fontSize: 14, lineHeight: 17 }]}>{displayName(p)}</Text>
                {p.is_demo && (
                  <Text style={s.meta}>{t("demoProduct")}</Text>
                )}
              </View>
            </View>
            <View style={s.row}>
              <Button
                label="−"
                compact
                onPress={() => change(p, -1)}
              />
              <Text
                accessibilityLabel={`${t("quantity")} ${quantity}`}
                style={[s.price, { fontSize: 16 }]}
              >
                {quantity}
              </Text>
              <Button
                label="+"
                compact
                onPress={() => change(p, 1)}
              />
              <Button
                label={t("remove")}
                compact
                onPress={() => {
                  setBasket((items) =>
                    items.filter((i) => i.product.id !== p.id),
                  );
                  setExpandedId(undefined);
                }}
              />
            </View>
          </View>
        );
      }
    }
  }
  const bodyHeader = (
    <View style={{ gap: 11 }}>
      {screen === "catalog" ? (
        <>
        <CatalogToolbar fuel={category === "fuel" ? fuel : undefined}
          onFuel={setFuel}>
          {category !== "fuel" && (
            <Input
              testID="product-search"
              accessibilityLabel={t("searchProduct")}
              placeholder={t("searchProduct")}
              style={s.productSearch}
              value={query}
              maxLength={80}
              returnKeyType="search"
              onFocus={() => setSearchOpen(true)}
              onChangeText={(value) => {
                setQuery(value);
                setSelectedProductId(undefined);
                setSearchOpen(true);
                if (!value.trim()) setAppliedQuery("");
              }}
              onSubmitEditing={({ nativeEvent }) => {
                const normalizedQuery = searchText(nativeEvent.text);
                setSelectedProductId(undefined);
                setAppliedQuery(normalizedQuery);
                if (normalizedQuery) setGroup(null);
                setSearchOpen(false);
                tabList.current?.scrollToOffset({ offset: 0, animated: false });
              }}
            />
          )}
        </CatalogToolbar>
        {false && category !== "fuel" && locality && availableVendors.length > 0 && (
          <View testID="locality-vendors" style={s.panel}>
            <Text accessibilityRole="header" style={s.heading}>{t("stores")}</Text>
            <Text style={s.meta}>
              {availableVendors.map(vendor => vendor.branches > 1
                ? `${vendor.name} · ${vendor.branches}`
                : vendor.name).join("  •  ")}
            </Text>
          </View>
        )}
        </>
      ) : (
        <View style={s.headingRow}>
            <Pressable
              accessibilityRole="button"
              accessibilityLabel={t("back")}
              style={s.button}
              onPress={() =>
                setScreen(
                  ["font", "language", "appearance", "deleteData", "terms", "privacy"].includes(screen)
                    ? "settings"
                    : screen === "feedback" || screen === "thirdParties"
                      ? "about"
                      : "catalog",
                )
              }
            >
              <Ionicons name="arrow-back" color={color("#19562a")} size={20} />
            </Pressable>
          <Text style={[s.heading, ["settings", "language", "font", "terms", "privacy"].includes(screen) && { color: "#111" }]}>{t(title)}</Text>
        </View>
      )}
      {SIMULATION_MODE && <Text style={s.notice}>{t("simulationNotice")}</Text>}
      {!!notice && (
        <Text accessibilityLiveRegion="polite" style={s.notice}>
          {t(notice)}
        </Text>
      )}
      {screen === "catalog" && (
        <>
          {category !== "fuel" ? (
            <>
              {suggestions.length > 0 && (
                <View testID="product-suggestions" style={s.panel}>
                  {suggestions.slice(0, suggestionLimit).map(p => (
                    <Button key={p.id} label={displayName(p)} onPress={() => {
                      setSelectedProductId(p.id);
                      setAppliedQuery("");
                      setGroup(null);
                      setQuery(displayName(p));
                      setSearchOpen(false);
                      tabList.current?.scrollToOffset({ offset: 0, animated: false });
                    }} />
                  ))}
                  {suggestions.length > suggestionLimit && (
                    <Button label={`${t("showMore")} (${suggestionLimit}/${suggestions.length})`}
                      onPress={() => setSuggestionLimit(n => n + tabBatchSize)} />
                  )}
                </View>
              )}
              {catalog.loading && <ActivityIndicator color={color("#19562a")} />}
              {!!catalog.error && (
                <View style={{ gap: 8 }}>
                  <Text style={s.notice}>{t(catalog.error)}</Text>
                  <Button label={t("retry")} onPress={catalog.refresh} />
                </View>
              )}
              {!!groups.length && (
                <CategoryGroups key={category} technology={category === "technology"}
                  groups={[
                    { code: null, label: t(category === "technology" ? "allProducts" : "allGroceries") },
                    ...groups.map(code => ({ code, label: groupNames[code] ? t(groupNames[code]) : code })),
                  ]}
                  selected={group} onSelect={code => {
                    setGroup(code);
                    setAppliedQuery("");
                    setSelectedProductId(undefined);
                    setQuery("");
                    setSearchOpen(false);
                  }} />
              )}
              {!catalog.loading && !catalog.error && !visible.length && (
                <Text style={s.meta}>{t("emptyProducts")}</Text>
              )}
            </>
          ) : (
            <>
              {fuelReference && (
                <View style={s.store}>
                  <View style={{ flex: 1, gap: 5 }}>
                    <Text style={s.price}>{fuelReference.price.toFixed(2)} €/L</Text>
                    {fuelReference.is_stale
                      ? <Text style={s.meta}>{t("lastKnownPrice")}</Text>
                      : !!fuelReference.date && <Text numberOfLines={1} ellipsizeMode="tail" style={s.meta}>{t("fuelReference")} {formatDate(fuelReference.date)}</Text>}
                  </View>
                </View>
              )}
              {alternativeFuelMode ? (!locality && <Text style={s.notice}>{t("compareLocation")}</Text>) : !locality ? <>
                <Text style={s.notice}>{t("chainCoverage")}</Text>
                {catalog.chainLoading && <ActivityIndicator color={color("#19562a")} />}
              </> : !hasFuelPrices && (
                catalog.fuelLoading
                  ? <ActivityIndicator testID="fuel-loading" color={color("#19562a")} />
                  : null
              )}
              {!alternativeFuelMode && locality &&
                !catalog.storeLoading &&
                !catalog.storeError &&
                !catalog.stores.length && (
                  <Text style={s.notice}>{t("noStores")}</Text>
                )}
              {alternativeFuelMode && catalog.alternativeFuelError && (
                <Text style={s.notice}>{t("stationUnavailable")}</Text>
              )}
              {alternativeFuelMode && selectedAlternativeStations.length > 0 && (
                <View testID="alternative-fuel-stations" style={s.panel}>
                  <Text accessibilityRole="header" style={s.heading}>{t("alternativeFuelStations")}</Text>
                  {selectedAlternativeStations.map(station => (
                    <View key={station.id} style={{ gap: 4 }}>
                      <Text style={s.productName}>
                        {station.venue_name || station.operator_name ||
                          (station.station_type === "CNG" ? t("cngStation") : t("evStation"))}
                      </Text>
                      {!!station.operator_name && !!station.venue_name && (
                        <Text style={s.meta}>{station.operator_name}</Text>
                      )}
                      <Text style={s.meta}>
                        {station.station_type === "CNG" ? t("cngStation") : t("evStation")}
                        {" · "}
                        {station.match_scope === "municipality"
                          ? t("municipalityMatch")
                          : station.match_scope === "settlement"
                            ? t("settlementMatch")
                            : t("localityMatch")}
                        {" · "}
                        {station.match_scope === "municipality"
                          ? station.municipality || locality?.municipality || station.matched_locality
                          : station.matched_locality}
                      </Text>
                      {!!station.address && <Text style={s.meta}>{station.address}</Text>}
                      {!!station.location_description && station.location_description !== station.address && (
                        <Text style={s.meta}>{station.location_description}</Text>
                      )}
                      {station.power_kw != null && (
                        <Text style={s.meta}>{station.power_kw} kW</Text>
                      )}
                      {!!station.access_details && <Text style={s.meta}>{station.access_details}</Text>}
                    </View>
                  ))}
                </View>
              )}
            </>
          )}
        </>
      )}
      {screen === "basket" && !basket.length && <Text style={s.notice}>{t("emptyList")}</Text>}
    </View>
  );
  const bodyFooter = (
    <View style={{ gap: 11 }}>
      {screen === "basket" && basket.length > 0 &&
        <ShoppingListTotals basket={basket} localityId={locality?.id} displayName={displayName} />}
      {screen === "merchants" && <MerchantDirectoryScreen />}
      {screen === "scan" && (
        <ScanScreen onAdd={(product) => change(product, 1)} />
      )}
      {screen === "login" && <AccountScreen />}
      {screen === "receipts" && (
        <ReceiptsScreen
          localityId={locality?.id}
          onLogin={() => setScreen("login")}
        />
      )}
      {screen === "settings" && (
        <View testID="settings-columns" style={{ flexDirection: "row", gap: 8 }}>
          <View style={{ flex: 1, minWidth: 0 }}>
            <SettingsChoices singleColumn items={[
              { value: "language", label: t("language"), icon: "language-outline" },
              { value: "appearance", label: t("appearance"), icon: "color-palette-outline" },
              { value: "font", label: t("font"), icon: "text-outline" },
            ]} onSelect={value => setScreen(value as "appearance" | "font" | "language")} />
          </View>
          <View style={{ flex: 1, minWidth: 0 }}>
            <SettingsChoices singleColumn items={[
              { value: "terms", label: t("terms"), icon: "document-text-outline" },
              { value: "privacy", label: t("privacy"), icon: "shield-checkmark-outline" },
              { value: "deleteData", label: t("deleteData"), icon: "trash-outline" },
            ]} onSelect={value => setScreen(value as "deleteData" | "terms" | "privacy")} />
          </View>
        </View>
      )}
      {screen === "deleteData" && <DeleteDataScreen onErase={onErase} />}
      {screen === "appearance" && <AppearanceScreen />}
      {screen === "workingHours" && <WorkingHoursScreen localityId={locality?.id} />}
      {screen === "about" && <AboutScreen onFeedback={() => setScreen("feedback")}
        onThirdParties={() => setScreen("thirdParties")}
        onMerchants={() => setScreen("merchants")} />}
      {screen === "thirdParties" && <ThirdPartiesScreen />}
      {screen === "feedback" && <FeedbackScreen />}
      {(screen === "terms" || screen === "privacy") && <LegalDocument key={screen} kind={screen} />}
      {screen === "language" && <SettingsChoices radio items={languages.map(l => ({ value: l.code, label: l.name }))}
        selected={language} onSelect={value => setLanguage(value as Language)} />}
      {screen === "font" && <View style={{ gap: 12 }}>
        <SettingsChoices radio items={[
          { value: "0.9", label: t("small") }, { value: "1", label: t("normal") },
          { value: "1.15", label: t("large") }, { value: "1.3", label: t("extraLarge") },
        ]} selected={String(fontScale)} onSelect={value => setFontScale(Number(value))} />
        <Text style={{ color: "#111" }}>{t("fontPreview")}</Text>
      </View>}
    </View>
  );
  return (
    <SafeAreaView style={s.page} edges={["top", "bottom"]} onLayout={() => {
      if (Platform.OS === "web" || startupShown.current) return;
      startupShown.current = true;
      SplashScreen.hide();
    }}>
      <StatusBar style={headerInk === "#fff" ? "light" : "dark"} />
      <View testID="app-header" style={s.header} onLayout={event => setHeaderHeight(event.nativeEvent.layout.height)}>
        <Image accessible={false} source={require("./assets/money-bag-logo.png")}
          resizeMode="contain" style={{ width: 34, height: 34 }} />
        <View style={{ flex: 1 }}>
          <AutoFitLabel label="Спестовник" baseSize={19} style={[s.brand, { color: headerInk, width: "100%" }]} />
          <Text numberOfLines={1} ellipsizeMode="tail" style={[s.tagline, { flexShrink: 1 }, palette !== 0 && { color: headerInk }]}>{t("tagline")}</Text>
        </View>
        <Pressable
          accessibilityRole="button"
          accessibilityLabel={`${t("list")}: ${basket.length}`}
          onPress={() => setScreen("basket")}
          style={s.settingsButton}
        >
          <Ionicons name="basket-outline" size={23} color={color("#f48100")} />
          {basket.length > 0 && (
            <Text style={s.count}>{basket.length}</Text>
          )}
        </Pressable>
        <OverflowMenu iconColor={headerInk} top={insets.top + headerHeight} onSelect={(next) => {
          setExpandedId(undefined);
          setScreen(next);
          setNotice("");
        }} />
      </View>
      {screen !== "merchants" && <View style={s.locationBar}>
        <LocationPicker
          apiBaseUrl={API_BASE_URL}
          selected={locality}
          onSelect={(l) => {
            setLocality(l);
            setExpandedId(undefined);
          }}
        />
      </View>}
      {screen === "catalog" || screen === "basket" ? (
        <FlatList
          key={screen === "basket" ? "basket" : category}
          ref={tabList}
          data={tabRows}
          keyExtractor={row => row.key}
          renderItem={renderTabRow}
          initialNumToRender={tabBatchSize}
          maxToRenderPerBatch={tabBatchSize}
          windowSize={5}
          keyboardShouldPersistTaps="handled"
          contentContainerStyle={s.body}
          ListHeaderComponent={bodyHeader}
          ListFooterComponent={screen === "basket" ? bodyFooter : null}
          refreshControl={Platform.OS !== "web" && screen === "catalog"
            ? <RefreshControl refreshing={catalog.refreshing} onRefresh={catalog.refresh}
                colors={[color("#19562a")]} tintColor={color("#19562a")} />
            : undefined}
        />
      ) : (
        <ScrollView ref={contentRef} keyboardShouldPersistTaps="handled" contentContainerStyle={s.body}>
          {bodyHeader}
          {bodyFooter}
        </ScrollView>
      )}
      {photoFooter ? (
        <View testID="catalog-footer" style={s.catalogFooter}>
          <Text style={s.catalogFooterText}>{t("illustrativePhotoShort")}</Text>
        </View>
      ) : null}
      <View style={s.tabs}>
        {tabs.map((tab) => (
          <Pressable
            key={tab.id}
            accessibilityRole="tab"
            accessibilityLabel={t(tab.label)}
            accessibilityState={{ selected: active === tab.id }}
            aria-selected={active === tab.id}
            style={[s.tab, active === tab.id && s.activeTab]}
            onPress={() => switchTab(tab.id)}
          >
            <Ionicons testID={`tab-icon-${tab.id}`} name={tab.icon} size={20}
              accessible={false} color={active === tab.id ? selectedInk : color("#19562a")} />
            <AutoFitLabel
              label={t(tab.label)}
              baseSize={12}
              allowWrap
              style={[
                s.tabText,
                { width: "100%" },
                active === tab.id && { color: selectedInk },
              ]}
            />
          </Pressable>
        ))}
      </View>
    </SafeAreaView>
  );
}
