const fs = require("node:fs");
const ts = require("typescript");

// Run each fixture in a fresh module so mocks cannot leak between tests.
module.exports = function loadTS(path, dependencies = {}, options = {}) {
  const { outputText } = ts.transpileModule(fs.readFileSync(path, "utf8"), {
    compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2020, ...options.compiler },
  });
  const mod = { exports: {} };
  const resolve = typeof dependencies === "function" ? dependencies :
    name => Object.hasOwn(dependencies, name) ? dependencies[name] : require(name);
  const globals = options.globals ?? {};
  new Function("exports", "require", "module", ...Object.keys(globals), outputText)(
    mod.exports, resolve, mod, ...Object.values(globals),
  );
  return mod.exports;
};
