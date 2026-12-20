import { useCallback, useEffect, useState } from "react";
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
  const load = useCallback(() => {
    if (!localityId) return;
    const controller = new AbortController();
    setLoading(true);
    setFailed(false);
    api<Response>(`/api/v1/working-hours?locality_id=${encodeURIComponent(localityId)}`, {
      signal: controller.signal,
    }).then(result => {
      if (!controller.signal.aborted) setBranches(result.branches);
    }).catch(() => {
      if (!controller.signal.aborted) setFailed(true);
    }).finally(() => {
      if (!controller.signal.aborted) setLoading(false);
    });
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

  return (
    <View testID="working-hours-screen" style={{ gap: 11 }}>
      {!localityId && <Text style={s.notice}>{t("workingHoursChooseLocation")}</Text>}
      {localityId && loading && <ActivityIndicator accessibilityRole="progressbar" />}
      {failed && <>
        <Text style={s.notice}>{t("storesError")}</Text>
        <Button label={t("retry")} onPress={load} />
      </>}
      {localityId && !loading && !failed && branches.length === 0 &&
        <Text style={s.notice}>{t("noStores")}</Text>}
      {branches.map(branch => (
        <View key={branch.id} style={s.panel} testID="working-hours-branch">
          <Text style={s.productName}>
            {[branch.retailer_name, branch.branch_name].filter(Boolean).join(" · ")}
          </Text>
          <Text style={s.meta}>{branch.locality_name} · {branch.address}</Text>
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
          {branch.exceptions.map(exception => (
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
