const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const os = require("node:os");
const path = require("node:path");
const ts = require("typescript");

async function test() {
  const root = await fs.mkdtemp(path.join(os.tmpdir(), "guest-receipts-"));
  const fileSystem = {
    documentDirectory: root + "/",
    getInfoAsync: async file => ({ exists: await fs.stat(file).then(() => true, () => false) }),
    readDirectoryAsync: fs.readdir,
    makeDirectoryAsync: folder => fs.mkdir(folder, { recursive: true }),
    copyAsync: ({ from, to }) => fs.copyFile(from, to),
    moveAsync: ({ from, to }) => fs.rename(from, to),
    deleteAsync: file => fs.rm(file, { recursive: true, force: true }),
  };
  const source = await fs.readFile("src/workflows/localReceipts.ts", "utf8");
  function reopen() {
    const api = {};
    const load = new Function("exports", "require", ts.transpile(source, { module: ts.ModuleKind.CommonJS }));
    load(api, name => {
      assert.equal(name, "expo-file-system/legacy");
      return fileSystem;
    });
    return api;
  }
  try {
    const photos = reopen();
    assert.deepEqual(await photos.savedReceipts(), []);
    const original = path.join(root, "camera.jpg");
    await fs.writeFile(original, "photo");
    const first = await photos.saveReceipt(original);
    const second = await photos.saveReceipt(original);
    assert.deepEqual(new Set(await reopen().savedReceipts()), new Set([first, second]));
    assert.equal(await fs.readFile(first, "utf8"), "photo");
    await fileSystem.deleteAsync(first);
    fileSystem.moveAsync = async () => { throw new Error("storage full"); };
    await assert.rejects(photos.saveReceipt(original), /storage full/);
    assert.deepEqual(await reopen().savedReceipts(), [second]);
    await photos.clearSavedReceipts();
    assert.deepEqual(await reopen().savedReceipts(), []);
    assert.equal(await fs.readFile(original, "utf8"), "photo");
  } finally {
    await fs.rm(root, { recursive: true, force: true });
  }
}
test().then(() => console.log("Guest receipt persistence, deletion, failure and reset checks passed."));
