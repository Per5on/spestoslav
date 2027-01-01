// Keep the locked Expo 54 toolchain compatible with patched image-size.
// Also backport the deepmerge prototype-key fix until upstream publishes it.
const fs = require("node:fs");
const path = require("node:path");
const base = path.resolve(__dirname, "..", "node_modules");
function patch(file, before, after) {
  const target = path.join(base, file);
  const source = fs.readFileSync(target, "utf8");
  if (source.includes(after)) return;
  if (!source.includes(before))
    throw Error(`Dependency changed; review patch: ${file}`);
  fs.writeFileSync(target, source.replace(before, after));
}
patch(
  "metro/src/Assets.js",
  `  const isImageInput = assetInfo.files[0].includes(".zip/")
    ? _fs.default.readFileSync(assetInfo.files[0])
    : assetInfo.files[0];
  const dimensions = isImage ? (0, _imageSize.default)(isImageInput) : null;`,
  `  const dimensions = isImage
    ? (0, _imageSize.default)(_fs.default.readFileSync(assetInfo.files[0]))
    : null;`,
);
for (const file of [
  "deepmerge/index.js",
  "deepmerge/dist/cjs.js",
  "deepmerge/dist/umd.js",
]) {
  patch(
    file,
    "return Object.keys(target).concat(getEnumerableOwnPropertySymbols(target))",
    "return Object.keys(target).concat(getEnumerableOwnPropertySymbols(target)).filter(function(key) { return key !== '__proto__' && key !== 'constructor' && key !== 'prototype' })",
  );
}


/*
 * Expo CLI 54's npm helper still pipes a Node stream into tar.extract(),
 * the tar 7 interface. The repository pins tar 8 for security, whose
 * extract() consumes an input stream and returns a Promise. Bridge only
 * Expo CLI's legacy call shape; keep tar 8's extraction implementation.
 */
function patchExpoCliTarApi() {
  const file = "expo/node_modules/@expo/cli/build/src/utils/npm.js";
  const target = path.join(base, file);
  const source = fs.readFileSync(target, "utf8");
  const marker = "SPESTOVNIK_TAR8_COMPAT";
  if (source.includes(marker)) return;

  const lazyCall = source.match(/\\(0,\\s*([A-Za-z_$][\\w$]*)\\(\\)\\)\\.extract/);
  const directCall = source.match(/\\(0,\\s*([A-Za-z_$][\\w$]*)\\.extract\\)|([A-Za-z_$][\\w$]*)\\.extract/);
  const tarLoader = lazyCall ? lazyCall[1] : (directCall && (directCall[1] || directCall[2]));
  if (!tarLoader) throw Error(`Expo CLI tar extraction call changed; review compatibility patch: ${file}`);
  const tarExpression = lazyCall ? `${tarLoader}()` : tarLoader;
  const callPattern = lazyCall
    ? new RegExp("\\\\(0,\\\\s*" + tarLoader + "\\\\(\\\\)\\\\)\\\\.extract")
    : new RegExp("(?:\\\\(0,\\\\s*" + tarLoader + "\\\\.extract\\\\)|" + tarLoader + "\\\\.extract)");
  const callPatchedSource = source.replace(callPattern, "tarExtractCompat");
  if (callPatchedSource === source) {
    throw Error(`Expo CLI extraction call could not be replaced: ${file}`);
  }
  const compatibility = `
/* ${marker}: bridge Expo CLI's v7 stream pipeline to tar v8. */
function tarExtractCompat(options, files) {
  const tarApi = ${tarExpression};
  const originalExtract = tarApi.extract;
  if (typeof originalExtract !== "function") {
    throw new Error("Expected tar 8 extract() export for Expo CLI compatibility");
  }
  const { PassThrough, Writable } = require("node:stream");
  if (!options || options.input || options.file) {
    return originalExtract.call(tarApi, options, files);
  }
  const input = new PassThrough();
  const extraction = originalExtract.call(
    tarApi,
    { ...options, input, onEntry: options.onEntry || options.onentry },
    files && files.length ? files : undefined,
  );
  const output = new Writable({
    write(chunk, encoding, callback) {
      if (input.write(chunk, encoding)) callback();
      else input.once("drain", callback);
    },
    final(callback) {
      input.end();
      extraction.then(() => callback(), callback);
    },
    destroy(error, callback) {
      input.destroy(error || undefined);
      callback(error);
    },
  });
  extraction.catch((error) => output.destroy(error));
  return output;
}
`;
  fs.writeFileSync(target, callPatchedSource + "\\n" + compatibility);
}

patchExpoCliTarApi();
console.log("Applied reviewed Metro, deepmerge, and Expo/tar 8 compatibility patches.");
