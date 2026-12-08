# Baseline — 2026-10-07

Captured before edits of the 2026-10-07 initiative. Historical record; do not rewrite.

## Observed cost

- A `/document-program` run consumed approximately 7% of the Copilot context window on the user's test (model and conversation context not recorded).

## Line counts (loaded context files)

Lines include frontmatter and empty lines; measured by Read tool output.

| File | Lines | Loaded when |
|---|---|---|
| `.github/copilot-instructions.md` | 105 | Every request |
| `.github/agents/cobol-analyst.agent.md` | 171 | Every agent invocation |
| `.github/instructions/traceability.instructions.md` | 136 | When writing outputs (referenced by every prompt and the agent) |
| `.github/instructions/analysis-output.instructions.md` | 117 | When writing outputs |
| `.github/prompts/analyze-change.prompt.md` | 60 | On `/analyze-change` |
| `.github/prompts/document-program.prompt.md` | 44 | On `/document-program` |
| **Loaded during `/document-program`** (approx.) | **~573** | — |

## Content redundancies identified

The following content exists in more than one file and can be removed from the duplicate location without losing meaning:

1. **Evidence label definitions** — defined in `copilot-instructions.md` lines 11–19; restated in `traceability.instructions.md` lines 8–12 as "Ground rules".
2. **`Required next:` minimum form** — in `copilot-instructions.md` lines 36–53; full form (with example) in `traceability.instructions.md` lines 95–122. The minimum form in `copilot-instructions.md` is kept because it supports chat-only answers where `traceability.instructions.md` may not be loaded; however, the Blocking/Non-blocking restatement at `traceability.instructions.md` line 119 duplicates `copilot-instructions.md` line 50.
3. **Finding format** — defined in `copilot-instructions.md` lines 72–78 (stub code block); defined with full rules in `traceability.instructions.md` lines 124–135. The stub adds no information beyond the pointer.
4. **"Raw source authoritative / Markdown secondary"** — in `copilot-instructions.md` line 5 and in `traceability.instructions.md` Ground rules line 9.

## Verbose structure identified

- `cobol-analyst.agent.md` Response modes section (lines 100–154, ~55 lines) uses five separate headed subsections with numbered lists. The same information fits in five compact bullets of about one line each without losing any caveat.

## Target

- Trim ~55–65 lines across the three files loaded most often, reducing agent/prompt invocation cost by an estimated 5–8%.
- Zero removal of rules, templates, formats, or required behaviors.

## Correction (appended 2026-10-13)

Recounted from git 2ee9f10 with the same method as the post-change counts: `copilot-instructions.md` 104, `cobol-analyst.agent.md` 170, `traceability.instructions.md` 135, `analysis-output.instructions.md` 116 (the table above counts one extra line per file). Paths are pre-move (`simple-agents/.github/` since 09c275c). The zero-removal target was not met; see the corrections in `CHANGES.md`.
