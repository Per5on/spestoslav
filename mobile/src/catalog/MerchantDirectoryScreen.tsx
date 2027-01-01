import { missingMiniBranches } from "./minimart";
import directorySnapshot from "../../assets/catalogue/merchant-directory.json";
import { useEffect, useState } from "react";
import { ActivityIndicator, View } from "react-native";
import { api, SIMULATION_MODE } from "../api";
import { Button } from "../Action";
import { Text, useUI } from "../ui";
import type { Store } from "./model";

type Branch = Omit<Store, "branch_name"> & {
  category_code: string;
  locality_id: string | null;
  locality_name: string;
  municipality: string | null;
  region: string | null;
  branch_name: string | null;
  locality_match_scope?: string;
  source?: string;
};
type RetailerOption = { code: string; name: string; category_code: string };
type Page = {
  branches: Branch[];
  retailers: RetailerOption[];
  next_offset: number | null;
};
type DirectoryRequest = {
  offset: number;
  category: string;
  retailer: string;
};
const categoryLabels = { groceries: "food", technology: "technology", fuel: "fuel" } as const;
const categoryOptions = ["groceries", "technology", "fuel"] as const;

function normalizedCategory(code: string) {
  return code === "FOOD" ? "groceries" : code;
}

export function MerchantDirectoryScreen() {
  const { t, styles: s, color } = useUI();
  const [page, setPage] = useState<Page>({ branches: [], retailers: [], next_offset: null });
  const [request, setRequest] = useState<DirectoryRequest>({
    offset: 0, category: "", retailer: "",
  });
  const [loading, setLoading] = useState(true);
  const [failed, setFailed] = useState(false);
  const [snapshot, setSnapshot] = useState(false);

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setFailed(false);
    const params = new URLSearchParams({ offset: String(request.offset) });
    if (request.category) params.set("category_code", request.category);
    if (request.retailer) params.set("retailer_code", request.retailer);
    api<Page>(`/api/v1/merchant-directory?${params.toString()}`, { signal: controller.signal })
      .then(result => {
        if (controller.signal.aborted) return;
        setSnapshot(false);
        setPage(previous => ({
          branches: request.offset === 0 ? result.branches :
            [...new Map([...previous.branches, ...result.branches].map(branch => [branch.id, branch])).values()],
          retailers: result.retailers,
          next_offset: result.next_offset,
        }));
      })
      .catch(() => {
        if (controller.signal.aborted) return;
        if (request.offset === 0) {
          setPage({
            branches: directorySnapshot.branches,
            retailers: [],
            next_offset: null,
          });
          setSnapshot(true);
        } else {
          setFailed(true);
        }
      })
      .finally(() => { if (!controller.signal.aborted) setLoading(false); });
    return () => controller.abort();
  }, [request]);

  const retailerOptions: RetailerOption[] = snapshot
    ? Array.from(new Map(page.branches
      .filter(branch => !request.category || normalizedCategory(branch.category_code) === request.category)
      .map(branch => [branch.retailer_name, {
        code: branch.retailer_name,
        name: branch.retailer_name,
        category_code: normalizedCategory(branch.category_code),
      }])).values())
    : page.retailers;
  const visibleBranches = snapshot
    ? page.branches.filter(branch =>
      (!request.category || normalizedCategory(branch.category_code) === request.category) &&
      (!request.retailer || branch.retailer_name === request.retailer))
    : page.branches;
  const additions = !SIMULATION_MODE && !loading && page.next_offset === null &&
    !request.category && !request.retailer
    ? missingMiniBranches(visibleBranches) : [];

  const categories = new Map<string, Map<string, Branch[]>>();
  for (const branch of [...visibleBranches, ...additions]) {
    const category = normalizedCategory(branch.category_code);
    const localities = categories.get(category) ?? new Map<string, Branch[]>();
    const key = snapshot || !branch.locality_id
      ? [branch.locality_name, branch.municipality, branch.region].join("|")
      : branch.locality_id;
    const branches = localities.get(key) ?? [];
    branches.push(branch);
    localities.set(key, branches);
    categories.set(category, localities);
  }

  return (
    <View testID="merchant-directory" style={{ gap: 11 }}>
      <View style={{ flexDirection: "row", flexWrap: "wrap", gap: 6 }}>
        <Button
          compact
          primary={!request.category}
          label={t("directoryAll")}
          onPress={() => setRequest({ offset: 0, category: "", retailer: "" })}
        />
        {categoryOptions.map(category => (
          <Button
            key={category}
            compact
            primary={request.category === category}
            label={t(categoryLabels[category])}
            onPress={() => setRequest({ offset: 0, category, retailer: "" })}
          />
        ))}
      </View>
      <View style={{ flexDirection: "row", flexWrap: "wrap", gap: 6 }}>
        <Button
          compact
          primary={!request.retailer}
          label={t("directoryAllRetailers")}
          onPress={() => setRequest({ ...request, offset: 0, retailer: "" })}
        />
        {retailerOptions.map(retailer => (
          <Button
            key={retailer.code}
            compact
            primary={request.retailer === retailer.code}
            label={retailer.name}
            onPress={() => setRequest({ ...request, offset: 0, retailer: retailer.code })}
          />
        ))}
      </View>
      <Button
        label={t("refresh")}
        disabled={loading}
        onPress={() => setRequest({ ...request, offset: 0 })}
      />
      {loading && <ActivityIndicator accessibilityRole="progressbar" color={color("#19562a")} />}
      {snapshot && <Text accessibilityLiveRegion="polite" style={s.notice}>
        {t("directorySnapshot")} {directorySnapshot.checked_through}
      </Text>}
      {failed && <>
        <Text accessibilityLiveRegion="polite" style={s.notice}>{t("storesError")}</Text>
        <Button label={t("retry")} onPress={() => setRequest({ ...request })} />
      </>}
      {!loading && !failed && !visibleBranches.length && <Text style={s.notice}>{t("noStores")}</Text>}
      {Array.from(categories).sort(([a], [b]) => {
        const order = ["groceries", "technology", "fuel"];
        return (order.includes(a) ? order.indexOf(a) : order.length) -
          (order.includes(b) ? order.indexOf(b) : order.length);
      }).map(([category, localities]) => (
        <View key={category} style={s.panel}>
          <Text accessibilityRole="header" style={s.heading}>
            {Object.hasOwn(categoryLabels, category) ? t(categoryLabels[category as keyof typeof categoryLabels]) : category}
          </Text>
          {Array.from(localities, ([id, branches]) => (
            <View key={id} style={{ gap: 5 }}>
              <Text accessibilityRole="header" style={s.productName}>{branches[0].locality_name}</Text>
              {branches[0].region && <Text style={s.meta}>{[branches[0].municipality, branches[0].region].filter(Boolean).join(" · ")}</Text>}
              {branches.map(branch => (
                <View key={branch.id} style={{ gap: 2 }}>
                  <Text style={s.meta}>
                    {[branch.retailer_name, branch.branch_name, branch.address].filter(Boolean).join(" · ")}
                  </Text>
                  {branch.source === "THIRD_PARTY_DIRECTORY" &&
                    <Text style={s.meta}>{t("directoryThirdParty")}</Text>}
                </View>
              ))}
            </View>
          ))}
        </View>
      ))}
      {page.next_offset !== null && !failed &&
        <Button label={t("showMore")} disabled={loading} onPress={() => {
          if (page.next_offset !== null) setRequest({ ...request, offset: page.next_offset });
        }} />}
    </View>
  );
}
