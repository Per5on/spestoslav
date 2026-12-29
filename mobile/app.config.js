const base = require("./app.json").expo;
const preview = require("./preview.json");
const { androidVariant } = require("./scripts/preview-label.cjs");
if (!Number.isSafeInteger(preview.build) || preview.build < 1)
  throw new Error("Invalid Android build number");
if (!/^\\d+\\.\\d+\\.\\d+$/.test(preview.version))
  throw new Error("App version must use MAJOR.MINOR.PATCH");
const selectedAndroidVariant = androidVariant(preview);
// Local dry builds can vary one packaging setting at a time.
const dryAbi = process.env.SPESTOVNIK_DRY_ANDROID_ABI;
const dryShrink = process.env.SPESTOVNIK_DRY_ANDROID_SHRINK === "1";
if (dryAbi && !["arm64-v8a", "armeabi-v7a"].includes(dryAbi))
  throw new Error("Unsupported dry-test Android ABI");
if (selectedAndroidVariant === "arm64-only" && dryAbi === "armeabi-v7a")
  throw new Error("ARM64-only build cannot build a 32-bit ABI");

module.exports = {
  ...base,
  name: "Спестовник",
  version: preview.version,
  android: {
    ...base.android,
    package: base.android.package,
    versionCode: preview.build,
  },
  plugins: base.plugins.map(plugin => {
    if (!Array.isArray(plugin) || plugin[0] !== "expo-build-properties") return plugin;
    return [plugin[0], {
      ...plugin[1],
      android: {
        ...plugin[1].android,
        buildArchs: ["arm64-v8a"],
        ...(dryShrink ? {
          enableMinifyInReleaseBuilds: true,
          enableShrinkResourcesInReleaseBuilds: true,
        } : {}),
      },
    }];
  }),
};
