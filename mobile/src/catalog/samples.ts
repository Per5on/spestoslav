import type { ImageSourcePropType } from "react-native";
import { products } from "../../../data/demo-thumbnails/catalog.json";
import artworkBySku from "../../../data/catalogue-thumbnails/by-sku.json";
import type { Product } from "./model";

const art = {
  groceries: require("../../../data/catalogue-thumbnails/groceries.webp"),
  "dairy-eggs": require("../../../data/catalogue-thumbnails/dairy-eggs.webp"),
  "bakery-breakfast": require("../../../data/catalogue-thumbnails/bakery-breakfast.webp"),
  "meat-fish": require("../../../data/catalogue-thumbnails/meat-fish.webp"),
  "spices-drinks": require("../../../data/catalogue-thumbnails/spices-drinks.webp"),
  technology: require("../../../data/catalogue-thumbnails/technology.webp"),
  mobile: require("../../../data/catalogue-thumbnails/mobile.webp"),
  "major-appliances": require("../../../data/catalogue-thumbnails/major-appliances.webp"),
  "tv-computing": require("../../../data/catalogue-thumbnails/tv-computing.webp"),
  tomato: require("../../../data/catalogue-thumbnails/tomato.webp"),
  banana: require("../../../data/catalogue-thumbnails/banana.webp"),
  carrot: require("../../../data/catalogue-thumbnails/carrot.webp"),
  headphones: require("../../../data/catalogue-thumbnails/headphones.webp"),
  "fridge": require("../../../data/catalogue-thumbnails/fridge.webp"),
  "air-conditioner": require("../../../data/catalogue-thumbnails/air-conditioner.webp"),
  "coffee-maker": require("../../../data/catalogue-thumbnails/coffee-maker.webp"),
  "microwave": require("../../../data/catalogue-thumbnails/microwave.webp"),
  "blender": require("../../../data/catalogue-thumbnails/blender.webp"),
  "toaster": require("../../../data/catalogue-thumbnails/toaster.webp"),
  "hair-dryer": require("../../../data/catalogue-thumbnails/hair-dryer.webp"),
  "monitor": require("../../../data/catalogue-thumbnails/monitor.webp"),
  "printer": require("../../../data/catalogue-thumbnails/printer.webp"),
  "router": require("../../../data/catalogue-thumbnails/router.webp"),
  "desktop": require("../../../data/catalogue-thumbnails/desktop.webp"),
  "watch": require("../../../data/catalogue-thumbnails/watch.webp"),
  "cable": require("../../../data/catalogue-thumbnails/cable.webp"),
  "power-bank": require("../../../data/catalogue-thumbnails/power-bank.webp"),
  "smart-plug": require("../../../data/catalogue-thumbnails/smart-plug.webp"),
  "kettle": require("../../../data/catalogue-thumbnails/kettle.webp"),
  "biscuits": require("../../../data/catalogue-thumbnails/biscuits.webp"),
  "beer": require("../../../data/catalogue-thumbnails/beer.webp"),
  "tumble-dryer": require("../../../data/catalogue-thumbnails/tumble-dryer.webp"),
  "doorbell": require("../../../data/catalogue-thumbnails/doorbell.webp"),
  "milk-frother": require("../../../data/catalogue-thumbnails/milk-frother.webp"),
  "unclassified": require("../../../data/catalogue-thumbnails/unclassified.webp"),
  "wine": require("../../../data/catalogue-thumbnails/wine.webp"),
  "tea": require("../../../data/catalogue-thumbnails/tea.webp"),
  "coffee": require("../../../data/catalogue-thumbnails/coffee.webp"),
  "chocolate": require("../../../data/catalogue-thumbnails/chocolate.webp"),
  "pasta": require("../../../data/catalogue-thumbnails/pasta.webp"),
  "cheese": require("../../../data/catalogue-thumbnails/cheese.webp"),
  "yogurt": require("../../../data/catalogue-thumbnails/yogurt.webp"),
  "hand-blender": require("../../../data/catalogue-thumbnails/hand-blender.webp"),
  "mixer": require("../../../data/catalogue-thumbnails/mixer.webp"),
  "air-fryer": require("../../../data/catalogue-thumbnails/air-fryer.webp"),
  "apple": require("../../../data/catalogue-thumbnails/apple.webp"),
  "baby-puree": require("../../../data/catalogue-thumbnails/baby-puree.webp"),
  "banitsa": require("../../../data/catalogue-thumbnails/banitsa.webp"),
  "beans-tin": require("../../../data/catalogue-thumbnails/beans-tin.webp"),
  "beef": require("../../../data/catalogue-thumbnails/beef.webp"),
  "bread": require("../../../data/catalogue-thumbnails/bread.webp"),
  "butter": require("../../../data/catalogue-thumbnails/butter.webp"),
  "cabbage": require("../../../data/catalogue-thumbnails/cabbage.webp"),
  "car-charger": require("../../../data/catalogue-thumbnails/car-charger.webp"),
  "chicken": require("../../../data/catalogue-thumbnails/chicken.webp"),
  "chicken-breast": require("../../../data/catalogue-thumbnails/chicken-breast.webp"),
  "cleaning-kit": require("../../../data/catalogue-thumbnails/cleaning-kit.webp"),
  "cottage-cheese": require("../../../data/catalogue-thumbnails/cottage-cheese.webp"),
  "croissant": require("../../../data/catalogue-thumbnails/croissant.webp"),
  "cucumber": require("../../../data/catalogue-thumbnails/cucumber.webp"),
  "dry-beans": require("../../../data/catalogue-thumbnails/dry-beans.webp"),
  "e-reader": require("../../../data/catalogue-thumbnails/e-reader.webp"),
  "eggs": require("../../../data/catalogue-thumbnails/eggs.webp"),
  "filo-pastry": require("../../../data/catalogue-thumbnails/filo-pastry.webp"),
  "fish": require("../../../data/catalogue-thumbnails/fish.webp"),
  "fitness-band": require("../../../data/catalogue-thumbnails/fitness-band.webp"),
  "flash-drive": require("../../../data/catalogue-thumbnails/flash-drive.webp"),
  "flour": require("../../../data/catalogue-thumbnails/flour.webp"),
  "garlic": require("../../../data/catalogue-thumbnails/garlic.webp"),
  "ground-meat": require("../../../data/catalogue-thumbnails/ground-meat.webp"),
  "hard-drive": require("../../../data/catalogue-thumbnails/hard-drive.webp"),
  "hot-dog": require("../../../data/catalogue-thumbnails/hot-dog.webp"),
  "infant-formula": require("../../../data/catalogue-thumbnails/infant-formula.webp"),
  "lemon": require("../../../data/catalogue-thumbnails/lemon.webp"),
  "lentils": require("../../../data/catalogue-thumbnails/lentils.webp"),
  "lutenitsa": require("../../../data/catalogue-thumbnails/lutenitsa.webp"),
  "microphone": require("../../../data/catalogue-thumbnails/microphone.webp"),
  "milk": require("../../../data/catalogue-thumbnails/milk.webp"),
  "mushroom": require("../../../data/catalogue-thumbnails/mushroom.webp"),
  "network-adapter": require("../../../data/catalogue-thumbnails/network-adapter.webp"),
  "network-switch": require("../../../data/catalogue-thumbnails/network-switch.webp"),
  "oil": require("../../../data/catalogue-thumbnails/oil.webp"),
  "olive-oil": require("../../../data/catalogue-thumbnails/olive-oil.webp"),
  "olives": require("../../../data/catalogue-thumbnails/olives.webp"),
  "onion": require("../../../data/catalogue-thumbnails/onion.webp"),
  "orange": require("../../../data/catalogue-thumbnails/orange.webp"),
  "peas-tin": require("../../../data/catalogue-thumbnails/peas-tin.webp"),
  "phone-case": require("../../../data/catalogue-thumbnails/phone-case.webp"),
  "phone-mount": require("../../../data/catalogue-thumbnails/phone-mount.webp"),
  "pork": require("../../../data/catalogue-thumbnails/pork.webp"),
  "potato": require("../../../data/catalogue-thumbnails/potato.webp"),
  "rakia": require("../../../data/catalogue-thumbnails/rakia.webp"),
  "range-extender": require("../../../data/catalogue-thumbnails/range-extender.webp"),
  "rice": require("../../../data/catalogue-thumbnails/rice.webp"),
  "salami": require("../../../data/catalogue-thumbnails/salami.webp"),
  "salt": require("../../../data/catalogue-thumbnails/salt.webp"),
  "sausage": require("../../../data/catalogue-thumbnails/sausage.webp"),
  "shaver": require("../../../data/catalogue-thumbnails/shaver.webp"),
  "sugar": require("../../../data/catalogue-thumbnails/sugar.webp"),
  "tablet": require("../../../data/catalogue-thumbnails/tablet.webp"),
  "tomato-tin": require("../../../data/catalogue-thumbnails/tomato-tin.webp"),
  "vinegar": require("../../../data/catalogue-thumbnails/vinegar.webp"),
  "water": require("../../../data/catalogue-thumbnails/water.webp"),
  "whole-chicken": require("../../../data/catalogue-thumbnails/whole-chicken.webp"),
  "wireless-charger": require("../../../data/catalogue-thumbnails/wireless-charger.webp"),
  "yellow-cheese": require("../../../data/catalogue-thumbnails/yellow-cheese.webp"),
} satisfies Record<string, ImageSourcePropType>;
type ArtCode = keyof typeof art;

const samples: Record<string, ImageSourcePropType> = {
  milk: require("../../assets/beta-illustrations/milk.webp"),
  oil: require("../../assets/beta-illustrations/oil.webp"),
  sugar: require("../../assets/beta-illustrations/sugar.webp"),
  laptop: art.technology,
  washer: art["major-appliances"],
  tv: art["tv-computing"],
  kettle: art.kettle,
  headphones: art.headphones,
  smartphone: art.mobile,
};

export const sampleProducts: Product[] = products.map(row => ({
  id: "demo-" + row.code,
  name: row.name,
  category_code: row.category_code,
  package: row.package,
  is_demo: true,
}));

const groceryArt: ReadonlyArray<readonly [RegExp, ArtCode]> = [
  [/(?<![\p{L}])бисквит[аи](?![\p{L}])/iu, "biscuits"],
  [/^(?:безалкохолна\s+)?(?:бира|пиво)(?=\s|$)/iu, "beer"],
  [/^вино(?=\s|$)/iu, "wine"],
  [/^чай(?=\s|$)/iu, "tea"],
  [/^кафе(?=\s|$)/iu, "coffee"],
  [/^шоколад(?=\s|$)/iu, "chocolate"],
  [/^(?:макарони|спагети|фиде|паста)(?=\s|$)/iu, "pasta"],
  [/^(?:сирене|кашкавал)(?=\s|$)/iu, "cheese"],
  [/^кис(?:ело|\.)?\s+мляко(?=\s|$)/iu, "yogurt"],
  [/^хляб(?=\s|$)/iu, "bakery-breakfast"],
  [/^(?:прясно|козе|овче|краве)\s+мляко(?=\s|$)/iu, "dairy-eggs"],
  [/^(?:слънчогледово\s+)?олио(?=\s|$)/iu, "groceries"],
  [/^(?:сьомга|филе\s+от\s+сьомга)(?=\s|$)/iu, "meat-fish"],
  [/^(?:портокалов\s+сок|сок\s+от\s+портокал)(?=\s|$)/iu, "spices-drinks"],
  [/^(?:био\s+)?банани(?:\s|$)/iu, "banana"],
  [/^(?:био\s+)?моркови(?:\s|$)/iu, "carrot"],
  [/^(?:био\s+)?(?:(?:чери|розови)\s+)?домат(?:и)?(?:\s|$)/iu, "tomato"],
];

const technologyArt: ReadonlyArray<readonly [RegExp, ArtCode]> = [
  [/^(?:електрическа\s+|ел\.\s*)?кана(?=\s|$)/iu, "kettle"],
  [/^кафемашина(?=\s|$)/iu, "coffee-maker"],
  [/^микровълнова(?=\s|$)/iu, "microwave"],
  [/^пасатор(?=\s|$)/iu, "hand-blender"],
  [/^миксер(?=\s|$)/iu, "mixer"],
  [/^блендер(?=\s|$)/iu, "blender"],
  [/^тостер(?=\s|$)/iu, "toaster"],
  [/^сешоар(?=\s|$)/iu, "hair-dryer"],
  [/^хладилник(?=\s|$)/iu, "fridge"],
  [/^климатик(?=\s|$)/iu, "air-conditioner"],
  [/^пералня(?=\s|$)/iu, "major-appliances"],
  [/^сушилня(?=\s|$)/iu, "tumble-dryer"],
  [/^(?:(?:безжичен|смарт)\s+)?звънец(?=\s|$)/iu, "doorbell"],
  [/^(?:разпенител\s+за\s+мляко)(?=\s|$)/iu, "milk-frother"],
  [/^телевизор(?=\s|$)/iu, "tv-computing"],
  [/^монитор(?=\s|$)/iu, "monitor"],
  [/^лаптоп(?=\s|$)/iu, "technology"],
  [/^настолен компютър(?=\s|$)/iu, "desktop"],
  [/^(?:(?:мастиленоструен|лазерен)\s+)?принтер(?=\s|$)/iu, "printer"],
  [/^(?:рутер|\S+\s+\S+\s+(?:wi-fi\s+)?router)(?=\s|$)/iu, "router"],
  [/^(?:смарт\s+контакт|smart\s+контакт)(?=\s|$)/iu, "smart-plug"],
  [/^смарт\s*часовник(?=\s|$)/iu, "watch"],
  [/^външна батерия(?=\s|$)/iu, "power-bank"],
  [/^кабел(?=\s|$)/iu, "cable"],
  [/^слушалки(?=\s|$)/iu, "headphones"],
  [/^(?:смартфон|мобилен телефон)(?=\s|$)/iu, "mobile"],
];

const galaxyA17 = require("../../assets/technology/galaxy-a17.webp");
const lemon = art.lemon;
const catalogueArtwork: Readonly<Record<string, Readonly<Record<string, string>>>> = artworkBySku;
const representativePhotos = new Set<ArtCode>([
  "air-fryer", "apple", "baby-puree", "banitsa", "beans-tin", "beef",
  "bread", "butter", "cabbage", "car-charger", "chicken", "chicken-breast",
  "cleaning-kit", "cottage-cheese", "croissant", "cucumber", "dry-beans", "e-reader",
  "eggs", "filo-pastry", "fish", "fitness-band", "flash-drive", "flour",
  "garlic", "ground-meat", "hard-drive", "hot-dog", "infant-formula", "lemon",
  "lentils", "lutenitsa", "microphone", "milk", "mushroom", "network-adapter",
  "network-switch", "oil", "olive-oil", "olives", "onion", "orange",
  "peas-tin", "phone-case", "phone-mount", "pork", "potato", "rakia",
  "range-extender", "rice", "salami", "salt", "sausage", "shaver",
  "sugar", "tablet", "tomato-tin", "vinegar", "water", "whole-chicken",
  "wireless-charger", "yellow-cheese",
]);

export function productArtwork(product: Product): { code?: ArtCode; source: ImageSourcePropType; symbolic: boolean } {
  const sample = product.is_demo ? samples[product.id.slice(5)] : undefined;
  const tech = product.category_code === "technology";
  if (sample) return { source: sample, symbolic: tech };

  const name = product.name.trim();
  if (tech && product.source_product_code === "43832" && /\bGALAXY A17\b/i.test(name)) {
    return { source: galaxyA17, symbolic: false };
  }
  if (!tech && product.group_code === "produce" && /^(?:био\s+)?лимони(?:\s|$)/iu.test(name)) {
    return { code: "lemon", source: lemon, symbolic: false };
  }
  const sku = product.source_product_code;
  const mapped = sku && catalogueArtwork[product.category_code]?.[sku];
  if (mapped && Object.hasOwn(art, mapped)) {
    const code = mapped as ArtCode;
    return { code, source: art[code], symbolic: !representativePhotos.has(code) && code !== "banana" && code !== "carrot" };
  }
  const rules = tech ? technologyArt : groceryArt;
  const code = rules.find(([pattern]) => pattern.test(name))?.[1] ?? "unclassified";
  return { code, source: art[code], symbolic: code !== "banana" && code !== "carrot" };
}
