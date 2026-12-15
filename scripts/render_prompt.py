#!/usr/bin/env python3
"""Combine a Universal Behavioral Kernel tier with a persona entry into a ready-to-paste prompt."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def strip_frontmatter_and_header(text: str) -> str:
    if text.startswith("---\n") and "\n---\n" in text[4:]:
        _, body = text[4:].split("\n---\n", 1)
    else:
        body = text
    marker = "\n## Role\n"
    idx = body.find(marker)
    if idx != -1:
        return body[idx + 1 :].strip()
    return body.strip()


def find_persona(entries_dir: Path, slug: str) -> Path | None:
    matches = list(entries_dir.rglob(f"{slug}.md"))
    return matches[0] if matches else None


def main() -> int:
    parser = argparse.ArgumentParser(description="Render a ready-to-paste AI system prompt.")
    parser.add_argument("--persona", help="Persona slug (e.g. systems-reliability-engineer)")
    parser.add_argument("--tier", choices=("core", "balanced", "complete"), default="balanced", help="Kernel tier")
    parser.add_argument("--list", action="store_true", help="List available persona slugs")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    entries_dir = root / "entries"

    if args.list:
        for p in sorted(entries_dir.rglob("*.md")):
            print(f"{p.stem:32s} ({p.parent.name})")
        return 0

    if not args.persona:
        parser.error("--persona is required unless --list is used")

    kernel_path = root / "kernel" / f"{args.tier}.md"
    persona_path = find_persona(entries_dir, args.persona)
    if not persona_path:
        print(f"ERROR: Persona not found: {args.persona}", file=sys.stderr)
        return 1

    kernel_text = kernel_path.read_text(encoding="utf-8").strip()
    persona_text = strip_frontmatter_and_header(persona_path.read_text(encoding="utf-8"))
    print(f"{kernel_text}\n\n---\n\n{persona_text}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
