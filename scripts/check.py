"""Validate the suite catalog and local documentation links."""
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[1]
cases = json.loads((root / "manifests/cases.json").read_text(encoding="utf-8"))
index = (root / "tests/README.md").read_text(encoding="utf-8")
errors = []
ids = set()
paths = set()
for case in cases:
    key = case["id"]
    path = case["path"]
    if key in ids or not re.fullmatch(r"[a-z0-9-]+\.[a-z0-9-]+", key):
        errors.append(f"Invalid or duplicate ID {key}")
    ids.add(key)
    paths.add(path)
    if path != f"tests/{key.split('.')[0]}/README.md" or not (root / path).is_file():
        errors.append(f"Bad case path {path}")
        continue
    if key not in (root / path).read_text(encoding="utf-8") or f"[{key}]({path[6:]})" not in index:
        errors.append(f"Missing case or index entry for {key}")
actual = {p.relative_to(root).as_posix() for p in root.glob("tests/*/README.md")}
if actual != paths or not cases:
    errors.append(f"Catalog mismatch {actual ^ paths}")
links = 0
for folder in [".", "docs", "tests", "applications", "framework", "references", "scripts", "manifests"]:
    for page in (root / folder).glob("*.md" if folder == "." else "**/*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
            url = urlsplit(link)
            if url.scheme or not url.path:
                continue
            links += 1
            target = (page.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{page.name} broken link {link}")
if errors:
    raise SystemExit("\n".join(errors))
print(f"OK - {len(ids)} cases, {links} local links")
