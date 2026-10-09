# Migration mapping — existing files to proposed equivalents

Every file in the production implementation (`simple-agents/.github/`) mapped to what, if anything, it corresponds to in the skills lab. The rightmost column gives the rationale: skill, agent, prompt, reference, template, shared knowledge, or **remain unchanged**.

Not every file converts to a skill; a few are better served by remaining in the simple-agents structure.

## Agent

| Existing file | Current purpose | Proposed equivalent | Reason |
|---|---|---|---|
| `simple-agents/.github/agents/cobol-analyst.agent.md` | Single monolithic analyst agent; carries workflow, response modes, domain-checklist routing, writing-outputs rules, change control | **Split across:** `copilot-skills-lab/.github/agents/orchestrator.agent.md` (routing, ~40 lines) + the five skills (workflow + domain routing moved into `cobol-analysis` / `jcl-analysis` / `copybook-analysis`) + `skills/documentation-generation/SKILL.md` (writing outputs) | Decomposition: the agent file carries too many concerns to version or extend independently. The skills pattern separates them. |

## Prompts

| Existing file | Current purpose | Proposed equivalent | Reason |
|---|---|---|---|
| `simple-agents/.github/prompts/analyze-change.prompt.md` | Change-request analysis with impact classification | `copilot-skills-lab/.github/prompts/impact-analysis.prompt.md` (impact-first flow) **plus** chained `cobol-analysis` / `jcl-analysis` for depth | The current prompt bundles impact analysis + per-artifact documentation. The lab splits those: `impact-analysis` is its own entry; depth-analysis is per-artifact via `/analyze-program`. |
| `simple-agents/.github/prompts/document-program.prompt.md` | Per-program/per-job documentation | `copilot-skills-lab/.github/prompts/analyze-program.prompt.md` | Direct equivalent. Lab prompt is thinner because the workflow lives in the skills. |
| `simple-agents/.github/prompts/project-analysis.prompt.md` | Full project set with `01`-`06` files + per-artifact files | **No direct equivalent prompt.** The lab's `generate-documentation` prompt can produce a project set when the subject's scope warrants it; the orchestrator picks project mode based on content. | Project-mode is a *shape of output*, not a workflow kind. The skills pattern handles it via the output-structure reference in `documentation-generation`. |
| `simple-agents/.github/prompts/revalidate-analysis.prompt.md` | Revalidate an earlier analysis set | **No direct equivalent prompt.** The lab's `generate-documentation` prompt in update mode handles this: the orchestrator detects an existing matching `analysis-index.md` and switches `documentation-generation` to update mode. | One prompt covers both fresh and update modes; the orchestrator distinguishes them from the inputs. |
| `simple-agents/.github/prompts/log-anomaly.prompt.md` | Record or update an anomaly in a project set | **Keep As-Is in production.** No equivalent in the lab. | Anomaly logging is a narrow, well-defined workflow with little re-use potential. The lab does not propose to replace it; see `recommendations.md` → "Do Not Migrate". |

## Global rules

| Existing file | Current purpose | Proposed equivalent | Reason |
|---|---|---|---|
| `simple-agents/.github/copilot-instructions.md` | Global rules: Scope, evidence labels, no fabrication, missing information, conflicts, fixed wording, significant findings, security, style, standards. **Loaded on every request.** | **Keep in production as-is.** The lab mirrors it via `shared/references/evidence-rules.md`, `shared/references/no-fabrication.md`, `shared/references/security.md`, and `references/documentation-standards.md`. | The global ruleset is foundational; both patterns use it. The lab does not propose rewriting it, just referencing a subset per skill. |

## Output structure instructions

| Existing file | Current purpose | Proposed equivalent | Reason |
|---|---|---|---|
| `simple-agents/.github/instructions/analysis-output.instructions.md` | File-creation rules, output-folder resolution, `analysis-index.md` template, per-program template, version history | `copilot-skills-lab/skills/documentation-generation/references/output-structure.md` + `templates/analysis-index.template.md` + per-skill `templates/*-doc.template.md` | Split by concern: output-folder resolution rules in references, templates each in their owning skill's folder. |
| `simple-agents/.github/instructions/project-output.instructions.md` | Project-set file set (`01`-`07`), templates, ID stability rules, snippet rules | `copilot-skills-lab/skills/documentation-generation/references/output-structure.md` (file set rules); per-section templates can be added as needed under `templates/` | Same split-by-concern approach. Project mode is a flag, not a separate workflow. |
| `simple-agents/.github/instructions/traceability.instructions.md` | Provenance record, citation formats, reference blocks, traceability chain, full Required-next format, finding format | `copilot-skills-lab/shared/templates/finding-format.md` + `shared/templates/required-next-format.md` + `shared/references/evidence-rules.md` + per-skill `references/provenance.md` | The traceability concepts are shared; the lab places them in `shared/` so every skill references the same canonical source. |

## Domain checklists

| Existing file | Current purpose | Proposed equivalent | Reason |
|---|---|---|---|
| `simple-agents/.github/instructions/cobol.instructions.md` | COBOL review checklist | `copilot-skills-lab/skills/cobol-analysis/references/cobol-rules.md` + repo-level summary at `references/cobol-rules.md` | COBOL is central: it has a dedicated skill. Skill-local reference holds operational detail; repo-level reference holds the summary. |
| `simple-agents/.github/instructions/jcl.instructions.md` | JCL/PROC review checklist | `copilot-skills-lab/skills/jcl-analysis/references/jcl-rules.md` + repo-level summary at `references/jcl-rules.md` | Same pattern as COBOL. |
| `simple-agents/.github/instructions/db2.instructions.md` | DB2 review checklist | `copilot-skills-lab/skills/cobol-analysis/references/embedded-exec.md` (SQL section) | DB2 appears only inside COBOL programs; a dedicated skill is overkill. Lives as a sub-reference inside cobol-analysis. |
| `simple-agents/.github/instructions/vsam.instructions.md` | VSAM review checklist | **No direct equivalent file.** VSAM access rules fold into `cobol-analysis` and `jcl-analysis`. | Same reasoning: VSAM appears through COBOL file access or JCL DD definitions; no standalone workflow. |
| `simple-agents/.github/instructions/cics.instructions.md` | CICS review checklist | `copilot-skills-lab/skills/cobol-analysis/references/embedded-exec.md` (CICS section) | CICS verbs appear only inside COBOL. Same pattern as DB2. |
| `simple-agents/.github/instructions/mq.instructions.md` | MQ review checklist | `copilot-skills-lab/skills/cobol-analysis/references/embedded-exec.md` (MQ section) | Same pattern. |

## Language

| Existing file | Current purpose | Proposed equivalent | Reason |
|---|---|---|---|
| `simple-agents/.github/instructions/french.instructions.md` | Canonical French translations loaded only for French requests | **Keep in production as-is.** The lab inherits it via a reference pointer in `shared/references/evidence-rules.md` and skills that produce user-facing text. | The French table is a canonical reference; both patterns use it. No duplication needed in the lab. |

## Summary — what moves and what doesn't

**Moves to the lab:**
- The agent's workflow → split across five skills.
- Prompts → three thinner wrappers.
- Output-structure rules → `documentation-generation` references and templates.
- Domain checklists → absorbed into the relevant skill's references.
- Traceability concepts → `shared/` for reuse across skills.

**Stays in production (and the lab references it rather than duplicating):**
- `copilot-instructions.md` (global rules).
- `french.instructions.md` (translation table).
- `log-anomaly.prompt.md` (narrow workflow, little reuse value).

**Not represented in the lab:**
- The log-anomaly workflow does not have a corresponding skill. Anomaly logging is a one-shot operation inside a project set; it does not benefit from decomposition.

See `comparison.md` for the side-by-side evaluation and `recommendations.md` for the migration decision.
