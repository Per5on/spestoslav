import { useEffect, useState } from "react";
import { Image, View } from "react-native";
import { Text } from "../ui";
import { merchantInk } from "./merchantColors";
import { cachedThumbnail } from "./thumbnailCache";

function initials(name: string) {
  const words = name.trim().split(/\s+/).filter(Boolean);
  if (words.length > 1) return words.slice(0, 2).map(word => [...word][0]).join("").toLocaleUpperCase();
  return [...(words[0] ?? "?")].slice(0, 3).join("").toLocaleUpperCase();
}

export function BrandMark({ name, code, uri, size = 48 }: {
  name: string;
  code: string;
  uri?: string;
  size?: number;
}) {
  const [resolved, setResolved] = useState<{ uri: string; path: string }>();
  const [loadedUri, setLoadedUri] = useState<string>();
  useEffect(() => {
    let active = true;
    setLoadedUri(undefined);
    setResolved(undefined);
    if (!uri) return () => { active = false; };
    void (cachedThumbnail(uri) ?? Promise.resolve(uri)).then(
      path => { if (active) setResolved({ uri, path }); },
      () => { if (active) setResolved({ uri, path: uri }); },
    );
    return () => { active = false; };
  }, [uri]);
  const image = resolved && resolved.uri === uri ? resolved.path : undefined;
  const loaded = Boolean(uri && loadedUri === uri);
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
      {!!image && (
        <Image
          source={{ uri: image }}
          resizeMode="contain"
          accessibilityLabel={name}
          onLoad={() => setLoadedUri(uri)}
          onError={() => setLoadedUri(undefined)}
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
