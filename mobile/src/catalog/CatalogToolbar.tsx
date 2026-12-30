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
    return (
      <View testID="catalog-toolbar" accessibilityRole="radiogroup"
        style={[s.headingRow, { alignItems: "stretch", gap: 4, flexWrap: "wrap" }]}>
        {fuelChoices.map(value => {
          const selected = fuel === value;
          return (
            <Pressable key={value} accessibilityRole="radio" accessibilityLabel={t(fuelLabels[value])}
              accessibilityState={{ checked: selected }} aria-checked={selected}
              onPress={() => onFuel(value)}
              style={[s.button, { flex: 1, minWidth: 46, paddingHorizontal: 3 }, selected && s.primary]}>
              <AutoFitLabel label={t(fuelLabels[value])} baseSize={13} allowWrap
                style={{ width: "100%", color: selected ? "#111" : "#19562a", textAlign: "center", fontWeight: "600" }} />
            </Pressable>
          );
        })}
      </View>
    );
  }

  return (
    <View testID="catalog-toolbar" style={[s.headingRow, { alignItems: "stretch" }]}>
      <View style={{ flex: 1, minWidth: 0 }}>{children}</View>
    </View>
  );
}
