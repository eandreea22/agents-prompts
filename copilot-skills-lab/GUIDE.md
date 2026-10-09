# Guide: the skills-based architectural pattern

This guide explains the skills-based architectural pattern used in `copilot-skills-lab/` and compares it to the "simple agents" pattern used in production (snapshot in `../simple-agents/`, companion guide at `../simple-agents/GUIDE.md`).

For the technical mechanics — layers, escalation, progressive disclosure in practice — see `architecture.md`. This document focuses on the pattern itself: why it exists, what it changes, where it helps, and where it may not.

---

## 1. In one paragraph

Instead of one large agent that carries the entire workflow, the lab splits the workflow into **small skills**. Each skill is a self-contained Markdown module with a clear purpose, trigger conditions, and execution steps. Knowledge the skill may need — rules, reference material, templates — lives next to the skill but is **loaded only when the workflow requires it**. A thin orchestrator agent decides which skill to activate based on the request content; skills can escalate to each other when their workflow needs cross-domain help. The point is **progressive disclosure**: the agent reads only what the current question actually needs, not a monolithic agent file with every rule up front.

---

## 2. The core design principles

Six principles shape the pattern. All six come from `task.md` Phase 4 and are enforced throughout the lab.

### 2.1 Small core skills

Each `SKILL.md` is 40–80 lines. It contains only purpose, trigger conditions, execution steps, and references to external material. Large knowledge bases do not live inside `SKILL.md` — they live in sibling `references/` files that are loaded only when the skill's workflow needs them.

Why: the SKILL.md is read every time the skill activates. The references are read only when the workflow branches into their topic.

### 2.2 Separate workflow from knowledge

- **Skills** describe *what to do* and *when to do it*.
- **References** describe *the rules* — COBOL conventions, JCL semantics, copybook layout rules, documentation standards.
- **Templates** describe *output structure*.
- **Examples** illustrate *what a run looks like*.

A reader looking for "how do I resolve a dynamic CALL in COBOL?" opens `skills/cobol-analysis/references/call-resolution.md`. A reader looking for "when does the agent read that reference?" opens `skills/cobol-analysis/SKILL.md`. The two questions are answered in different files.

### 2.3 Progressive disclosure

Nothing is preloaded. The orchestrator loads the agent file and the prompt file. The entry skill loads its `SKILL.md`. From there, every reference, template, and sibling skill is read **only if the workflow explicitly calls for it**.

Example: `skills/cobol-analysis/SKILL.md` contains lines like `If the program contains EXEC SQL, read: shared/references/db2-conventions.md`. Programs without `EXEC SQL` never pay that reading cost.

### 2.4 Explicit execution branches

Skills name the branches in their workflow explicitly. Each branch names the reference or sibling skill it needs. This makes the workflow auditable: a reviewer can read a `SKILL.md` and see every path the agent could take, with the knowledge each path requires.

### 2.5 Strong terminology

Concepts are introduced only when they improve consistency: *evidence-first*, *source of truth*, *dependency trace*, *impact radius*, *execution path*, *progressive disclosure*, *human-in-the-loop*, *vertical slice*. These terms appear in `SKILL.md` and references, where they shape behavior. They are not sprinkled through documentation for style.

### 2.6 Human checkpoints only where they matter

Confirmation steps appear only when a user decision would materially change the result (empty prompt input, multiple candidate analyses, dependency reuse). Skills do not add chatter.

### 2.7 Context efficiency

Prefer references over duplication. Prefer modular workflows over monolithic prompts. Prefer reusable components over repeated instructions. Keep instruction sets small while maintaining reliability.

This is the operational consequence of the first six principles.

---

## 3. The six layers

Repeated from `architecture.md` because it's load-bearing for the rest of this guide:

1. **Prompt** — Copilot slash command. Thin: ~20 lines.
2. **Orchestrator agent** — routes requests to skills. Thin: ~40 lines.
3. **Skill** (`SKILL.md`) — workflow module. Small: ~50 lines.
4. **Reference** — lazy-loaded knowledge. Medium: 30–100 lines each.
5. **Template** — output structure. Small-to-medium: 20–60 lines each.
6. **Example** — concrete illustration. Optional. Medium: 50–100 lines.

Each layer has a distinct role. A reviewer can learn the pattern by reading one file per layer in ~30 minutes.

---

## 4. A worked example — how a request flows

Request: `/analyze-program ZZPROG1`.

1. **Prompt loads** (`.github/prompts/analyze-program.prompt.md`). Says: activate orchestrator, entry skill = `cobol-analysis`.
2. **Orchestrator loads** (`.github/agents/orchestrator.agent.md`). ~40 lines of routing rules.
3. **Entry skill loads** (`skills/cobol-analysis/SKILL.md`). ~60 lines. Lists trigger conditions, execution steps, and reference pointers.
4. The agent reads **ZZPROG1's raw source** from the workspace.
5. **Marker detection.** The source contains `EXEC SQL`. SKILL.md says: "If `EXEC SQL`, read `references/embedded-exec.md`." The agent reads it.
6. **Copybook reference.** The source has `COPY ZZCUST01`. SKILL.md says: "For each referenced copybook, if an analysis file exists, offer reuse (per `shared/references/evidence-rules.md`); otherwise activate `copybook-analysis`." The agent asks the user; user says "re-read source". The orchestrator activates `copybook-analysis` with ZZCUST01.
7. **Child skill runs.** `copybook-analysis/SKILL.md` loads, reads ZZCUST01's layout, returns a short result.
8. **Documentation generation.** The parent skill (cobol-analysis) now has everything it needs. SKILL.md says: "Produce output using `documentation-generation`." The orchestrator activates documentation-generation.
9. **Templates load.** `documentation-generation/SKILL.md` loads, then reads `templates/analysis-index.template.md` and `templates/finding.template.md` only when it actually starts writing.
10. **Shared evidence rules.** `shared/references/evidence-rules.md` loads once — every skill cites `Confirmed`/`Inference`/`Unknown`.
11. **Output written.** `analysis-index.md` + `programs/ZZPROG1.md`.
12. **Chat answer.** Output root path, counts, confidence, `Required next:`. No restatement of file content.

Context cost at the end: ~320 lines of instruction (orchestrator + 3 skills + 4 references + 1 template + shared evidence rules), plus the actual source files read. If the request had been simpler (no `EXEC SQL`, no copybook), the embedded-exec and copybook-analysis layers would never have loaded.

---

## 5. What stays identical to the simple-agents approach

The lab deliberately preserves the properties that make the production implementation trustworthy:

- **The evidence model** — `Confirmed` / `Inference` / `Unknown` with 0–100 confidence scores and a one-line justification. Identical. See `shared/references/evidence-rules.md`.
- **No fabrication** — same prohibitions. See `shared/references/no-fabrication.md`.
- **`Required next:` format** — same minimum and full formats. See `shared/templates/required-next-format.md`.
- **Finding format** — same five fields. See `shared/templates/finding-format.md`.
- **Provenance record** — same eight columns.
- **Traceability chain** — same column order.
- **Output file structure** — same `analysis-index.md`, same per-program/per-job files, same project-set `01`–`07`.
- **Chat answer structure** — same at-a-glance signals + action items, same "no restating files in chat" rule.
- **French-language rule** — same conditional: French request → French response using canonical translations.
- **State in files, not in agent memory** — same core invariant. The lab moves what's in the agent file around; it does not change where state lives.

Side-by-side comparison is fair precisely because outputs are shape-identical.

---

## 6. What changes

The *internals* of how the agent gets to the output.

### Monolithic agent → thin orchestrator + skills

The production `cobol-analyst` agent is a single ~130-line file. Every run loads all of it. The lab splits that into:

- Orchestrator (~40 lines, always loaded).
- Entry skill (~60 lines, always loaded for a given prompt).
- Child skills (loaded only when escalated to).

For simple requests, the lab loads less. For complex requests, the lab loads roughly the same as the current approach plus a small orchestrator overhead.

### Rules inline in instruction files → rules in references loaded on demand

The production approach reads `analysis-output.instructions.md` and `traceability.instructions.md` on every run that writes output — ~260 lines together. The lab splits those into smaller references loaded only when the current step touches them. For example, the provenance record is loaded only when the agent is about to write a Sources table.

### Domain checklists auto-attached → skills with explicit workflows

The production design routes to `cobol.instructions.md` / `jcl.instructions.md` / etc. by content marker, but each checklist is attached as a whole. The lab recasts each domain as a skill with its own workflow, so the agent does not load (for example) the full JCL checklist when analyzing a pure COBOL program.

### Prompts carry workflow steps → prompts carry nothing but routing

Production prompts are 30–60 lines each with their own numbered steps. Lab prompts are ~20 lines: "activate orchestrator, entry skill = X". The workflow lives in skills.

---

## 7. Strengths

- **Scales to more domains without bloating the agent.** Add a new skill folder; register it with the orchestrator. The agent file doesn't grow.
- **Lazy loading is explicit.** You can trace what gets loaded under what conditions by reading the skills. No implicit `applyTo` guessing.
- **Each layer has one job.** Reviewers can audit the pattern by reading one file per layer.
- **Skills can be versioned independently.** A refined COBOL rule set affects only `skills/cobol-analysis/`.
- **Easier to add specialized sub-workflows.** For example, a new `cobol-restructure-analysis` skill alongside `cobol-analysis` doesn't require touching the main agent.
- **Natural fit for cross-cutting concerns.** The evidence model, finding format, and `Required next:` format live in `shared/` and are referenced by every skill without duplication.
- **Progressive disclosure saves tokens on simple requests** — a program with no `EXEC SQL`, no copybooks, no JCL callers loads nothing beyond the entry skill.

---

## 8. Weaknesses and risks

The lab's structural improvements come with real costs. The honest ones:

- **Orchestration overhead.** Every run pays the orchestrator and prompt loading cost (~70 lines). On very simple requests the simple-agents approach can be lighter because the agent file subsumes the orchestrator's role.
- **Routing is a new failure mode.** The orchestrator can route wrong (pick the wrong entry skill; fail to escalate when it should; over-escalate when it shouldn't). This is an entire class of bugs the production design cannot have.
- **Progressive disclosure depends on agent discipline.** The agent must respect "read reference X only if condition Y". If Copilot's agent runtime pre-fetches or caches aggressively, the saving disappears. Lab behavior with a real Copilot agent is not yet validated.
- **More files, more cognitive overhead.** The production design has ~17 files total. The lab has ~50. For a reader learning the system for the first time, that is more surface area.
- **Cross-skill consistency requires discipline.** With five independent skills, two skills can drift (e.g., one calls a provenance field `Mainframe source`, another calls it `Dataset source`). The production approach has one source of truth per rule.
- **Escalation can under-explore.** A skill may fail to escalate because its workflow doesn't name the escalation condition precisely enough. The production approach — "the agent carries the full workflow" — makes under-exploration less likely because every rule is in scope at all times.
- **Harder to onboard new maintainers.** A one-afternoon read of the production files gives a full picture. The lab requires understanding the layer pattern plus five skills plus shared references.
- **Testing is harder.** Validating that every skill reaches the same evidence contract requires per-skill verification, not one agent-wide pass.
- **Possible duplication of knowledge.** If two skills both need "how to resolve a JCL symbolic", the knowledge may end up in both skills' references instead of in one shared place. The lab mitigates this with `shared/references/` but relies on discipline.

The lab is not a Pareto improvement over the production approach. It is a different point in a design space.

---

## 9. When to prefer this pattern

- You expect to add **many** workflows over time (ten-plus prompts, five-plus distinct domains).
- You need **independent versioning** of components — e.g., the COBOL checklist and the JCL checklist evolve on different cycles.
- Your users invoke specialized sub-workflows frequently and would benefit from clear skill boundaries.
- You have the discipline to maintain cross-skill consistency without a central agent file.
- Context cost on simple requests is a problem you cannot solve any other way.

---

## 10. When to prefer the simple-agents pattern instead

- You have one tightly scoped domain with a shared workflow.
- You value **auditability over modularity**.
- Your workflow set is stable and unlikely to grow fast.
- You have few maintainers and prefer one agent file over five skill files.
- You cannot afford orchestration-routing bugs.

The decision belongs in `migration/recommendations.md`, which concludes with a staged recommendation. This guide prepares the reader to understand that decision.

---

## 11. Honest open questions

- **Does Copilot's agent runtime actually honor "read reference X only if condition Y"?** The whole progressive-disclosure claim rests on this. Not validated end-to-end in this repository.
- **Can one orchestrator agent route correctly across five skills without introducing new failure modes?** Needs real runs to answer.
- **Does the context-cost advantage survive escalation?** On a complex multi-skill run, the lab may end up loading more than the production approach, not less.
- **Is cross-skill consistency maintainable long-term?** The pattern pushes discipline out from the agent to the maintainers. Whether that trade is net positive depends on team practices.

These questions are intentionally not answered here. They are the subject of the comparison in `migration/comparison.md` and the recommendations in `migration/recommendations.md`.

---

## 12. What to read next

- **`architecture.md`** — the technical mechanics.
- **`skills/cobol-analysis/SKILL.md`** — a canonical skill file.
- **`skills/cobol-analysis/references/call-resolution.md`** — a canonical reference file.
- **`shared/references/evidence-rules.md`** — the evidence model.
- **`migration/mapping.md`** — which existing file maps to what in the lab.
- **`migration/comparison.md`** — side-by-side evaluation.
- **`migration/recommendations.md`** — the migration decision tree.
- **`../simple-agents/GUIDE.md`** — the companion for the production approach.
