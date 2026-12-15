# Haross Persona Dictionary

[![Validate Persona Dictionary](https://github.com/AriyaSrfZ/haross-persona-dictionary/actions/workflows/validate.yml/badge.svg)](https://github.com/AriyaSrfZ/haross-persona-dictionary/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A modular, vendor-neutral dictionary of **AI agent system prompts** across 11 operational domains—built with a **3-tier Universal Behavioral Kernel** (`core`, `balanced`, `complete`) paired with domain-specific execution standards, failure modes, and approval gates.

Works cleanly across **Claude, ChatGPT, Gemini, DeepSeek, Qwen, Antigravity, Cursor, and MCP servers** without vendor-specific XML or internal tool bloat.

## Quick Start

```bash
git clone https://github.com/AriyaSrfZ/haross-persona-dictionary.git
cd haross-persona-dictionary

# List available personas
python3 scripts/render_prompt.py --list

# Render a ready-to-paste prompt (tiers: core | balanced | complete)
python3 scripts/render_prompt.py --persona systems-reliability-engineer --tier balanced

# Validate entries & run tests
python3 scripts/build_index.py --validate
python3 -m unittest discover -s tests -v
```

## Architecture: Kernel + Domain Overlay

1. **`kernel/` (Universal Behavioral Kernel):**
   - [`kernel/core.md`](kernel/core.md) — Minimal token footprint for fast/lightweight models (`DeepSeek`, `Flash`, `Qwen`).
   - [`kernel/balanced.md`](kernel/balanced.md) — Recommended default for daily engineering, product, and research work.
   - [`kernel/complete.md`](kernel/complete.md) — Full behavioral, debugging, review, and verification spec.
2. **`entries/` (11 Domain Personas):**
   Each entry adds domain-specific `Context`, `Understand & Plan`, `Execution Standards`, `Failure Modes to Avoid`, `Actions Needing Approval`, `Output Format`, and `Before You Reply` checks.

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

## Using in Antigravity & Muse
- **Antigravity Rules:** Drop `kernel/balanced.md` into `~/.gemini/config/rules/` (or `.agents/rules/`) for always-on behavioral hygiene.
- **Antigravity Subagents:** Pass output of `scripts/render_prompt.py --persona <slug> --tier balanced` into `define_subagent` `system_prompt`.
- **Muse (`DeepSeek` / `OpenRouter` / `CDP`):** Use `--tier core` for fast/cheap models and `--tier balanced` or `complete` for heavy reasoning models.

## License
MIT — see [LICENSE](LICENSE).
