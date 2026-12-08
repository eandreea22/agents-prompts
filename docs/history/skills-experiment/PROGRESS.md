# Progress — skills-experiment initiative

Status log for the skills-experiment initiative. See `TASKS.md` for the task list and `IMPLEMENTATION.md` for the file inventory with rationale.

## 2026-10-07

- Initiative scoped from `task.md` placed by the user (originally at the repo root; now co-located as `task.md` in this folder after the 2026-10-08 docs reorganization).
- Planning session: three Explore agents launched in parallel to characterize (1) the workflow decomposition across the five production prompts, (2) the content of each instruction file, and (3) how the current approach is documented in the existing `guide/`. Reports fed the design.
- Plan written to `C:\Users\Andreea\.claude\plans\ok-a-little-background-vectorized-simon.md` and approved.
- Decision: single-agent commits per phase to allow mid-task recovery; file-based tracking in `docs/skills-experiment/` continuing the pattern from the earlier initiatives.

## 2026-10-08 — Phase A (snapshot)

**Status:** complete.

- Created `simple-agents/` directory structure.
- Copied 17 files from `.github/` into `simple-agents/`. Note: superseded by 09c275c (move to simple-agents/.github/).
- Wrote `simple-agents/README.md` and `simple-agents/GUIDE.md`.
- Verified: `git status` shows only new files; no existing file touched.
- Committed as `c276565` ("Add simple-agents/ snapshot of current Copilot approach"), 19 files, +1435 lines.

### Phase A task status

| Task | Status |
|---|---|
| T28 — simple-agents directory structure | Done |
| T29 — Copy agent | Done |
| T30 — Copy prompts | Done |
| T31 — Copy instructions | Done |
| T32 — simple-agents/README.md | Done |
| T33 — simple-agents/GUIDE.md | Done |

## 2026-10-08 — Phase B (lab scaffolding + knowledge base)

**Status:** complete.

- Created full `copilot-skills-lab/` directory tree.
- Wrote top-level: `README.md`, `architecture.md`, `GUIDE.md`.
- Wrote `shared/` (6 files): evidence rules, no-fabrication, security, mainframe glossary, finding format, Required-next format.
- Wrote `references/` (4 files): glossary, cobol-rules, jcl-rules, documentation-standards.
- Committed as `00a5ff9` ("Add copilot-skills-lab scaffolding and shared knowledge base"), 13 files, +1065 lines.

### Phase B task status

| Task | Status |
|---|---|
| T34 — Lab directory tree | Done |
| T35 — README, architecture, GUIDE | Done |
| T36 — shared/ (6 files) | Done |
| T37 — references/ (4 files) | Done |

## 2026-10-08 — Phase C (skills + orchestrator + prompts)

**Status:** complete.

- Wrote five skills: cobol-analysis (6 files), copybook-analysis (5), jcl-analysis (6), impact-analysis (5), documentation-generation (7). Total 29 skill files.
- Wrote orchestrator agent (1 file).
- Wrote three prompt wrappers (3 files).
- Committed as `e071e65` ("Add five skills, orchestrator, and three prompts to the lab"), 33 files, +2340 lines.

### Phase C task status

| Task | Status |
|---|---|
| T38 — cobol-analysis skill | Done |
| T39 — copybook-analysis skill | Done |
| T40 — jcl-analysis skill | Done |
| T41 — impact-analysis skill | Done |
| T42 — documentation-generation skill | Done |
| T43 — orchestrator agent | Done |
| T44 — Three prompt wrappers | Done |

## 2026-10-08 — Phase D (migration docs + initiative tracking)

**Status:** in progress.

- Wrote `copilot-skills-lab/migration/mapping.md`: every existing file → proposed equivalent, with rationale.
- Wrote `copilot-skills-lab/migration/comparison.md`: dimensions from task.md Phase 9, honest about where production remains preferable.
- Wrote `copilot-skills-lab/migration/recommendations.md`: Keep As-Is / Convert Later / Merge / Do Not Migrate / Safe Migration Sequence.
- Wrote `docs/skills-experiment/` initiative tracking: README, TASKS, PROGRESS (this file), IMPLEMENTATION, RISKS.
- Final commit pending.

### Phase D task status

| Task | Status |
|---|---|
| T45 — migration/mapping.md | Done |
| T46 — migration/comparison.md | Done |
| T47 — migration/recommendations.md | Done |
| T48 — docs/skills-experiment/, commit, push | In progress |

## Verification

| Check | Status |
|---|---|
| V1 — No existing file modified | Pass (`git status` shows no `modified:` entries) |
| V2 — Snapshot fidelity | Pass (copies made via `cp`; no in-flight edits). Superseded by 09c275c (move to simple-agents/.github/) |
| V3 — SKILL.md ≤ 80 lines each | Pass (verified at write time) |
| V4 — No empty placeholder folders | Pass (every folder has at least one meaningful file) |
| V5 — SKILL.md structure complete | Pass (purpose + trigger conditions + execution steps + references in every one) |
| V6 — Both GUIDE.md files stand alone | Pass (each is self-contained; cross-links are navigational, not load-bearing) |
| V7 — Comparison names where production remains preferable | Pass (dimensions: predictability, complexity, migration risk, onboarding, compatibility) |
| V8 — Recommendations include "Do Not Migrate" | Pass (`log-anomaly`, French table, applyTo mechanism) |

## Totals

- **Files created:** 73 (19 Phase A + 13 Phase B + 33 Phase C + 8 Phase D).
- **Files modified in the existing repository:** 0.
- **Commits:** 4 (one per phase).
- **Phase A commit:** `c276565`.
- **Phase B commit:** `00a5ff9`.
- **Phase C commit:** `e071e65`.
- **Phase D commit:** pending.

Production Copilot behavior is unchanged. Side-by-side evaluation of the two patterns is now available via `simple-agents/GUIDE.md`, `copilot-skills-lab/GUIDE.md`, and the three `copilot-skills-lab/migration/` documents.

## 2026-10-13 — Lab skills fixed and simple-agents review fixes

Branch `fix/skills-lab`.

- Lab skills fixed in commit 13d605d: the lab is an opt-in workspace folder with `.github/agents/orchestrator.agent.md`, three prompts and five skills in `.github/skills/`, plus `shared/`, `skill-template/` and [ADDING-A-SKILL.md](../../copilot-skills-lab/ADDING-A-SKILL.md).
- simple-agents review fixes (uncommitted at the time of writing): analysis files stay English and only chat prose follows French; restored rules lost in the token optimization (converter-internals rule, Blocking definition in traceability, never-edit-sources in project-output, language clause); Zowe bracket-folder wording; dependency-analysis reuse rules; `## Conflicts` and `## Review areas` in the analysis-index template.
- Docs updated for the new layout: one of `simple-agents/` or `copilot-skills-lab/` per VS Code window; stale "lab inert" and "snapshot" claims in this folder, `docs/README.md` and `docs/token-optimization/CHANGES.md` corrected.
- Copilot runs: Not validated in the current environment.
