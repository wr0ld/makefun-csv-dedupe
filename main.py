import os

ENTRY = """// main.mjs - CSV dedupe: header once unchanged, exact duplicate data
// rows dropped, first occurrence and order kept. One read, one pass,
// one write per file; a Set checks each row in O(1).
import {readdirSync,readFileSync,writeFileSync,mkdirSync} from "node:fs";
mkdirSync("/output",{recursive:true});
for (const file of readdirSync("/input")) { // each /input/<id>.in
  if (!file.endsWith(".in")) continue;
  const lines = readFileSync("/input/"+file,"utf8").split("\\n");
  if (lines[lines.length-1]==="") lines.pop(); // single trailing empty line
  const seen = new Set(), out = lines.length ? [lines[0]] : []; // header
  for (let i=1;i<lines.length;i++) {
    const row = lines[i], n = seen.size;
    seen.add(row); // one hash lookup, not has() + add()
    if (seen.size>n) out.push(row); // first time this row appears
  }
  writeFileSync("/output/"+file.slice(0,-3)+".out", // /output/<id>.out
    out.length ? out.join("\\n")+"\\n" : "");
}
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
