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
assert.equal(config.name, "Спестовник " + (source.label ?? String(Number(source.sequence)).padStart(3,"0")));
assert.equal(config.android.versionCode, Number(source.sequence));
assert.equal(androidVariant({ label: "alpha2M" }), "hybrid");
assert.equal(androidVariant({ label: "10.9.1-hybrid" }), "hybrid");
assert.equal(androidVariant({ label: "10.9.1" }), "standard");
assert.equal(androidVariant({ label: "0.6.0-alpha.1", androidVariant: "hybrid" }), "hybrid");
assert.equal(androidVariant({ label: "0.6.0-alpha.1", androidVariant: "arm64-only" }), "arm64-only");
assert.equal(androidVariant(source), "arm64-only");
const buildProperties = config.plugins.find(plugin => Array.isArray(plugin) && plugin[0] === "expo-build-properties")[1];
assert.deepEqual(buildProperties.android.buildArchs, ["arm64-v8a"]);
let rejectedAbi;
try {
  execFileSync(process.execPath, ["-e", 'process.env.SPESTOVNIK_DRY_ANDROID_ABI = "armeabi-v7a"; require("./app.config.js")'], { cwd: path.resolve(__dirname, "..") });
} catch (error) {
  rejectedAbi = error;
}
assert(rejectedAbi, "ARM64-only metadata must reject a 32-bit ABI");
assert.equal(rejectedAbi.status, 1);
assert.match(String(rejectedAbi.stderr), /ARM64-only preview/);
assert.throws(() => androidVariant({ label: "0.6.0-alpha.1", androidVariant: "unknown" }), /Invalid Android variant/);
assert.equal(validLabel("0.6.0-beta.1"), true);
assert.equal(validLabel("0.6.0-alpha.0"), false);
assert.equal(validLabel("alpha2M/invalid"), false);
assert.equal(config.android.package, "bg.spestoslav.alpha");
assert.equal(config.android.allowBackup, false);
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
const splash = config.plugins.find(plugin => Array.isArray(plugin) && plugin[0] === "expo-splash-screen")[1];
assert(fs.existsSync(path.resolve(__dirname, "..", splash.image)));
const scratch = fs.mkdtempSync(path.join(os.tmpdir(), "preview-metadata-"));
try {
  const cases = source.androidVariant === "hybrid"
    ? [
        { abi: "arm64-v8a", expectedAbis: 'abis=["arm64-v8a","armeabi-v7a"]' },
        { abi: "armeabi-v7a", expectedAbis: 'abis=["arm64-v8a","armeabi-v7a"]' },
      ]
    : source.androidVariant === "arm64-only"
      ? [{ abi: "arm64-v8a", expectedAbis: 'abis=["arm64-v8a"]' }]
      : [{ abi: "universal", expectedAbis: 'abis=["universal"]' }];
  for (const testCase of cases) {
    const output = path.join(scratch, testCase.abi);
    const env = { ...process.env, GITHUB_REF_NAME: "candidate", PREVIEW_ABI: testCase.abi, GITHUB_ENV: output, GITHUB_OUTPUT: output };
    execFileSync(process.execPath, [path.join(__dirname, "read-preview.cjs")], { env });
    const lines = fs.readFileSync(output, "utf8").trim().split("\n");
    assert(lines.includes(testCase.expectedAbis));
    const artifactAbi = testCase.abi === "universal" ? "" : "-" + testCase.abi;
    assert(lines.includes("PREVIEW_ARTIFACT=spestovnik-" + source.label + artifactAbi));
  }
} finally {
  fs.rmSync(scratch, { recursive: true });
}
console.log("Preview metadata checks passed: explicit Android ABI variants, app label/versionCode, next-number registry and camera-only permission.");
