// Entry point for the dec5-world-news image.
// Copies the pre-rendered entry.png that ships in this repository
// into the output directory make.fun grades (MAKEFUN_OUTPUT_DIR,
// defaulting to /output). No network, no randomness: every run
// writes the same bytes.

import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

if (!existsSync(source)) {
  throw new Error(`entry.png not found next to main.ts (${source})`);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
console.log(`copied entry.png to ${join(outDir, "entry.png")}`);
