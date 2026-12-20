import { useState } from "react";
import { Image, View } from "react-native";
import { Text } from "../ui";
import { merchantInk } from "./merchantColors";

function initials(name: string) {
  const words = name.trim().split(/\\s+/).filter(Boolean);
  if (words.length > 1) return words.slice(0, 2).map(word => [...word][0]).join("").toLocaleUpperCase();
  return [...(words[0] ?? "?")].slice(0, 3).join("").toLocaleUpperCase();
}

export function BrandMark({ name, code, uri, size = 48 }: {
  name: string;
  code: string;
  uri?: string;
  size?: number;
}) {
  const [loaded, setLoaded] = useState(false);
  return (
    <View
      testID="brand-mark"
      accessibilityLabel={name}
      style={{
        width: size,
        height: size,
        flexShrink: 0,
        alignItems: "center",
        justifyContent: "center",
        borderRadius: 10,
        borderWidth: 1,
        borderColor: "#dfe5d8",
        backgroundColor: "#f3f6ef",
        overflow: "hidden",
      }}
    >
      {!loaded && (
        <Text testID="brand-mark-fallback" style={{
          color: merchantInk(code, false),
          fontSize: Math.max(12, Math.round(size * 0.29)),
          fontWeight: "900",
          letterSpacing: 0.2,
        }}>
          {initials(name)}
        </Text>
      )}
      {!!uri && (
        <Image
          source={{ uri }}
          resizeMode="contain"
          accessibilityLabel={name}
          onLoad={() => setLoaded(true)}
          onError={() => setLoaded(false)}
          style={{
            position: "absolute",
            width: size * 0.82,
            height: size * 0.82,
            opacity: loaded ? 1 : 0,
          }}
        />
      )}
    </View>
  );
}
