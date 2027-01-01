import { Linking, View } from "react-native";
import { Pressable, Text, useUI } from "../ui";

type Directory = {
  title: string;
  total: number;
  chains: string;
  url: string;
};

const directories: Directory[] = [
  {
    title: "Храни",
    total: 585,
    chains: "Billa · Lidl · T Market · Kaufland · Фантастико",
    url: "https://bg.uphours.com/supermarketi/",
  },
  {
    title: "Техника",
    total: 96,
    chains: "Техномаркет · Зора",
    url: "https://bg.uphours.com/tehnika/",
  },
  {
    title: "Горива",
    total: 488,
    chains: "Петрол · Shell · OMV · Rompetrol",
    url: "https://bg.uphours.com/benzinostantsii/",
  },
];

export function WorkingHoursScreen() {
  const { t, styles: s } = useUI();

  return (
    <View testID="working-hours-screen" style={{ gap: 11 }}>
      <Text style={s.notice}>
        Работно време на обекти в цялата страна. Данните и адресите се отварят в UpHours.
      </Text>
      {directories.map(directory => (
        <View key={directory.title} style={s.panel} testID="working-hours-category">
          <Text style={s.productName}>{directory.title}</Text>
          <Text style={s.meta}>{directory.chains}</Text>
          <Text style={s.meta}>{directory.total} обекта в UpHours</Text>
          <Pressable
            accessibilityRole="link"
            accessibilityLabel={`${directory.title} – UpHours`}
            onPress={() => void Linking.openURL(directory.url).catch(() => undefined)}
          >
            <Text style={[s.meta, { textDecorationLine: "underline" }]}>
              {t("workingHoursSource")} · UpHours
            </Text>
          </Pressable>
        </View>
      ))}
    </View>
  );
}
