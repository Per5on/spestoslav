const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const os = require("node:os");
const { execFileSync } = require("node:child_process");
const source = require("../preview.json");
const config = require("../app.config.js");
const base = require("../app.json").expo;
const registry = require("../../docs/references/preview-sequence.json");
const { androidVariant } = require("./preview-label.cjs");
assert.equal(source.build, 26);
assert.equal(source.version, "0.6.0");
assert.equal(config.name, "Спестовник");
assert.equal(config.android.versionCode, source.build);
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
assert.match(String(rejectedAbi.stderr), /ARM64-only build/);
assert.throws(() => androidVariant({ androidVariant: "unknown" }), /Invalid Android variant/);
assert.equal(config.android.package, "bg.spestoslav.alpha");
assert.equal(config.android.allowBackup, false);
assert.equal(config.version, source.version);
assert.equal(require("../package.json").version, source.version);
assert.equal(base.name, undefined);
assert.equal(base.version, undefined);
assert.equal(base.android.versionCode, undefined);
assert.equal(registry.next_version, String(source.build + 1).padStart(3, "0"));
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
    const env = { ...process.env, PREVIEW_ABI: testCase.abi, GITHUB_ENV: output, GITHUB_OUTPUT: output };
    execFileSync(process.execPath, [path.join(__dirname, "read-preview.cjs")], { env });
    const lines = fs.readFileSync(output, "utf8").trim().split("\\n");
    assert(lines.includes(testCase.expectedAbis));
    const artifactAbi = testCase.abi === "universal" ? "" : "-" + testCase.abi;
    assert(lines.includes("PREVIEW_ARTIFACT=Spestovnik-" + source.version + "-build" + source.build + artifactAbi));
  }
} finally {
  fs.rmSync(scratch, { recursive: true });
}
console.log("Preview metadata checks passed: semantic app version, consecutive build number, APK naming, ABI, permissions and splash asset.");
