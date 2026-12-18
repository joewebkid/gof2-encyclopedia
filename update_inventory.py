from __future__ import annotations
import argparse
import csv
from pathlib import Path

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description="Update selected source inventory rows")
parser.add_argument("--source-id", required=True)
parser.add_argument("--relative-path", required=True)
parser.add_argument("--disposition", required=True)
parser.add_argument("--page", default="")
args = parser.parse_args()
path = root / "sources.csv"
with path.open(encoding="utf-8-sig", newline="") as handle:
    rows = list(csv.DictReader(handle))
    fields = list(rows[0])
matched = [row for row in rows if row["source_id"] == args.source_id and row["relative_path"] == args.relative_path]
if len(matched) != 1:
    raise SystemExit(f"Expected exactly one source row, found {len(matched)}")
matched[0]["disposition"] = args.disposition
if "encyclopedia_page" in fields:
    matched[0]["encyclopedia_page"] = args.page
with path.open("w", encoding="utf-8-sig", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
print(f"Updated {args.source_id}:{args.relative_path}")
