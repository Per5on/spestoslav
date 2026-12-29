// Derive build metadata from the single version/build source of truth.
const fs = require("node:fs");
const { androidVariant } = require("./preview-label.cjs");
const preview = require("../preview.json");
if (!Number.isSafeInteger(preview.build) || preview.build < 1)
  throw new Error("Invalid Android build number");
if (!/^\\d+\\.\\d+\\.\\d+$/.test(preview.version))
  throw new Error("Invalid app version");
const abi = process.env.PREVIEW_ABI ?? "universal";
if (!["universal", "arm64-v8a", "armeabi-v7a"].includes(abi))
  throw new Error("Invalid preview ABI");
const variant = androidVariant(preview);
const abis = variant === "hybrid"
  ? ["arm64-v8a", "armeabi-v7a"]
  : variant === "arm64-only"
    ? ["arm64-v8a"]
    : ["universal"];
const artifact = "Spestovnik-" + preview.version + "-build" + preview.build
  + (abi === "universal" ? "" : "-" + abi);
for (const [variable, value] of [
  ["GITHUB_ENV", "PREVIEW_BUILD=" + preview.build + "\\nPREVIEW_ARTIFACT=" + artifact + "\\n"],
  ["GITHUB_OUTPUT", "abis=" + JSON.stringify(abis) + "\\n"],
]) {
  if (process.env[variable]) fs.appendFileSync(process.env[variable], value);
}
console.log("Spestovnik " + preview.version + " (build " + preview.build + ", " + variant + ")");
