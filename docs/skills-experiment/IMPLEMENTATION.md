# Implementation — skills-experiment initiative

Complete inventory of files created and the rationale for each. For status over time, see `PROGRESS.md`. For the task breakdown, see `TASKS.md`.

> **Layout update.** This inventory records the state of 2026-10-08. Commit 09c275c moved the production files from the repository root `.github/` into `simple-agents/.github/` and removed the flat snapshot copies, so `simple-agents/` is now the production folder, not a snapshot. Commit 13d605d (branch `fix/skills-lab`) restructured the lab into an opt-in workspace folder with `.github/agents/`, `.github/prompts/` and `.github/skills/`; the lab paths below are pre-restructure. Current lab layout: [copilot-skills-lab/README.md](../../copilot-skills-lab/README.md).

## File inventory

### `simple-agents/` — snapshot (19 files), now production

Originally a snapshot of the production implementation: verbatim copies of 17 Copilot files plus two original documents. Since 09c275c the flat copies are gone and the 17 Copilot files live under `simple-agents/.github/`.

| File (current path) | Lines | Role | Source |
|---|---|---|---|
| `simple-agents/README.md` | 32 | Folder explainer (was snapshot explainer) | New |
| `simple-agents/GUIDE.md` | 240 | Architectural guide to the production pattern | New |
| `simple-agents/.github/agents/cobol-analyst.agent.md` | — | Production agent | Root `.github/agents/cobol-analyst.agent.md` (moved in 09c275c) |
| `simple-agents/.github/prompts/*.prompt.md` (5) | — | Production prompts | Root `.github/prompts/*.prompt.md` (moved in 09c275c) |
| `simple-agents/.github/copilot-instructions.md` + `simple-agents/.github/instructions/*.instructions.md` (11) | — | Production instructions | Root `.github/` (moved in 09c275c) |

### `copilot-skills-lab/` — experimental architecture (49 files)

New content, zero duplication of production files.

**Top-level (3 files)**

| File | Lines | Role |
|---|---|---|
| `README.md` | 42 | Lab intro and navigation |
| `architecture.md` | 170 | Technical description of the six-layer pattern |
| `GUIDE.md` | 230 | Architectural guide to the skills-based pattern |

**agents/ (1 file)**

| File | Lines | Role |
|---|---|---|
| `agents/orchestrator.agent.md` | 60 | Thin routing agent (no domain knowledge) |

**prompts/ (3 files)**

| File | Lines | Role |
|---|---|---|
| `prompts/analyze-program.prompt.md` | 40 | Entry: `cobol-analysis` or `jcl-analysis` |
| `prompts/impact-analysis.prompt.md` | 40 | Entry: `impact-analysis` |
| `prompts/generate-documentation.prompt.md` | 48 | Entry: `documentation-generation` (fresh or update mode) |

**skills/ (29 files, 5 skills)**

| Skill | Files | Role |
|---|---|---|
| `skills/cobol-analysis/` | SKILL.md + 3 references + 1 template + 1 example (6 total) | Read COBOL program source, apply domain checklist, map one level of dependencies |
| `skills/copybook-analysis/` | SKILL.md + 2 references + 1 template + 1 example (5 total) | Record layouts, dependents |
| `skills/jcl-analysis/` | SKILL.md + 3 references + 1 template + 1 example (6 total) | JCL/PROC flow, DD lifecycle, condition handling |
| `skills/impact-analysis/` | SKILL.md + 2 references + 1 template + 1 example (5 total) | Classify direct/indirect/potential; traceability chain |
| `skills/documentation-generation/` | SKILL.md + 3 references + 2 templates + 1 example (7 total) | Produce `analysis-index.md`, per-artifact files, project-set files; render chat answer |

**shared/ (6 files)**

| File | Role |
|---|---|
| `shared/references/evidence-rules.md` | Confirmed/Inference/Unknown contract |
| `shared/references/no-fabrication.md` | Never-invent list, IBM-supplied members |
| `shared/references/security.md` | Secrets handling, flagging rules |
| `shared/terminology/mainframe-glossary.md` | COBOL/JCL/VSAM/DB2/CICS/MQ term definitions |
| `shared/templates/finding-format.md` | Five-field finding structure |
| `shared/templates/required-next-format.md` | Blocking/Non-blocking Required-next format |

**references/ (4 files, repository-wide knowledge library)**

| File | Role |
|---|---|
| `references/glossary.md` | Agents, skills, prompts, output artifacts, IDs, phrases |
| `references/cobol-rules.md` | COBOL review summary (program structure through common defects) |
| `references/jcl-rules.md` | JCL review summary |
| `references/documentation-standards.md` | File types, output location, writing style, chat answers |

**migration/ (3 files)**

| File | Role |
|---|---|
| `migration/mapping.md` | Existing file → proposed equivalent, with rationale |
| `migration/comparison.md` | Side-by-side across 9 dimensions; honest about where production wins |
| `migration/recommendations.md` | Keep / Convert / Merge / Do Not Migrate / Safe Sequence |

### `docs/skills-experiment/` — initiative tracking (5 files)

| File | Role |
|---|---|
| `README.md` | Initiative overview |
| `TASKS.md` | T28–T48 task list, grouped by phase |
| `PROGRESS.md` | Status log with timestamps |
| `IMPLEMENTATION.md` | This file |
| `RISKS.md` | Risks, limitations, GitHub Copilot caveats |

## Rationale per layer

### Why a snapshot?

The user explicitly required the production implementation to continue working unchanged. The snapshot captures the implementation at a point in time so that comparisons remain reproducible even if `.github/` is modified later. The snapshot is read-only in intent; the folder has no header banners per file (treating the folder itself as the snapshot marker).

### Why one orchestrator plus five skills?

Workflow analysis across the five production prompts (see `PROGRESS.md` Phase 1 exploration) identified five natural decomposition boundaries: COBOL program analysis, copybook analysis, JCL analysis, impact classification, and documentation generation. These align with `task.md` Phase 7's candidate list and with the content of the production checklists.

The orchestrator is deliberately thin: it carries no domain knowledge, only routing. This is the clearest implementation of "small core skills" + "separate workflow from knowledge" from `task.md` Phase 4.

### Why some references in `shared/` and some in each skill's `references/`?

- **`shared/`** holds content used by *multiple* skills: evidence rules, no-fabrication, security, finding format, Required-next format. These are the cross-cutting rules every skill must respect.
- **`skills/<name>/references/`** holds content specific to one skill: COBOL-specific call resolution, JCL-specific condition handling, etc. Loading these only when the owning skill activates implements progressive disclosure.
- **`references/`** (root level) holds repository-wide knowledge: glossary, rule summaries, documentation standards. Serves as reference material readable on its own, not just by skills.

### Why `log-anomaly` is not a skill

The log-anomaly workflow is narrow, invoked rarely, and has little reuse value. Converting it to a skill would add surface area (one more SKILL.md + references + template) without reducing cognitive load. Explicitly listed under "Do Not Migrate" in `recommendations.md`.

### Why examples are optional

The task.md Phase 7 directive is "avoid empty placeholder folders". Every skill has one example. Examples are illustrative, not authoritative — they are not loaded by the agent during a run. A new user reads them to understand what a skill does.

### Why migration docs include "where production remains preferable"

`task.md` Phase 9 explicitly requires: "Identify areas where the existing implementation remains preferable." The lab is not a strict Pareto improvement; several dimensions favor production (predictability of routing, complexity, migration risk, onboarding cost, Copilot compatibility). `migration/comparison.md` names them.

## What this initiative changed

In the existing repository: nothing. 73 new files were added; zero existing files were modified. Production Copilot behavior is unchanged.

The initiative produced two parallel artifacts for evaluation (`simple-agents/` and `copilot-skills-lab/`) and five documents in `docs/skills-experiment/` to track the work.

Any decision to adopt portions of the lab is user-driven and belongs in a separate initiative, as outlined in `migration/recommendations.md` → Safe Migration Sequence.
