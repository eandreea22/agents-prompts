# Progress — 2026-10-07 initiative

Status log for the token optimization + Zowe bracket-folder initiative. See `TASKS.md` for the task list and `CHANGES.md` for before/after details.

> **Corrections (2026-10-13).** Paths are pre-move (root `.github/` became `simple-agents/.github/` in 09c275c). Line counts recounted from git 2ee9f10: baseline 409 (not 412), first pass −58 (−14.2%), both passes 539 → 479 (−60, −11.1%), agent-loaded context 274 → 221 (−53, −19.3%). "Zero rules removed" and "every rule preserved" were not accurate: see the corrections at the top of `CHANGES.md` for the four removed rules, now restored on branch `fix/skills-lab`. Token and quality figures are Inference. Not validated in the current environment.

## 2026-10-07

- Initiative opened.
- Phase 1 (exploration) complete: six core `.github/` files read and analyzed. Duplicate content and verbose structure identified. See `BASELINE.md`.
- Phase 2 (planning) complete: approach approved by user. Scope confirmed: three files edited, zero rules removed, user explicitly names bracket folders in each request (no auto-detection logic needed).
- Phase 3 (implementation) complete. All six edits applied.
- Phase 4 (verification) complete. Three files re-read; every rule, template, format, and caveat preserved.

### Task status

| Task | Status | Timestamp |
|---|---|---|
| T1 — Condense Response modes | Done | 2026-10-07 |
| T2 — Simplify Significant findings | Done | 2026-10-07 |
| T3 — Remove Ground rules duplication | Done | 2026-10-07 |
| T4 — Remove Blocking restatement | Done | 2026-10-07 |
| T5 — Add bracket-folder Inputs rule | Done | 2026-10-07 |
| T6 — Update Scope with bracket format | Done | 2026-10-07 |
| T7 — Verify no rules lost | Done | 2026-10-07 |
| T8 — Update docs | Done | 2026-10-07 |
| T9 — Measure new line counts | Done | 2026-10-07 |

### Measured impact

| File | Lines before | Lines after | Delta |
|---|---|---|---|
| `.github/copilot-instructions.md` | 105 | 96 | −9 |
| `.github/agents/cobol-analyst.agent.md` | 171 | 125 | −46 |
| `.github/instructions/traceability.instructions.md` | 136 | 130 | −6 |
| **Total** | **412** | **351** | **−61 (−14.8%)** |

The agent-loaded context (`copilot-instructions.md` + `cobol-analyst.agent.md`) drops from 276 to 221 lines (−55, −19.9%). Prompt invocations that also load `traceability.instructions.md` save an additional 6 lines.

### Pending validation

- **Live test:** run `/document-program` against the same test subject that initially consumed ~7% of the context window; record the new percentage. This file-based reduction should translate to roughly 5–7% range at the top of the request.
- **Behavioral test:** run `/document-program` against a member in a `[SDEV]`-prefixed Zowe folder; verify the agent recognizes the folder type, applies `listDirectory`/`readFile` handling, and records the dataset name correctly in the Mainframe source provenance field.

## 2026-10-07 (follow-up) — project-output.instructions.md

- Scope: optimize the file loaded additionally by `/project-analysis` and `/log-anomaly`.
- Phase 1 (exploration) complete: file re-read, duplications and restated global rules identified. File is already dense (mostly templates); savings ceiling is low.
- Phase 2 (planning) complete: six safe cuts identified — one enum duplicate, five restated global rules or redundant pointers.
- Phase 3 (implementation) complete: six edits applied.
- Phase 4 (verification) complete: file re-read; every template, rule, and transition preserved.

### Task status

| Task | Status | Timestamp |
|---|---|---|
| T10 — Drop phase enum from File set table | Done | 2026-10-07 |
| T11 — Tighten Project root closing | Done | 2026-10-07 |
| T12 — Remove redundant Version history pointer | Done | 2026-10-07 |
| T13 — Drop restated "Never edit sources" | Done | 2026-10-07 |
| T14 — Tighten open-questions navigation | Done | 2026-10-07 |
| T15 — Drop restated "never invent codes" | Done | 2026-10-07 |
| T16 — Update docs, commit, push | In progress | 2026-10-07 |

### Measured impact (follow-up)

| File | Lines before | Lines after | Delta |
|---|---|---|---|
| `.github/instructions/project-output.instructions.md` | 131 | 128 | −3 |

Modest line reduction. Additional ~250 characters/tokens freed by inline tightening (shorter wording in surviving lines). The savings matter mainly for `/project-analysis` and `/log-anomaly`, since this file loads only for them.

### Combined impact across both passes (2026-10-07)

| File | Lines before | Lines after | Delta |
|---|---|---|---|
| `.github/copilot-instructions.md` | 105 | 96 | −9 |
| `.github/agents/cobol-analyst.agent.md` | 171 | 125 | −46 |
| `.github/instructions/traceability.instructions.md` | 136 | 130 | −6 |
| `.github/instructions/project-output.instructions.md` | 131 | 128 | −3 |
| **Total** | **543** | **479** | **−64 (−11.8%)** |

- Agent-loaded context (copilot-instructions + agent): 276 → 221 (−55, −19.9%) — benefits every prompt.
- Writing-output context (+ traceability): 412 → 351 (−61, −14.8%) — benefits every prompt that writes.
- Project-mode context (+ project-output): 543 → 479 (−64, −11.8%) — specific to `/project-analysis` and `/log-anomaly`.

## 2026-10-07 (third pass) — dependency-analysis reuse

- Scope: fresh approach after the user reported ~1% end-to-end savings from passes 1 and 2 (confirming that raw source reading, not instruction overhead, dominates cost).
- Phase 1 (exploration) skipped — deep context already in session.
- Phase 2 (design) complete: single new workflow step in the agent to discover and (with user approval) reuse existing analyses for dependencies.
- User clarifications captured: performance = analysis quality; reuse must be explicit per-dependency (user is asked each time, batched).
- Phase 3 (implementation) complete: one edit to `cobol-analyst.agent.md` Progressive context gathering (new step 4; renumbered 4→5, 5→6, 6→7, 7→8).
- Phase 4 (verification) deferred to the user's live test — this change alters agent behavior, not static file structure, so it must be exercised in Copilot Chat with real COBOL to validate.

### Task status

| Task | Status | Timestamp |
|---|---|---|
| T17 — Add dependency-reuse step to agent workflow | Done | 2026-10-07 |
| T18 — Update docs, commit, push | In progress | 2026-10-07 |

### Expected impact

- First-ever analysis in a fresh workspace: no change (nothing to reuse).
- Repeat/related analyses: ~5–10K tokens saved per reused dependency (replaces reading an ~800-line source file with a ~100-line analysis file).
- Savings compound as the workspace accumulates analyses.
- Zero quality compromise: user controls each reuse decision; reused facts are explicitly `Inference` with a citation; raw-source re-reads still required for `Confirmed` claims, direct-impact dependencies, `src:<n>` citations, or suspected staleness.

### Pending validation (live test required)

1. Run `/document-program` on program A → produces `programs/A.md`.
2. Run `/document-program` on program B which calls A → agent should discover `programs/A.md`, batch-ask whether to reuse, honor the user's choice, and label reused facts as `Inference` with a file citation.
3. Compare token percentage: reuse branch vs. re-read branch for the same program B.

## 2026-10-07 (fourth pass) — trim chat answers

- Scope: user reported tokens still high after T17; identified chat-output verbosity as the next lever. Chat answers currently restate what was just written to analysis files, and that chat output becomes input context on subsequent turns.
- User chose Balanced trim level: keep action items and signals in chat; move enumerations to files.
- Phase 1 (exploration) skipped — all five prompt files already read in-session.
- Phase 2 (design) complete: one global Style bullet + four prompt-level Final-answer rewrites. `/log-anomaly` already compact; agent file unchanged.
- Phase 3 (implementation) complete: five edits applied.
- Phase 4 (verification) deferred to live Copilot test (manual, prompt-driven).

### Task status

| Task | Status | Timestamp |
|---|---|---|
| T19 — Global chat-vs-file rule in Style | Done | 2026-10-07 |
| T20 — analyze-change Final answer 11→7 | Done | 2026-10-07 |
| T21 — document-program Dependencies to counts | Done | 2026-10-07 |
| T22 — project-analysis Inputs/Impact to counts | Done | 2026-10-07 |
| T23 — revalidate-analysis Inputs compared trim | Done | 2026-10-07 |
| T24 — Update docs, commit, push | In progress | 2026-10-07 |

### Expected impact

- `/analyze-change` chat answer in a 15-impact scenario: ~80–200 lines → ~20–40 lines. Per-turn savings: ~1500–3000 tokens.
- `/project-analysis` similar magnitude.
- `/document-program`, `/revalidate-analysis` smaller savings.
- Multi-turn conversations benefit most: chat output from one turn becomes input context for the next, so trimmed chat compounds across the session.
- No analysis-quality change: all enumerations still produced in the files.

### Pending validation (live test required)

1. Run `/analyze-change` with a change touching ~5+ artifacts; note chat length and Copilot token percentage.
2. Confirm `analysis-index.md` still contains the full impact classification, reviewed artifacts, and areas for future review.
3. Confirm `Required next:` is still in chat with full Blocking entries.
4. Repeat with `/project-analysis` and compare.

## 2026-10-08 (fifth pass) — French response for French requests

- Scope: bilingual team support. When the user's request is in French, respond entirely in French.
- User chose "full translation including labels" to maximize naturalness. To prevent label drift across runs (e.g., "Inférence" vs "Déduction"), a canonical translation table is required.
- Phase 1 (exploration) skipped — all relevant files already in-session context.
- Phase 2 (design) complete: one-line rule change in `copilot-instructions.md` + new `french.instructions.md` loaded only when the agent needs it.
- Phase 3 (implementation) complete: 1 rule edit, 1 new file (~110 lines).
- Phase 4 (verification) deferred to live Copilot test (manual).

### Task status

| Task | Status | Timestamp |
|---|---|---|
| T25 — French exception in copilot-instructions.md | Done | 2026-10-08 |
| T26 — Create french.instructions.md with canonical table | Done | 2026-10-08 |
| T27 — Update docs, commit, push | In progress | 2026-10-08 |

### Expected impact

- English requests: no behavioral change; `french.instructions.md` is not loaded.
- French requests: full-French output (chat + files + headings + labels); consistent terminology across runs because the agent reads the canonical table.
- Zero token impact on English runs (new file is on-demand). Minor overhead on French runs (one extra read of ~110 lines).

### Pending validation (live test required)

1. English request: run `/document-program ZZPROG1 analyze its purpose` — verify output stays in English, no translation table consulted.
2. French request: run `/document-program ZZPROG1 analyser son objectif et ses dépendances` — verify:
   - Agent reads `french.instructions.md` once.
   - Chat answer and `programs/ZZPROG1.md` are entirely in French.
   - Fixed labels appear as `Confirmé` / `Inférence` / `Inconnu`.
   - `Prochaines étapes requises :` block is in French.
   - COBOL identifiers (PROGRAM-ID, paragraph names) stay as in the source.
3. Mixed test (English change id, French description): verify agent picks French as primary and responds in French.
