from pathlib import Path
import re
import csv

root = Path.cwd()
pages = set(root.glob("*.md")) | set((root / "ru").glob("*.md"))
assert pages
for page in pages:
    rel = page.relative_to(root)
    ru = rel.parts[0] == "ru"
    twin = root.joinpath(*rel.parts[1:]) if ru else root / "ru" / rel
    assert twin in pages, rel
    links = re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf8"))
    targets = [(page.parent / link.split("#")[0]).resolve()
               for link in links if "://" not in link]
    assert targets and targets[0] == twin, rel
    for target in targets[1:]:
        assert target.is_file() and target.is_relative_to(root), (rel, target)
        assert (target.relative_to(root).parts[0] == "ru") == ru, (rel, target)
inventory = root / "sources.csv"
with inventory.open(encoding="utf-8-sig", newline="") as handle:
    rows = list(csv.DictReader(handle))
assert rows, "source inventory is empty"
assert all(row["sha256"] and row["relative_path"] for row in rows)
print(f"{len(pages)} pages and {len(rows)} inventoried sources checked")
