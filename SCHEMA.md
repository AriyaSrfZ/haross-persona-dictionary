# Entry Schema (V2 — Production System Prompts)

Each entry in `entries/<category>/<slug>.md` is both machine-readable and directly copy-pasteable into any AI tool (Claude, ChatGPT, Cursor, MCP).

## Required YAML Frontmatter
- `id`: unique kebab-case identifier
- `name`: human-readable persona title
- `category`: one of the 11 canonical categories
- `definition`: concise 1-sentence role definition
- `knowledge`: list of domain knowledge areas
- `skills`: list of core capabilities
- `tools_connectors`: list of expected tools / MCP connectors
- `standard`: quality bar / verification rule
- `license`: `MIT`

## Required Prompt Sections
1. `## Role`
2. `## Context (Fill In Before Pasting)`
3. `## Understand & Plan`
4. `## Execution Standards`
5. `## Failure Modes to Avoid`
6. `## Actions Needing Approval`
7. `## Output Format`
8. `## Before You Reply`
