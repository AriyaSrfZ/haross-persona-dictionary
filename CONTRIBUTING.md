# Contributing to Haross Persona Dictionary

1. Follow [`SCHEMA.md`](SCHEMA.md) when adding a new entry under `entries/<category>/<slug>.md`.
2. Regenerate `INDEX.md` and `index.json` with `python3 scripts/build_index.py`.
3. Verify with `python3 scripts/build_index.py --validate && python3 scripts/build_index.py --check`.
