import { cpSync, existsSync, mkdirSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";

const distDir = resolve("dist");
if (!existsSync(distDir)) {
  console.error("Error: dist/ does not exist. Run astro build first.");
  process.exit(1);
}

const llmsSrc = resolve("llms.txt");
if (existsSync(llmsSrc)) {
  cpSync(llmsSrc, resolve(distDir, "llms.txt"));
}

const wellKnownSrc = resolve(".well-known/okf.json");
if (existsSync(wellKnownSrc)) {
  const wellKnownDst = resolve(distDir, ".well-known");
  mkdirSync(wellKnownDst, { recursive: true });
  cpSync(wellKnownSrc, resolve(wellKnownDst, "okf.json"));
}

const dataSrc = resolve("data");
if (existsSync(dataSrc)) {
  cpSync(dataSrc, resolve(distDir, "data"), { recursive: true });
}

writeFileSync(resolve(distDir, ".nojekyll"), "");
console.log("Copied llms.txt, .well-known/okf.json, data/, and created dist/.nojekyll");
