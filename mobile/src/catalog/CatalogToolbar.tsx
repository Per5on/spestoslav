import type { ReactNode } from "react";
import { View } from "react-native";
import { Button } from "../Action";
import { AutoFitLabel, Pressable, useUI } from "../ui";

const fuelRows = [
  ["petrol", "petrol98", "methane"],
  ["diesel", "dieselPlus", "lpg", "ev"],
] as const;
export type FuelChoice = (typeof fuelRows)[number][number];

export function CatalogToolbar({ children, onRefresh, fuel, onFuel }: {
  children: ReactNode;
  onRefresh: () => void;
  fuel?: FuelChoice;
  onFuel: (fuel: FuelChoice) => void;
}) {
  const { t, styles: s } = useUI();
  if (fuel) {
    return (
      <View testID="catalog-toolbar" accessibilityRole="radiogroup"
        style={[s.panel, { padding: 5, gap: 4 }]}>
        {fuelRows.map((row, rowIndex) => (
          <View key={rowIndex} testID={`fuel-row-${rowIndex + 1}`}
            style={{ flexDirection: "row", alignItems: "stretch", gap: 4 }}>
            {row.map(value => {
              const selected = fuel === value;
              return (
                <Pressable key={value} accessibilityRole="radio" accessibilityLabel={t(value)}
                  accessibilityState={{ checked: selected }} aria-checked={selected}
                  onPress={() => onFuel(value)}
                  style={[s.button, {
                    flex: 1, minWidth: 0, minHeight: 38, paddingHorizontal: 3,
                    paddingVertical: 6, borderRadius: 9,
                  }, selected && s.primary]}>
                  <AutoFitLabel label={t(value)} baseSize={12} allowWrap
                    style={{ width: "100%", color: selected ? "#111" : "#19562a", textAlign: "center", fontWeight: "600" }} />
                </Pressable>
              );
            })}
          </View>
        ))}
      </View>
    );
  }

  return (
    <View testID="catalog-toolbar" style={[s.headingRow, { alignItems: "stretch" }]}>
      <View style={{ flex: 1, minWidth: 0 }}>{children}</View>
      <Button compactRefresh label={t("refreshPrices")} onPress={onRefresh} />
    </View>
  );
}
