import { Linking, View } from "react-native";
import { Pressable, Text, useUI } from "../ui";
import { workingHoursChains, workingHoursCheckedAt } from "./workingHoursData";

const weekdays = [
  "workingHoursMonday", "workingHoursTuesday", "workingHoursWednesday",
  "workingHoursThursday", "workingHoursFriday", "workingHoursSaturday",
  "workingHoursSunday",
] as const;

const categories = [
  { code: "groceries", label: "food" },
  { code: "technology", label: "technology" },
  { code: "fuel", label: "fuel" },
] as const;

export function WorkingHoursScreen() {
  const { t, styles: s, language } = useUI();
  const checkedDate = new Date(workingHoursCheckedAt).toLocaleDateString(language);
  const hoursLabel = (row: { is_closed?: boolean; opens_at?: string; closes_at?: string }) =>
    row.is_closed
      ? t("workingHoursClosed")
      : row.opens_at && row.closes_at
        ? `${row.opens_at}–${row.closes_at}`
        : t("workingHoursNoSchedule");

  return (
    <View testID="working-hours-screen" style={{ gap: 11 }}>
      <Text style={s.notice}>{t("workingHoursMonthlyReview")}</Text>
      <Text style={s.meta}>{t("workingHoursChecked")}: {checkedDate}</Text>
      {categories.map(category => {
        const chains = workingHoursChains.filter(chain => chain.category === category.code);
        return (
          <View key={category.code} testID={`working-hours-category-${category.code}`} style={s.panel}>
            <Text accessibilityRole="header" style={s.heading}>{t(category.label)}</Text>
            {chains.length === 0 && (
              <Text style={s.meta}>{t("workingHoursNoVerifiedChains")}</Text>
            )}
            {chains.map(chain => (
              <View key={chain.retailerCode} testID="working-hours-chain" style={{ gap: 6 }}>
                <Text style={s.productName}>{chain.retailerName}</Text>
                <Text style={s.meta}>
                  {chain.status === "VERIFIED" ? t("workingHoursVerified") : t("workingHoursNotPublished")}
                </Text>
                {chain.weekly.length > 0 && (
                  <View style={{ gap: 4 }}>
                    {chain.weekly.map(row => (
                      <View key={row.weekday} style={{ flexDirection: "row", justifyContent: "space-between", gap: 12 }}>
                        <Text style={s.meta}>{t(weekdays[row.weekday] ?? "workingHoursMonday")}</Text>
                        <Text style={s.meta}>{hoursLabel(row)}</Text>
                      </View>
                    ))}
                  </View>
                )}
                <Pressable accessibilityRole="link" onPress={() => {
                  void Linking.openURL(chain.sourceUrl).catch(() => undefined);
                }}>
                  <Text style={[s.meta, { textDecorationLine: "underline" }]}>{t("workingHoursSource")}</Text>
                </Pressable>
              </View>
            ))}
          </View>
        );
      })}
    </View>
  );
}
