// Text colors for the comparison's light and dark card backgrounds.
const colors = [
  ["#174d95", "#90bbff"], // blue
  ["#ae233d", "#ffa2b4"], // red
  ["#17623c", "#83dfb1"], // green
  ["#715700", "#f6d369"], // yellow
  ["#984014", "#ffae74"], // orange
  ["#69408b", "#dcb2ff"], // purple
  ["#0a606c", "#81d9e5"], // teal
  ["#933464", "#f9a9d4"], // pink
  ["#394749", "#a9d4d4"], // slate
  ["#77373b", "#f1a5a6"], // burgundy
  ["#4d601f", "#c1dc84"], // olive
  ["#673f2a", "#ecbc9b"], // brown
  ["#373e91", "#b1b6ff"], // indigo
  ["#475878", "#b0c8ef"], // steel
  ["#774e03", "#eac171"], // amber
] as const;

const merchantColors: Record<string, number> = {
  lidl: 0, kaufland: 1, billa: 3, cba: 12, fantastico: 4, metro: 6, t_market: 9,
  promarket: 10, moyat_magazin: 14, burlex: 5, klasiko: 11, hit_max: 13,
  abc_market: 7, mini_mart: 8, bulmag: 2,
  techmart: 4, ardes: 5, technopolis: 1, technomarket: 0, zora: 3,
  jar_computers: 2, plasico: 7, plesio: 6, vali: 12,
};

export function merchantInk(code: string, dark: boolean) {
  const key = code.toLowerCase();
  let index = Object.hasOwn(merchantColors, key) ? merchantColors[key] : undefined;
  if (index === undefined) {
    let hash = 2166136261;
    for (let i = 0; i < key.length; i++) hash = Math.imul(hash ^ key.charCodeAt(i), 16777619) >>> 0;
    index = hash % colors.length;
  }
  return colors[index][dark ? 1 : 0];
}
