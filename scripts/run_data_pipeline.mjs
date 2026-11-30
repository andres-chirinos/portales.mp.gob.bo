import { spawnSync } from "node:child_process";
import { existsSync } from "node:fs";
import { resolve } from "node:path";

const scriptPath = resolve("scripts/build_dashboard_data.py");

function runCmd(cmd, args) {
  return spawnSync(cmd, args, { stdio: "inherit" });
}

if (existsSync("public/dashboard-data/catalog.json") && process.env.SKIP_DATA_BUILD === "1") {
  process.exit(0);
}

const candidates = [
  ["python3", [scriptPath]],
  ["python", [scriptPath]],
  ["uv", ["run", "--no-project", "python", scriptPath]],
];

for (const [cmd, args] of candidates) {
  const probe = spawnSync(cmd, ["--version"], { stdio: "ignore" });
  if (probe.status === 0) {
    const res = runCmd(cmd, args);
    process.exit(res.status ?? 1);
  }
}

console.error("Error: No Python 3 runtime (python3, python, or uv) found to run build_dashboard_data.py.");
process.exit(1);
