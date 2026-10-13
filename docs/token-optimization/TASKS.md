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

- [x] **T7** — Re-read all three edited files; confirm no rules, templates, formats, or required behaviors were lost. Corrected 2026-10-13: some rules were lost; see the corrections in `CHANGES.md`.
- [x] **T8** — Update `PROGRESS.md` with completion timestamps and `CHANGES.md` with the before/after for every change.
- [x] **T9** — Measure new file sizes; compare against `BASELINE.md`. Result: −61 lines across the three files (14.8% reduction in loaded context). Corrected 2026-10-13: −58 lines from a 409-line baseline (14.2%); see `CHANGES.md`.

## Follow-up — project-output.instructions.md optimization

Loaded only by `/project-analysis` and `/log-anomaly`; aim: shrink the overhead for those two heavier prompts.

- [x] **T10** — `project-output.instructions.md`: drop phase enum from the `01_overview.md` row in the File set table (values already listed authoritatively at line 39).
- [x] **T11** — `project-output.instructions.md`: tighten the "Project root" closing constraint (remove restated `.github/` and sources rules — both global).
- [x] **T12** — `project-output.instructions.md`: remove the redundant Version history pointer at line 50 (dedicated section at 128–130 is the canonical place).
- [x] **T13** — `project-output.instructions.md`: drop restated "Never edit sources" in the Code snippets section.
- [x] **T14** — `project-output.instructions.md`: tighten the navigation sentence in the `06_open_questions.md` section ("In a project set" is implicit — the whole file is project-mode).
- [x] **T15** — `project-output.instructions.md`: drop restated "never invent codes or abends" from the Evidence placeholder in the anomaly template (global rule in `copilot-instructions.md`).
- [x] **T16** — Update docs; commit and push.

Result: 131 → 128 lines (−3 lines). Modest line savings — this file is mostly templates and already-dense rules. Additional ~250 characters/tokens freed by inline tightening.

## Follow-up — dependency-analysis reuse

The two previous passes trimmed loaded instructions by ~15% but delivered only ~1% end-to-end token savings. Diagnosis: raw source reading of dependencies (called programs, copybooks, JCL) dominates total cost. New lever: let the agent reuse an existing analysis file for a dependency instead of re-reading the dependency's full raw source.

User constraints: analysis quality must not drop; user is asked per-dependency (no silent reuse).

- [x] **T17** — `cobol-analyst.agent.md`: insert new step 4 in Progressive context gathering: on each dependency, glob for `**/programs/<MEMBER>.md` and `**/jobs/<JOB>.md`; if found, batch-list to the user with path + `Last updated` + Overall confidence; ask reuse-or-re-read per candidate; reused facts labeled `Inference` with file citation; re-read raw source still required for direct-impact deps, `Confirmed` claims, `src:<n>` citations, or suspected staleness.
- [x] **T18** — Update docs; commit and push.

## Follow-up — trim chat answers (stop duplicating file content)

User reported tokens still too high after T17; diagnosis: each prompt's "Final answer" restates in chat what was just written to analysis files, and that chat output becomes input context on the next turn. User chose **Balanced** trim level: keep action items and at-a-glance signals; move verbose enumerations to files only.

- [x] **T19** — `copilot-instructions.md` Style section: add rule that chat answers do not restate file content; keep in chat only files-written, `Required next:`, overall confidence, and short at-a-glance signals (mode, counts, conflicts flag).
- [x] **T20** — `analyze-change.prompt.md` Final answer: 11 items → 7; drop Reviewed artifacts list and Areas for future review; collapse Directly/Indirectly/Potentially impacted into one Impact-counts line.
- [x] **T21** — `document-program.prompt.md` Final answer: Dependencies list → counts + list of unavailable ones only (which feed `Required next:`).
- [x] **T22** — `project-analysis.prompt.md` Final answer: Inputs list → counts; Impact list → counts (same pattern as analyze-change).
- [x] **T23** — `revalidate-analysis.prompt.md` Final answer: Inputs compared list → count + only sources with version/date changes named.
- [x] **T24** — Update docs; commit and push. `log-anomaly.prompt.md` unchanged (already a single compact line).

## Follow-up — French response for French requests

Bilingual team (English + French speakers). Rule: default English; when the user's request is in French, respond entirely in French — chat answer, file content, section headings, fixed labels and phrases. User chose full translation (including labels) over "prose only" or "chat only" to maximize naturalness; canonical translation table added to avoid label drift across runs.

- [x] **T25** — `copilot-instructions.md`: replace the "Answer in English" rule with a conditional rule — default English; French when the request's primary language is French; apply the canonical translations from `french.instructions.md`; keep code identifiers in the source language.
- [x] **T26** — Create `.github/instructions/french.instructions.md` — canonical translation table for evidence labels, fixed phrases, status terms, impact classes, mode, priority, confidence bands, finding fields, Required-next categories, anomaly status, project-set labels, and section headings. Loaded on demand only for French requests (no `applyTo`).
- [x] **T27** — Update docs; commit and push.

## Future (not in this initiative)

- Measure actual token consumption with the Copilot token counter after `/document-program` and `/project-analysis` test runs — baselines here are estimated from line counts.
- Live test with a `[SDEV]`-prefixed Zowe folder to confirm the bracket-folder rule triggers the correct handling in practice.
- Validate the dependency-reuse rule end-to-end: analyze program A, then analyze program B that calls A; confirm the agent discovers `programs/A.md`, asks before reusing, labels reused facts correctly as Inference, and skips the raw-source read when the user approves reuse.
- Consider further condensation of the per-program template in `analysis-output.instructions.md` if token pressure persists.
