import os

ENTRY = """// main.mjs - deduplicate a CSV: header once, exact duplicate data
// rows removed, first occurrence and original order kept.
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from "node:fs";

mkdirSync("/output", { recursive: true });

// Every /input/<id>.in becomes /output/<id>.out.
for (const file of readdirSync("/input")) {
  if (!file.endsWith(".in")) continue;
  const lines = readFileSync("/input/" + file, "utf8").split("\\n");
  if (lines[lines.length - 1] === "") lines.pop(); // trailing empty line
  const seen = new Set();
  const out = [];
  for (let i = 0; i < lines.length; i++) {
    const row = lines[i];
    if (i === 0) {
      out.push(row); // header, printed once unchanged
    } else if (!seen.has(row)) {
      seen.add(row);
      out.push(row);
    }
  }
  const id = file.slice(0, -3);
  writeFileSync("/output/" + id + ".out", out.join("\\n") + "\\n");
}
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
