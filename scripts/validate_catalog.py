"""Validate catalog structure, not domain execution."""
import json
import re
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
items = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
ids = [s["id"] for s in items]
assert len(ids) == len(set(ids)) == 100
assert sorted(Counter(s["category"] for s in items).values()) == [10]*10
assert set(ids) == {p.parent.name for p in (root / "skills").glob("*/SKILL.md")}
readme = (root / "README.md").read_text(encoding="utf-8")
for s in items:
    name = s["id"]
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), name
    assert len(name) <= 64
    path = root / s["path"]
    body = path.read_text(encoding="utf-8")
    assert body.startswith("---\n") and f"\nname: {name}\n" in body, name
    assert "\ndescription:" in body and s["path"] in readme, name
    if s["status"] == "draft":
        assert (path.parent / "examples/acceptance.md").is_file(), name
print("PASS: 100 unique skills, 10 categories, matching metadata and catalog links; domain tests not evaluated.")
