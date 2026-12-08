# Tasks — skills-experiment initiative

Scope: preserve the production Copilot customization unchanged; create a snapshot in `simple-agents/`; build an experimental skills-based architecture in `copilot-skills-lab/`; document both approaches with detailed guides; produce migration mapping, comparison, and recommendations.

Phases match `task.md` 1–10. Task IDs continue the T-series from the prior token-optimization initiative (T1–T27); this initiative uses T28–T48.

## Phase A — Snapshot of the production approach

- [x] **T28** — Create `simple-agents/` directory structure (`agents/`, `prompts/`, `instructions/`).
- [x] **T29** — Copy `.github/agents/cobol-analyst.agent.md` into `simple-agents/agents/`.
- [x] **T30** — Copy all five `.github/prompts/*.prompt.md` into `simple-agents/prompts/`.
- [x] **T31** — Copy `.github/copilot-instructions.md` and all 10 `.github/instructions/*.instructions.md` into `simple-agents/instructions/`.

Note: T29-T31 superseded by 09c275c (move to simple-agents/.github/). The flat copies were removed and the root `.github/` now lives in `simple-agents/.github/`.
- [x] **T32** — Write `simple-agents/README.md` (snapshot explainer).
- [x] **T33** — Write `simple-agents/GUIDE.md` (detailed architectural guide for the production pattern).

## Phase B — Lab scaffolding and knowledge base

- [x] **T34** — Create `copilot-skills-lab/` directory structure (agents, prompts, skills × 5, shared, migration, references).
- [x] **T35** — Write `copilot-skills-lab/README.md`, `architecture.md`, `GUIDE.md`.
- [x] **T36** — Write `copilot-skills-lab/shared/` (references/evidence-rules, references/no-fabrication, references/security, terminology/mainframe-glossary, templates/finding-format, templates/required-next-format).
- [x] **T37** — Write `copilot-skills-lab/references/` (glossary, cobol-rules, jcl-rules, documentation-standards).

## Phase C — Skills, orchestrator, and prompts

- [x] **T38** — Write `copilot-skills-lab/skills/cobol-analysis/` (SKILL.md + 3 references + template + example).
- [x] **T39** — Write `copilot-skills-lab/skills/copybook-analysis/` (SKILL.md + 2 references + template + example).
- [x] **T40** — Write `copilot-skills-lab/skills/jcl-analysis/` (SKILL.md + 3 references + template + example).
- [x] **T41** — Write `copilot-skills-lab/skills/impact-analysis/` (SKILL.md + 2 references + template + example).
- [x] **T42** — Write `copilot-skills-lab/skills/documentation-generation/` (SKILL.md + 3 references + 2 templates + example).
- [x] **T43** — Write `copilot-skills-lab/agents/orchestrator.agent.md` (thin routing agent).
- [x] **T44** — Write the three thin prompt wrappers: `analyze-program`, `impact-analysis`, `generate-documentation`.

## Phase D — Migration docs and initiative tracking

- [x] **T45** — Write `copilot-skills-lab/migration/mapping.md`.
- [x] **T46** — Write `copilot-skills-lab/migration/comparison.md`.
- [x] **T47** — Write `copilot-skills-lab/migration/recommendations.md`.
- [x] **T48** — Write `docs/skills-experiment/` tracking (README, TASKS, PROGRESS, IMPLEMENTATION, RISKS); commit; push.

## Verification tasks

- [x] **V1** — `git status`: no existing file modified; only additions.
- [x] **V2** — Snapshot fidelity: `simple-agents/` files match `.github/` content (both are read-only after capture). Superseded by 09c275c (move to simple-agents/.github/): there is no longer a snapshot to compare.
- [x] **V3** — SKILL.md files ≤ 80 lines (small-core-skills principle).
- [x] **V4** — No empty placeholder folders.
- [x] **V5** — All five SKILL.md files include trigger conditions, execution steps, and reference pointers.
- [x] **V6** — Both GUIDE.md files stand alone (readable without the other).
- [x] **V7** — `migration/comparison.md` identifies dimensions where production remains preferable.
- [x] **V8** — `migration/recommendations.md` includes a "Do Not Migrate" category.

## Deferred / future

- Live Copilot validation of the lab (Stage 1 in `migration/recommendations.md`). Requires running `/analyze-program`, `/impact-analysis`, `/generate-documentation` in Copilot Chat on 3–5 real tasks and measuring context size + output fidelity.
- Side-by-side token measurement: production vs. lab on identical tasks.
- Decision on which (if any) migration stages from `recommendations.md` to execute.

Not part of this initiative.
