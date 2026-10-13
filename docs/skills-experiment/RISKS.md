# Risks and limitations — skills-experiment initiative

Risks that the user and future maintainers should be aware of. Grouped by category.

## GitHub Copilot compatibility

### R1 — Progressive disclosure not validated with a real Copilot agent

The lab's architecture rests on the claim that Copilot's agent runtime will respect lazy-load instructions like "If condition X, read reference Y". No end-to-end run has validated this against Copilot. Possible outcomes:

- **Best case:** Copilot honors the lazy reads; context cost drops as predicted.
- **Middle case:** Copilot reads some but not all references; partial savings.
- **Worst case:** Copilot pre-fetches aggressively and the context-size advantage disappears, leaving only the maintenance-pattern benefits.

Mitigation: `migration/recommendations.md` Stage 1 requires empirical validation before any production migration.

### R2 — The orchestrator-skill pattern is non-standard for Copilot

Copilot's native pattern is one agent per persona plus `.prompt.md` and `.instructions.md` files with `applyTo` matching. The orchestrator in the lab reads child `SKILL.md` files on demand, which is an unusual Copilot interaction. The agent runtime might not treat `SKILL.md` as first-class instruction content.

Mitigation: for a real deployment, the lab's `SKILL.md` files would likely need to be renamed to `.instructions.md` or `.prompt.md` with appropriate `applyTo` glob patterns, and the orchestrator's "activate skill" step would need to be rewritten as "read this instruction file". Not done because this is a design document, not a working deployment.

Update 2026-10-13: superseded by 13d605d. The lab now keeps skills in `.github/skills/<name>/SKILL.md`, the location VS Code 1.108.2 discovers when `chat.useAgentSkills` is on, with a router-table fallback when it is off ([ADDING-A-SKILL.md](../../copilot-skills-lab/ADDING-A-SKILL.md)). Not validated in the current environment.

### R3 — Two loadable rule sets (updated 2026-10-13)

Original risk (2026-10-08): the lab and the snapshot lived outside `.github/` and were inert. This no longer holds:

- Since 09c275c, `simple-agents/` is the production folder; Copilot loads `simple-agents/.github/` when `simple-agents/` is a workspace-folder root.
- Since 13d605d (branch `fix/skills-lab`), `copilot-skills-lab/` is an opt-in workspace folder with its own `.github/` (orchestrator agent, three prompts, five skills in `.github/skills/`). Copilot loads it when the lab folder is a workspace-folder root; skill discovery also needs `chat.useAgentSkills` (see [copilot-skills-lab/README.md](../../copilot-skills-lab/README.md)).

New risk: if both folders are added to one VS Code window, two conflicting rule sets load (Inference, 80). Mitigation: add exactly one of `simple-agents/` or `copilot-skills-lab/` per window. Lab behavior in Copilot: Not validated in the current environment.

## Design risks

### R4 — Routing failure modes

With a thin orchestrator, routing is a new failure mode:

- **Wrong entry skill** — orchestrator picks `cobol-analysis` when the subject is actually a JCL file, or vice versa. Partial safeguard: content markers.
- **Missed escalation** — a skill fails to escalate when it should. Example: `cobol-analysis` encounters a copybook with unusual layout and does not escalate to `copybook-analysis`. The result is a less complete analysis.
- **Over-escalation** — a skill escalates unnecessarily, loading more context than needed.

The production design cannot have these: one agent carries the whole workflow.

### R5 — Cross-skill drift

Five independent skills can drift from each other. Examples:

- Skill A calls a field `Mainframe source` in its provenance; skill B calls it `Dataset source`.
- Skill A requires a label on every claim; skill B silently omits labels on dependencies.
- Shared format definitions in `shared/` are updated but one skill continues to use an older local copy.

Mitigation: cross-skill consistency is enforced only by convention. The production design has one agent, one source of truth per rule, no drift.

### R6 — Context cost on complex runs

On simple requests, the lab loads less than production. On complex requests that trigger multiple escalations, the lab may load **more** — because the orchestrator + each activated skill + their references accumulate.

Realistic worst case: a `/analyze-program` on a program with CICS + DB2 + MQ + 5 copybooks might load:
- orchestrator (~40 lines)
- analyze-program prompt (~30 lines)
- cobol-analysis SKILL (~70 lines)
- cobol-rules reference (~70 lines)
- call-resolution reference (~70 lines)
- embedded-exec reference (~140 lines)
- copybook-analysis SKILL for each unanalyzed copybook (~60 lines × 5 = 300 lines)
- documentation-generation SKILL (~70 lines)
- shared/ templates and references (~200 lines combined)
- Total: ~1000 lines

Production for the same request:
- copilot-instructions (~95 lines)
- cobol-analyst agent (~130 lines)
- analyze-change or document-program prompt (~45 lines)
- cobol.instructions.md (~37 lines)
- db2.instructions.md (~30 lines)
- cics.instructions.md (~29 lines)
- mq.instructions.md (~27 lines)
- analysis-output.instructions.md (~117 lines)
- traceability.instructions.md (~130 lines)
- Total: ~640 lines

On this scenario, production is leaner. The lab's advantage is on *simple* requests; it is a trade-off, not a universal win.

### R7 — Maintenance burden grows with the number of skills

Each new skill adds a SKILL.md + references + template + example. Five skills already produce ~30 files for the active layer. Doubling to ten skills roughly doubles that. The production design does not grow in the same way: a new domain adds one `*.instructions.md` file and one row in the marker table.

Mitigation: convert to skills only when the gains (per-domain versioning, reuse) justify the overhead. See `migration/recommendations.md` Convert Later.

## Content risks

### R8 — Examples are synthetic

Every example (`skills/*/examples/example-*.md`) uses `ZZ…` prefixed synthetic member names. They illustrate what the skill does but have not been run against real COBOL. Treat them as educational, not canonical.

### R9 — Lab references may drift from `simple-agents/.github/` content

If `simple-agents/.github/instructions/cobol.instructions.md` is updated (e.g., a new check added), the lab's skill references and `shared/` files will not auto-update. Lab content is written independently, not generated from `simple-agents/.github/`.

Mitigation: treat `simple-agents/.github/` as the production source of truth and periodically reconcile the lab, which is opt-in and runnable as its own workspace folder since 13d605d.

### R10 — Snapshot staleness (closed)

Originally `simple-agents/` was a point-in-time copy of the root `.github/` that could diverge. Closed by 09c275c: the root `.github/` moved into `simple-agents/.github/` and the flat copies were removed, so there is one production copy and no snapshot.

## Process risks

### R11 — This evaluation is not a decision

The initiative deliberately stops at *producing design artifacts*. The user has not committed to migrate. The lab is opt-in only (its own workspace folder), not a replacement for `simple-agents/`. `migration/recommendations.md` explicitly recommends validating with real Copilot runs before any migration.

If the lab is adopted later, treat `recommendations.md` Safe Migration Sequence as the plan. Stages 2–5 depend on Stage 1 validation.

### R12 — Deferred validation

Several validation steps in `TASKS.md` → Deferred are user-driven and cost time:

- Live Copilot runs of the three lab prompts on 3–5 real tasks.
- Side-by-side token measurement.
- Fidelity checks: do lab outputs match production outputs in evidence quality?

Without these, adoption cannot be reasoned about empirically.

## Summary

The lab is a **design artifact**, not a production replacement. The dimensions where it may outperform the current approach (reuse, per-skill versioning, context on simple requests) are contingent on behavior that has not been validated. The production implementation remains the default; the lab exists so the team can evaluate when the moment is right.
