# Migration recommendations

> **Archived 2026-12-08.** On 2026-12-08 the Agent Skills set moved to the repository root and `simple-agents/` was removed; it stays in git history.
> Paths named below, such as `simple-agents/...` and `copilot-skills-lab/...`, no longer exist. The body is kept unchanged as a record of the earlier initiative.

Based on the mapping (`mapping.md`) and the comparison (`comparison.md`), what should the team actually do with the skills experiment?

The structure matches `task.md` Phase 10: Keep As-Is / Convert Later / Merge / Do Not Migrate / Safe Migration Sequence.

## Keep As-Is

Components that should remain unchanged in production. Not because the lab failed to improve them, but because moving them would add risk or complexity without proportional benefit.

- **`simple-agents/.github/copilot-instructions.md`** — global rules, loaded on every request. Already optimized; the lab references these rules rather than replacing them.
- **`simple-agents/.github/instructions/french.instructions.md`** — canonical French translation table, loaded on demand only when the request is in French. No benefit from decomposition.
- **`simple-agents/.github/prompts/log-anomaly.prompt.md`** — narrow workflow, invoked rarely, with little reuse value. Decomposing it into a skill adds surface area without reducing cognitive load.
- **`simple-agents/.github/instructions/analysis-output.instructions.md`** and **`project-output.instructions.md`** — output-structure definitions. The lab provides an alternative organization in `.github/skills/documentation-generation/references/output-structure.md`, but the production files are the canonical form and are referenced by all four production prompts. Switching the canonical form requires updating every prompt simultaneously.
- **`simple-agents/.github/instructions/traceability.instructions.md`** — provenance, reference blocks, finding format, Required-next format. Same reasoning as above: canonical. The lab mirrors it in `shared/` for the experimental orchestration, but production should continue to use the single file.

## Convert Later

Components that would benefit from skills migration **after the lab is validated with real Copilot runs** and the team has agreed on the trade-offs.

- **Domain checklists** (`cobol.instructions.md`, `jcl.instructions.md`, `db2.instructions.md`, `vsam.instructions.md`, `cics.instructions.md`, `mq.instructions.md`) — these could become skill-local references (as in the lab) if the team adopts the skills pattern. The win is per-domain versioning. The risk is losing the "all checklists live together" discoverability. Convert only after the skills pattern is proven.
- **The `cobol-analyst` agent** — the single-agent monolith could be split into an orchestrator + skills. This is the biggest structural change in the lab. It gives the biggest benefits (reuse, context efficiency) but is also the highest risk (routing bugs, cross-skill drift). Convert last, only after the smaller pieces (domain checklists → skill references) have been validated.
- **Prompts** — `analyze-change` and `document-program` could become thin orchestrator-wrappers (as in the lab). This requires the orchestrator pattern to be in place first.

## Merge

Duplicated or near-duplicated content that could be consolidated.

- **Evidence-label rules** are currently in `copilot-instructions.md` + implicitly in `traceability.instructions.md`. The lab's `shared/references/evidence-rules.md` is a single canonical home. In production, keep the current structure (both files have reasons to exist); do not consolidate unless the skills pattern is adopted.
- **`Required next:` format** — a minimum form in `copilot-instructions.md`, a full form in `traceability.instructions.md`. The dual-location is deliberate (chat-only answers may not have `traceability.instructions.md` loaded). Keep.
- **Workflow steps across prompts** — `analyze-change`, `document-program`, `project-analysis`, `revalidate-analysis` all delegate to the agent and share progressive context gathering, impact classification, and existing-analysis handling. In production, this is handled by delegation ("Follow the cobol-analyst agent"). The lab's answer is skills; production's answer is one agent. **No merge needed in production.**

## Do Not Migrate

Components where the skills pattern adds complexity without benefit.

- **`log-anomaly`** — single-purpose, called infrequently, output is a well-defined anomaly entry. Converting it adds a skill folder plus a template without reducing cognitive load. Keep as a production prompt.
- **The French translation table** — a reference table, not a workflow. Already optimal.
- **The `applyTo` glob patterns** — Copilot's auto-attachment mechanism. The lab bypasses it via explicit `SKILL.md` reads. Converting the production `applyTo` logic to lab-style on-demand reads loses an existing convenience without a clear win.

## Safe Migration Sequence

If the team decides to adopt the skills pattern after this evaluation, migrate in this order to minimize risk:

### Stage 1 — Validate the lab against real Copilot runs

Before migrating anything:
- Run the three lab prompts (`/analyze-program`, `/impact-analysis`, `/generate-documentation`) side by side with the production prompts on 3–5 representative tasks.
- Measure context size (loaded lines, token percentage), output fidelity (does the file have the same evidence quality?), and failure modes (routing errors, missed escalations).
- If the lab's progressive-disclosure claims hold empirically, proceed. If not, stop here.

### Stage 2 — Convert one domain checklist as a skill-local reference

Pick the most-used checklist (likely COBOL). Create `.github/skills/cobol-analysis/references/cobol-rules.md` as the production checklist's skill-equivalent. Keep `simple-agents/.github/instructions/cobol.instructions.md` in place. Have the lab reference the skill-local version; have production continue using the `simple-agents/.github/` version. Observe for a sprint.

### Stage 3 — Convert the `impact-analysis` workflow

The `impact-analysis` skill is the most self-contained in the lab. Introduce a production `/impact-analysis` prompt that invokes the skill (via a lab-aware agent). Keep the existing `/analyze-change` prompt. Users can choose between them. Observe for a sprint.

### Stage 4 — Convert prompts to thin wrappers

Once the orchestrator + skills pattern is stable, convert `/document-program` and `/analyze-change` to thin wrappers. The production `cobol-analyst` agent is now ~40 lines (routing only); skill files absorb the rest.

### Stage 5 — Retire or shrink the monolithic agent

The last stage: with all workflows now in skills, the `cobol-analyst` agent file becomes a thin orchestrator. The remaining instructions files consolidate: `copilot-instructions.md` stays global; `french.instructions.md` stays on-demand; `traceability.instructions.md` + `analysis-output.instructions.md` + `project-output.instructions.md` are referenced by `documentation-generation` rather than loaded independently.

### Rollback at any stage

Each stage leaves production functional. If any stage produces regressions, roll back by reverting the stage's commits. The lab remains available for continued evaluation.

## Decision point

Right now, with Stage 1 not yet done, the recommendation is **do not migrate**. The lab is a working design artifact and a credible alternative, but adoption without Stage 1 validation is premature. The production implementation is well-understood, well-documented, and performing adequately after the recent optimization passes.

The lab's biggest value today is **as a design document**, not a replacement: it names the next-generation architecture, documents the trade-offs, and gives the team an executable prototype to validate when the moment is right.
