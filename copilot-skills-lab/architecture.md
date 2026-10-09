# Architecture — copilot-skills-lab

Technical description of how the skills-based pattern is organized and how a request flows through it. For the "why" and the evaluation, see `GUIDE.md`. For a walkthrough of a single skill, see `skills/cobol-analysis/SKILL.md`.

## Layers

Six layers, each with a distinct role:

```
┌─────────────────────────────────────────────────────┐
│ 1. Prompt         Copilot slash command             │
├─────────────────────────────────────────────────────┤
│ 2. Orchestrator   Thin agent that routes            │
├─────────────────────────────────────────────────────┤
│ 3. Skill          Workflow module (SKILL.md)        │
├─────────────────────────────────────────────────────┤
│ 4. Reference      Lazy-loaded knowledge             │
├─────────────────────────────────────────────────────┤
│ 5. Template       Reusable output structure         │
├─────────────────────────────────────────────────────┤
│ 6. Example        Concrete illustration (optional)  │
└─────────────────────────────────────────────────────┘
```

A prompt invokes the orchestrator. The orchestrator picks one or more skills. Each skill has its own small SKILL.md that names the references, templates, and examples it may need; the agent loads those on demand.

## Layer 1 — prompts

Thin Copilot Chat command definitions, one per high-level user intent:

| Prompt | Entry skill | Purpose |
|---|---|---|
| `/analyze-program` | `cobol-analysis` (or `jcl-analysis` if JCL) | Analyze a single COBOL program or JCL job |
| `/impact-analysis` | `impact-analysis` | Classify artifacts direct/indirect/potential for a change |
| `/generate-documentation` | `documentation-generation` | Produce an analysis-index.md or project set |

Each prompt is 15–30 lines: frontmatter + a one-paragraph description + "activate orchestrator with entry skill = X". No workflow in the prompt itself.

## Layer 2 — orchestrator agent

One file: `.github/agents/orchestrator.agent.md`. Role:

1. Parse the user's request.
2. Identify entry artifact(s) and content markers.
3. Activate the entry skill named by the prompt.
4. If the entry skill escalates (e.g., cobol-analysis finds an unresolved copybook and escalates to copybook-analysis), activate the next skill.
5. Collect each skill's output.
6. Produce the final consolidated chat answer per the global style rules (counts in chat, details in files).

The orchestrator is **thin** by design. It carries no domain knowledge. All domain reasoning lives in skills.

## Layer 3 — skills

A **skill** is a self-contained workflow module. Each skill lives in `skills/<name>/` with four parts:

```
skills/<name>/
├── SKILL.md          ← the only file always read when the skill activates
├── references/       ← lazy-loaded knowledge (read on demand)
├── templates/        ← output templates (read when producing output)
└── examples/         ← concrete illustrations (optional)
```

`SKILL.md` itself stays small — target 40–80 lines — and contains only:

- **Purpose** — one paragraph on what the skill does.
- **Trigger conditions** — when the orchestrator should activate it.
- **Execution steps** — the ordered workflow, with conditional reference reads.
- **References, templates, examples** — explicit paths.

The lab ships five skills: `cobol-analysis`, `copybook-analysis`, `jcl-analysis`, `impact-analysis`, `documentation-generation`. Each is described in its own `SKILL.md`.

## Layer 4 — references

Each skill's `references/` folder holds Markdown files that answer "what are the rules" or "how do I resolve X". They are:

- **Not loaded by default.** The SKILL.md says "If condition, read: references/x.md".
- **Independent.** Each reference is self-contained; it does not require others loaded first.
- **Small.** 30–100 lines each. If a reference grows beyond that, split it.

Example — `skills/cobol-analysis/references/call-resolution.md` describes how to resolve a `CALL` statement: static vs dynamic, literal vs variable, with examples of how to cite each case. The reference is read only when the skill actually encounters a CALL.

Two tiers of references exist:

- **Skill-local** — `skills/<name>/references/*.md`. Specific to one skill.
- **Shared** — `shared/references/*.md`. Used by multiple skills. Contains cross-cutting rules: evidence model, no-fabrication, security.

Plus a repo-wide layer:

- **Root** — `references/*.md`. The glossary, rule summaries, and documentation standards. Stand-alone reference material a reader can consult without entering a skill.

## Layer 5 — templates

Templates define the structure of outputs. Two tiers:

- **Skill-local** — `skills/<name>/templates/*.template.md`. Specific to one skill (e.g., the per-program documentation template owned by documentation-generation).
- **Shared** — `shared/templates/*.md`. The finding format and the `Required next:` format, both inherited verbatim from the production implementation to keep output comparable.

Templates are **read only when writing output**. They are not part of the skill's reasoning phase.

## Layer 6 — examples

Each skill has one example file (`examples/example-*.md`) that shows a concrete input and the output the skill produced. Examples are **illustrative, not authoritative** — they are not rules the agent follows. A new user reads them to understand what a skill does; the agent does not consult them during a run unless the user explicitly asks for a worked example.

## Progressive disclosure in practice

The core design principle, implemented as a filesystem shape:

- The orchestrator loads only `orchestrator.agent.md` and the invoked prompt.
- The entry skill loads only `SKILL.md`.
- References, templates, and other skills load **only when the SKILL.md tells the agent to**.

Example run of `/analyze-program ZZPROG1`:

1. Orchestrator and prompt load. (~70 lines of context.)
2. Entry skill `cobol-analysis/SKILL.md` loads. (~60 lines.)
3. The agent reads ZZPROG1's raw source.
4. The source contains `EXEC SQL`. SKILL.md says: "If `EXEC SQL` present, read `shared/references/db2-conventions.md`." The agent reads that reference (40 lines).
5. The source contains `COPY ZZCUST01`. SKILL.md says: "If a referenced copybook is not yet analyzed, activate `copybook-analysis`." The orchestrator activates it. `copybook-analysis/SKILL.md` loads (~50 lines).
6. When writing output, cobol-analysis says: "Use template `skills/cobol-analysis/templates/program-doc.template.md` and the finding format at `shared/templates/finding-format.md`." Those load (~60 lines).
7. Shared `shared/references/evidence-rules.md` loads once (~40 lines) because every skill cites `Confirmed`/`Inference`/`Unknown`.

Total context: ~320 lines, selected by the content of the request. Compare the production approach, which loads the full agent (~130 lines) + the applicable domain checklist (~30 lines) + analysis-output (~130 lines) + traceability (~130 lines) + the prompt file (~40 lines) ≈ 460 lines on a comparable run, with less sensitivity to the request content.

## Escalation between skills

Skills can activate other skills by returning a signal to the orchestrator. The signal names the next skill and the artifact to pass. For example:

- `cobol-analysis` finds an unanalyzed copybook → signals `copybook-analysis` with the copybook member name.
- `cobol-analysis` finds a job that invokes this program → signals `jcl-analysis` with the job name (only if the current task benefits from JCL context).
- Any skill that produces findings → signals `documentation-generation` with the output artifacts to write.
- `/analyze-program` on a change-impact question → signals `impact-analysis` after the entry skill completes.

Escalation is **opt-in**. A skill does not blindly chain to another; it chains when its workflow explicitly needs the output of another skill. This keeps the context cost proportional to the task.

## Shared evidence model

Every skill labels its claims identically. The definitions live in `shared/references/evidence-rules.md`:

- `Confirmed` — directly evidenced in raw source read during this run; citation required.
- `Inference` — reasoned from evidence, from an earlier analysis, from documentation, or from a user statement. Carries 0–100 confidence.
- `Unknown` — not determinable. Comes as `Unknown (not analyzed)` or `Unknown (assumed: …)`.

This is the same model as the production approach; skills do not vary from it. See `shared/references/evidence-rules.md`.

## Human checkpoints

Preserved from the production design:

- **Empty prompt input** → ask what to analyze.
- **Multiple matching earlier analyses** → list and ask.
- **Existing dependency analysis** → ask whether to reuse as Inference or re-read source.

The orchestrator does not add new checkpoints. Skills do not add new checkpoints. Checkpoints only arise where the current design has them.

## Output location and shape

Identical to the production approach:

- Output root: user-given path → existing matching `analysis-index.md` → fallback `analysis/<slug>/`.
- Files: `analysis-index.md`, `programs/<MEMBER>.md`, `jobs/<JOB>.md`, project set `01`–`07` as appropriate.
- Chat answer: output root path, counts, overall confidence, `Required next:`.

The point of the lab is to change *how the agent works internally*, not *what the user sees*.

## What is explicitly out of scope

- **Migration tooling.** No scripts to convert `simple-agents/.github/` to this structure.
- **Automated validation.** No tests or linters for skills.
- **Multi-agent coordination.** Only one orchestrator; it drives skills sequentially.
- **Dynamic skill registration.** Skills are known at design time; the orchestrator reads them from a fixed list.
- **Caching or memoization.** Each run reads what it needs; no persistent cache across runs.

See `GUIDE.md` for the evaluative discussion of this architecture — strengths, weaknesses, risks, and the question of whether to migrate.
