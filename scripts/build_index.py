#!/usr/bin/env python3
"""Validate entries/*.md and generate INDEX.md and index.json."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
import yaml

REQUIRED = ("id", "name", "category", "definition", "knowledge", "skills", "tools_connectors", "standard")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    entries_dir = root / "entries"
    items: list[dict] = []
    errors: list[str] = []

    for md in sorted(entries_dir.rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        if not text.startswith("---\n") or "\n---\n" not in text[4:]:
            errors.append(f"{md.relative_to(root)}: missing YAML frontmatter")
            continue
        meta = yaml.safe_load(text.split("\n---\n", 1)[0][4:]) or {}
        missing = [k for k in REQUIRED if not meta.get(k)]
        if missing:
            errors.append(f"{md.relative_to(root)}: missing fields {missing}")
            continue
        items.append({
            "id": meta["id"],
            "name": meta["name"],
            "category": meta["category"],
            "definition": meta["definition"],
            "file": md.relative_to(root).as_posix(),
        })

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(f"Validated {len(items)} persona dictionary entries.")
    if args.validate:
        return 0

    json_out = json.dumps({"total": len(items), "entries": items}, indent=2) + "\n"
    md_lines = [
        "# Haross Persona Dictionary — Index",
        "",
        f"**{len(items)} agent personas** across **{len({i['category'] for i in items})} categories**.",
        "",
        "| Category | ID | Persona |",
        "|----------|----|---------|",
    ]
    for it in items:
        md_lines.append(f"| {it['category']} | [`{it['id']}`](./{it['file']}) | {it['name']} |")
    md_lines.append("")
    md_out = "\n".join(md_lines)

    idx_json = root / "index.json"
    idx_md = root / "INDEX.md"
    if args.check:
        if not idx_json.exists() or idx_json.read_text(encoding="utf-8") != json_out:
            print("index.json out of date", file=sys.stderr)
            return 1
        if not idx_md.exists() or idx_md.read_text(encoding="utf-8") != md_out:
            print("INDEX.md out of date", file=sys.stderr)
            return 1
        return 0

    idx_json.write_text(json_out, encoding="utf-8")
    idx_md.write_text(md_out, encoding="utf-8")
    print(f"Wrote {idx_json} and {idx_md}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
