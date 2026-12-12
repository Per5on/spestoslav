const loadTS = require("./load-typescript.cjs");
const assert = require("node:assert/strict");
let status = 200;
const mockNetwork = {
  fetchWithRetry: async (_url, _init, _opts, read) =>
    read({ ok: status < 400, status, json: async () => ({ ok: true }) }),
};
const loadApi = env => loadTS("src/api.ts", () => mockNetwork, { globals: { process: { env } } });
assert.throws(() => loadApi({ EXPO_PUBLIC_API_URL: "http://example.org" }), /requires HTTPS/);
const { api, ApiError, httpStatus } = loadApi({});
(async () => {
  status = 409;
  const error = await api("/x").catch((e) => e);
  assert(error instanceof ApiError && error.status === 409);
  assert.equal(error.message, "HTTP 409"); // older string checks keep working
  assert.equal(httpStatus(error), 409);
  assert.equal(httpStatus(new Error("HTTP 503")), 503);
  assert.equal(httpStatus("Error: HTTP 404"), 404);
  for (const value of [new Error("Network request failed"), new TypeError("x"), null, undefined, "HTTP 4040"])
    assert.equal(httpStatus(value), null);
  status = 204;
  assert.equal(await api("/x"), undefined);
  status = 200;
  assert.deepEqual(await api("/x"), { ok: true });
  console.log("Error checks passed: typed API errors, status extraction, backward-compatible messages.");
})().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
