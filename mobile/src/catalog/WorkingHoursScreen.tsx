import { useCallback, useEffect, useState } from "react";
import AsyncStorage from "@react-native-async-storage/async-storage";
import { ActivityIndicator, Linking, View } from "react-native";
import { api } from "../api";
import { Button } from "../Action";
import { Pressable, Text, useUI } from "../ui";

type Hours = {
  weekday: number;
  is_closed: boolean;
  opens_at: string | null;
  closes_at: string | null;
};
type Exception = {
  date: string;
  label: string;
  is_closed: boolean;
  opens_at: string | null;
  closes_at: string | null;
  source_url: string;
};
type Branch = {
  id: string;
  retailer_name: string;
  category_code: string;
  locality_name: string;
  branch_name: string | null;
  address: string;
  status: "VERIFIED" | "STALE" | "UNAVAILABLE" | "NOT_PUBLISHED";
  checked_at: string | null;
  source_url: string | null;
  weekly: Hours[];
  exceptions: Exception[];
};
type Response = { branches: Branch[] };

const HOURS_CACHE_PREFIX = "spestovnik-working-hours-v1:";
const HOURS_CACHE_MAX_AGE_MS = 30 * 24 * 60 * 60 * 1000;
type HoursCache = { savedAt: number; branches: Branch[] };

const weekdays = [
  "workingHoursMonday", "workingHoursTuesday", "workingHoursWednesday",
  "workingHoursThursday", "workingHoursFriday", "workingHoursSaturday",
  "workingHoursSunday",
] as const;

export function WorkingHoursScreen({ localityId }: { localityId?: string }) {
  const { t, styles: s, language } = useUI();
  const [branches, setBranches] = useState<Branch[]>([]);
  const [loading, setLoading] = useState(false);
  const [failed, setFailed] = useState(false);
  const load = useCallback((force = false) => {
    setFailed(false);
    if (!localityId) {
      setBranches([]);
      setLoading(false);
      return;
    }
    const controller = new AbortController();
    void (async () => {
      let cached: HoursCache | undefined;
      try {
        const raw = await AsyncStorage.getItem(HOURS_CACHE_PREFIX + localityId);
        if (raw) {
          const candidate = JSON.parse(raw) as HoursCache;
          if (Number.isFinite(candidate.savedAt) && candidate.savedAt <= Date.now() &&
              Array.isArray(candidate.branches)) cached = candidate;
        }
      } catch {
        // A cache read failure must not block the source-backed API read.
      }
      if (controller.signal.aborted) return;
      if (cached) {
        const age = Date.now() - cached.savedAt;
        setBranches(age >= HOURS_CACHE_MAX_AGE_MS
          ? cached.branches.map(branch => ({ ...branch, status: "STALE" as const }))
          : cached.branches);
        setLoading(false);
        if (!force && age < HOURS_CACHE_MAX_AGE_MS) return;
      } else {
        setLoading(true);
      }
      try {
        const result = await api<Response>(
          `/api/v1/working-hours?locality_id=${encodeURIComponent(localityId)}`,
          { signal: controller.signal },
        );
        if (!controller.signal.aborted) {
          setBranches(result.branches);
          void AsyncStorage.setItem(HOURS_CACHE_PREFIX + localityId, JSON.stringify({
            savedAt: Date.now(), branches: result.branches,
          })).catch(() => undefined);
        }
      } catch {
        if (!controller.signal.aborted) setFailed(true);
      } finally {
        if (!controller.signal.aborted) setLoading(false);
      }
    })();
    return () => controller.abort();
  }, [localityId]);

  useEffect(() => load(), [load]);

  const statusLabel = (status: Branch["status"]) => ({
    VERIFIED: t("workingHoursVerified"),
    STALE: t("workingHoursStale"),
    UNAVAILABLE: t("workingHoursUnavailable"),
    NOT_PUBLISHED: t("workingHoursNotPublished"),
  })[status];

  const hoursLabel = (row: Hours | Exception) => row.is_closed
    ? t("workingHoursClosed")
    : row.opens_at && row.closes_at
      ? `${row.opens_at}–${row.closes_at}`
      : t("workingHoursNoSchedule");

  const openSource = (url: string) => {
    void Linking.openURL(url).catch(() => undefined);
  };

  const now = new Date();
  const today = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, "0")}-${String(now.getDate()).padStart(2, "0")}`;

  return (
    <View testID="working-hours-screen" style={{ gap: 11 }}>
      {!localityId && <Text style={s.notice}>{t("workingHoursChooseLocation")}</Text>}
      {localityId && loading && <ActivityIndicator accessibilityRole="progressbar" />}
      {failed && <>
        <Text style={s.notice}>{t("workingHoursUnavailable")}</Text>
        <Button label={t("retry")} onPress={() => { load(true); }} />
      </>}
      {localityId && !loading && !failed && branches.length === 0 &&
        <Text style={s.notice}>{t("noStores")}</Text>}
      {branches.map(branch => (
        <View key={branch.id} style={s.panel} testID="working-hours-branch">
          <Text style={s.productName}>
            {[branch.retailer_name, branch.branch_name].filter(Boolean).join(" · ")}
          </Text>
          <Text style={s.meta}>
            {t(branch.category_code === "groceries" ? "food" : branch.category_code === "technology" ? "technology" : "fuel")} · {branch.locality_name} · {branch.address}
          </Text>
          <Text style={s.notice}>{statusLabel(branch.status)}</Text>
          {branch.checked_at && (
            <Text style={s.meta}>
              {t("workingHoursChecked")}: {new Date(branch.checked_at).toLocaleDateString(language)}
            </Text>
          )}
          {branch.weekly.length > 0 && (
            <View style={{ gap: 4 }}>
              {branch.weekly.map(row => (
                <View key={row.weekday} style={{ flexDirection: "row", justifyContent: "space-between" }}>
                  <Text style={s.meta}>{t(weekdays[row.weekday] ?? "workingHoursMonday")}</Text>
                  <Text style={s.meta}>{hoursLabel(row)}</Text>
                </View>
              ))}
            </View>
          )}
          {branch.exceptions.filter(exception => exception.date >= today).map(exception => (
            <View key={exception.date} style={{ gap: 2 }}>
              <Text style={s.meta}>
                {new Date(`${exception.date}T12:00:00`).toLocaleDateString(language)} · {exception.label}
              </Text>
              <Text style={s.meta}>{hoursLabel(exception)}</Text>
            </View>
          ))}
          {branch.source_url && (
            <Pressable accessibilityRole="link" onPress={() => openSource(branch.source_url!)}>
              <Text style={[s.meta, { textDecorationLine: "underline" }]}>{t("workingHoursSource")}</Text>
            </Pressable>
          )}
        </View>
      ))}
    </View>
  );
}
