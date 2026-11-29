const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const os = require("node:os");
const { execFileSync } = require("node:child_process");
const source = require("../preview.json");
const config = require("../app.config.js");
const base = require("../app.json").expo;
const registry = require("../../docs/references/preview-sequence.json");
const { androidVariant, validLabel } = require("./preview-label.cjs");
assert.match(source.sequence, /^[0-9]{3}$/);
assert.equal(config.name, `Спестовник ${source.label ?? String(Number(source.sequence)).padStart(2,"0")}`);
assert.equal(config.android.versionCode, Number(source.sequence));
assert.equal(androidVariant({ label: "alpha2M" }), "hybrid");
assert.equal(androidVariant({ label: "10.9.1-hybrid" }), "hybrid");
assert.equal(androidVariant({ label: "10.9.1" }), "standard");
assert.equal(androidVariant({ label: "0.6.0-alpha.1", androidVariant: "hybrid" }), "hybrid");
assert.equal(validLabel("0.6.0-beta.1"), true);
assert.equal(validLabel("0.6.0-alpha.0"), false);
assert.equal(validLabel("alpha2M/invalid"), false);
const hybrid = androidVariant(source) === "hybrid";
assert.equal(config.android.package, base.android.package + (hybrid ? ".hybrid" : ""));
assert.equal(config.version, source.version);
assert.equal(require("../package.json").version, source.version);
assert.equal(base.name, undefined);
assert.equal(base.version, undefined);
assert.equal(base.android.versionCode, undefined);
const next = Math.max(Number(source.sequence), ...registry.versions.map(v => Number(v.version) + 1));
assert.equal(registry.next_version, String(next).padStart(3,"0"));
assert.equal(config.android.permissions.includes("android.permission.CAMERA"), true);
assert.equal(config.android.blockedPermissions.includes("android.permission.CAMERA"), false);
assert.equal(config.android.blockedPermissions.includes("android.permission.RECORD_AUDIO"), true);
const [, splash] = config.plugins.find(plugin => Array.isArray(plugin) && plugin[0] === "expo-splash-screen");
assert(fs.existsSync(path.resolve(__dirname, "..", splash.image)));
if (source.androidVariant === "hybrid") {
  const scratch = fs.mkdtempSync(path.join(os.tmpdir(), "preview-metadata-"));
  try {
    for (const abi of ["arm64-v8a", "armeabi-v7a"]) {
      const output = path.join(scratch, abi);
      const env = { ...process.env, GITHUB_REF_NAME: "candidate", PREVIEW_ABI: abi, GITHUB_ENV: output, GITHUB_OUTPUT: output };
      execFileSync(process.execPath, [path.join(__dirname, "read-preview.cjs")], { env });
      const lines = fs.readFileSync(output, "utf8").trim().split("\n");
      assert(lines.includes('abis=["arm64-v8a","armeabi-v7a"]'));
      assert(lines.includes(`PREVIEW_ARTIFACT=spestovnik-${source.label}-${abi}`));
    }
  } finally {
    fs.rmSync(scratch, { recursive: true });
  }
}
console.log("Preview metadata checks passed: one source for app label/versionCode/workflow, generated next-number registry and camera-only permission.");
