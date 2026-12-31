import type { ReactNode } from "react";
import { View } from "react-native";
import { AutoFitLabel, Pressable, useUI } from "../ui";
import type { MessageKey } from "../i18n";

const fuelChoices = ["petrol", "petrol98", "diesel", "dieselPlus", "lpg", "cng", "ev"] as const;
export type FuelChoice = (typeof fuelChoices)[number];
const fuelLabels: Record<FuelChoice, MessageKey> = {
  petrol: "petrol", petrol98: "petrol98", diesel: "diesel", dieselPlus: "dieselPlus",
  lpg: "lpg", cng: "cngStation", ev: "evStation",
};

export function CatalogToolbar({ children, fuel, onFuel }: {
  children: ReactNode;
  fuel?: FuelChoice;
  onFuel: (fuel: FuelChoice) => void;
}) {
  const { t, styles: s } = useUI();
  if (fuel) {
    const renderChoice = (value: FuelChoice) => {
      const selected = fuel === value;
      return (
        <Pressable key={value} accessibilityRole="radio" accessibilityLabel={t(fuelLabels[value])}
          accessibilityState={{ checked: selected }} aria-checked={selected}
          onPress={() => onFuel(value)}
          style={[s.button, { flex: 1, minWidth: 0, paddingHorizontal: 3 }, selected && s.primary]}>
          <AutoFitLabel label={t(fuelLabels[value])} baseSize={13} allowWrap
            style={{ width: "100%", color: selected ? "#111" : "#19562a", textAlign: "center", fontWeight: "600" }} />
        </Pressable>
      );
    };
    const rowStyle = { flexDirection: "row" as const, alignItems: "stretch" as const, gap: 4, width: "100%" as const };
    return (
      <View testID="catalog-toolbar" accessibilityRole="radiogroup"
        style={[s.headingRow, { flexDirection: "column", alignItems: "stretch", gap: 4, width: "100%" }]}>
        <View testID="fuel-choice-row-1" style={rowStyle}>
          {fuelChoices.slice(0, 4).map(renderChoice)}
        </View>
        <View testID="fuel-choice-row-2" style={rowStyle}>
          {fuelChoices.slice(4).map(renderChoice)}
        </View>
      </View>
    );
  }

  return (
    <View testID="catalog-toolbar" style={[s.headingRow, { alignItems: "stretch" }]}>
      <View style={{ flex: 1, minWidth: 0 }}>{children}</View>
    </View>
  );
}
