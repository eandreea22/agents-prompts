# Tasks — 2026-10-07 initiative

Scope: token optimization + Zowe bracket-folder rule.

## Token optimization (no quality or performance impact)

- [x] **T1** — `cobol-analyst.agent.md`: condense Response modes from five numbered subsections (~55 lines) into five compact bullets (~12 lines). Preserve every caveat.
- [x] **T2** — `copilot-instructions.md`: replace the "Significant findings" stub code block (lines 68–78) with a single pointer to `traceability.instructions.md`.
- [x] **T3** — `traceability.instructions.md`: remove the "Ground rules" subsection (lines 8–12) — it restates rules already canonical in `copilot-instructions.md`.
- [x] **T4** — `traceability.instructions.md`: remove the Blocking/Non-blocking restatement at line 119 — identical wording appears in `copilot-instructions.md`.

## Zowe bracket-folder rule

- [x] **T5** — `cobol-analyst.agent.md`: in the Inputs section, add a bullet explaining that user-named folders starting with `[` (e.g., `[SDEV]HLQ.SRC.COBOL`) are temporary Zowe folders; apply `zowe-ds` handling; derive the dataset name from the folder name.
- [x] **T6** — `copilot-instructions.md`: update the Scope bullet (line 5) to mention the `[QUALIFIER]DATASET.NAME` display-name format so all prompts have the context.

## Verification

- [x] **T7** — Re-read all three edited files; confirm no rules, templates, formats, or required behaviors were lost.
- [x] **T8** — Update `PROGRESS.md` with completion timestamps and `CHANGES.md` with the before/after for every change.
- [x] **T9** — Measure new file sizes; compare against `BASELINE.md`. Result: −61 lines across the three files (14.8% reduction in loaded context).

## Future (not in this initiative)

- Measure actual token consumption with the Copilot token counter after a `/document-program` test run — the baseline here is estimated from line counts.
- Live test with a `[SDEV]`-prefixed Zowe folder to confirm the bracket-folder rule triggers the correct handling in practice.
- Consider further condensation of the per-program template in `analysis-output.instructions.md` if token pressure persists.
