#!/usr/bin/env python3
"""JSON Cleanup Sprint entry writer.

The judge reads one text: the source of a Node.js program that cleans a
JSON array (first record per id, ascending numeric id, every field
preserved). This wrapper ships that program verbatim to
$MF_OUTPUT_DIR/entry.txt, the file the scorer and judge weigh.
"""

import os

OUT_DIR = os.environ.get("MF_OUTPUT_DIR", "/output")

SOLUTION = """// json-clean.js - keep the first record per id, sort by numeric id.
// Reads a JSON array of objects from stdin, writes the cleaned array
// to stdout with every field preserved.

async function main() {
  const chunks = [];
  for await (const chunk of process.stdin) chunks.push(chunk);
  const records = JSON.parse(Buffer.concat(chunks).toString("utf8"));

  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }

  const cleaned = [...firstById.values()];
  cleaned.sort((a, b) => a.id - b.id); // numeric: -2 before 10, safe-integer exact
  process.stdout.write(JSON.stringify(cleaned));
}

main().catch(() => process.exit(1)); // a failed read exits quietly: stdout stays pure JSON
"""


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SOLUTION)


if __name__ == "__main__":
    main()
