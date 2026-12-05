// GitHub environment/outputs come from validated metadata, never a handwritten label.
const fs = require("node:fs");
const { validLabel, androidVariant, prerelease } = require("./preview-label.cjs");
const preview = require("../preview.json");
const { sequence, label = sequence } = preview;
if (!/^[0-9]{3}$/.test(sequence) || Number(sequence) < 1)
  throw new Error("Invalid preview sequence");
if (!validLabel(label)) throw new Error("Invalid preview label");
const abi = process.env.PREVIEW_ABI ?? "universal";
if (!["universal", "arm64-v8a", "armeabi-v7a"].includes(abi)) throw new Error("Invalid preview ABI");
const split = preview.androidVariant === undefined
  ? Boolean(process.env.GITHUB_REF_NAME?.endsWith("-hybrid"))
  : androidVariant(preview) === "hybrid";
const abis = split ? ["arm64-v8a", "armeabi-v7a"] : ["universal"];
const prefix = prerelease.test(label) ? "spestovnik" : "spestovnik-preview";
const artifact = `${prefix}-${label}${abi === "universal" ? "" : `-${abi}`}`;
for (const [variable, value] of [["GITHUB_ENV", `PREVIEW_SEQUENCE=${label}\nPREVIEW_ARTIFACT=${artifact}\n`], ["GITHUB_OUTPUT", `abis=${JSON.stringify(abis)}\n`]]) {
  if (process.env[variable]) fs.appendFileSync(process.env[variable], value);
}
console.log(`Preview ${label}`);
