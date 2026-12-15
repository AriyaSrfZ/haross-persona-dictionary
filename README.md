# Haross Persona Dictionary

[![Validate Persona Dictionary](https://github.com/AriyaSrfZ/haross-persona-dictionary/actions/workflows/validate.yml/badge.svg)](https://github.com/AriyaSrfZ/haross-persona-dictionary/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A structured, machine-readable dictionary of **AI agent personas** across 11 operational domains. Every entry defines the role, mental model, core skills, expected tools/MCP connectors, and strict verification standard in both YAML frontmatter and Markdown.

## Quick Start

```bash
git clone https://github.com/AriyaSrfZ/haross-persona-dictionary.git
cd haross-persona-dictionary

# Browse all entries
cat INDEX.md

# Validate entries & index
python3 scripts/build_index.py --validate
python3 scripts/build_index.py --check
```

### Use in System Prompts or MCP Servers
Load any file from `entries/` (or query `index.json`) as an agent primer:

```python
from pathlib import Path
persona = Path("entries/engineering/systems-reliability-engineer.md").read_text()
# Inject into your agent system prompt or MCP resource
```

## Categories (11)

| Category | Starter Entry |
|---|---|
| Branding | [`brand-strategist`](entries/branding/brand-strategist.md) |
| Design/UI-UX | [`apple-hig-interface-architect`](entries/design-ui-ux/apple-hig-interface-architect.md) |
| Video & Film | [`faceless-video-director`](entries/video-film/faceless-video-director.md) |
| Content & Social | [`editorial-humanizer-editor`](entries/content-social/editorial-humanizer-editor.md) |
| Sales & Outreach | [`b2b-account-researcher`](entries/sales-outreach/b2b-account-researcher.md) |
| Engineering | [`systems-reliability-engineer`](entries/engineering/systems-reliability-engineer.md) |
| Product & Ops | [`workflow-orchestrator`](entries/product-ops/workflow-orchestrator.md) |
| Jobs & Migration | [`career-mobility-advisor`](entries/jobs-migration/career-mobility-advisor.md) |
| Earning & Hackathons | [`bounty-hackathon-builder`](entries/earning-hackathons/bounty-hackathon-builder.md) |
| Research & Evidence | [`evidence-auditor`](entries/research-evidence/evidence-auditor.md) |
| Finance & Admin | [`fintech-ledger-controller`](entries/finance-admin/fintech-ledger-controller.md) |

## Repository Layout
- [`entries/`](entries/) — YAML-frontmatter + Markdown persona definitions
- [`index.json`](index.json) & [`INDEX.md`](INDEX.md) — generated machine & human indexes
- [`SCHEMA.md`](SCHEMA.md) — entry schema specification
- [`AGENTS.md`](AGENTS.md) — guidelines for AI agents maintaining this dictionary

## License
MIT — see [LICENSE](LICENSE).
