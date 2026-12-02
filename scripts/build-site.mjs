import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

// Keep the existing entry point while using one canonical publisher for all documents.
const root = fileURLToPath(new URL("../", import.meta.url));
const result = spawnSync(process.env.PYTHON || "python3", ["tools/build-site.py"], {
  cwd: root,
  stdio: "inherit",
});
if (result.error) throw result.error;
process.exitCode = result.status ?? 1;
