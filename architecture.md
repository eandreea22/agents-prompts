# Architecture - the COBOL analysis skills set

Technical description of how this repository is organized and how a request flows through it. For the rationale and evaluation, see [GUIDE.md](GUIDE.md). For the verified VS Code 1.108.2 facts, see [docs/research.md](docs/research.md). For extending it, see [ADDING-A-SKILL.md](ADDING-A-SKILL.md).

All paths below are relative to the repository root, which is the workspace folder you open.

## Layers

```
┌─────────────────────────────────────────────────────┐
│ 0. Global rules   .github/copilot-instructions.md   │
├─────────────────────────────────────────────────────┤
│ 1. Prompt         Copilot slash command             │
├─────────────────────────────────────────────────────┤
│ 2. Orchestrator   Router table = skill registry     │
├─────────────────────────────────────────────────────┤
│ 3. Skill          .github/skills/<name>/SKILL.md    │
├─────────────────────────────────────────────────────┤
│ 4. Reference      Skill-local or shared/, on demand │
├─────────────────────────────────────────────────────┤
│ 5. Template       Writer skill only                 │
├─────────────────────────────────────────────────────┤
│ 6. Example        Concrete illustration (optional)  │
└─────────────────────────────────────────────────────┘
```

A request reaches the orchestrator (directly or through a prompt). The orchestrator picks **one** skill. The skill's steps name the references, checklists and templates it may need; the agent reads those on demand.

## Layer 0 - global rules

`.github/copilot-instructions.md` (80 lines or fewer) is attached to every request in the workspace folder: scope, evidence labels with confidence bands, no-fabrication summary, fixed wording, task language, security, style. Detail lives in `shared/`; the file points there. Inference (70): in a multi-root window it may not be attached for this repository's root, so the orchestrator reads it with `readFile` first when it is missing.

## Layer 1 - prompts

| Prompt | Entry skill | Writes files |
|---|---|---|
| `/analyze-program` | `cobol-analysis`, `copybook-analysis` or `jcl-analysis` by content | no |
| `/impact-analysis` | `impact-analysis`, then writes through `documentation-generation` | yes |
| `/plan-tests` | `test-planning` derives the plan, then `documentation-generation` writes under `tests/` | yes |
| `/generate-documentation` | `documentation-generation`; content skills re-validate | yes |
| `/generate-ctd` | the read-only skills gather evidence, then `documentation-generation` writes `ctd.md` | yes |
| `/retro-start`, `/retro-continue` | `trace-dependencies` (and `knowledge-consolidation` for the document phases), then `documentation-generation` writes under `retro/<APP>/` | yes |
| `/retro-status` | none: reads `retro/<APP>/` and reports | no |
| `/consolidate-documents` | `knowledge-consolidation` organises a folder of documents, then `documentation-generation` writes the set under `retro/<APP>/` | yes |

Each prompt selects `agent: orchestrator`. Confirmed ([research](docs/research.md#context-references-and-markdown-links-eager-link-finding)): Markdown links in a prompt file are attached eagerly, so a prompt links at most one `SKILL.md` and names others as backticked paths.

## Layer 2 - orchestrator

`.github/agents/orchestrator.agent.md`, tools `read`, `search`, `edit`, `todo`. Rules:

1. Read workspace sources freely. Read `.github/` and `shared/` files only through the router or a skill's References; they are never evidence, and never output but for the one exception in the write guard below.
2. Pick one skill per request from the router table. If two are needed, state the plan in the todo list and run them one at a time on the user's say-so. If the request is ambiguous, ask one question.
3. If skills are listed in `<skills>`, use them; otherwise `readFile` the router path.
4. Never write unless the `documentation-generation` write guard passes.

Router table (the single skill registry; adding a skill = adding one row):

| Problem | Skill |
|---|---|
| What a COBOL program does / review it | `.github/skills/cobol-analysis/SKILL.md` |
| Copybook/DCLGEN layout | `.github/skills/copybook-analysis/SKILL.md` |
| JCL job/PROC flow | `.github/skills/jcl-analysis/SKILL.md` |
| Change impact / who uses X | `.github/skills/impact-analysis/SKILL.md` |
| Which tests to run, test data or test file preparation | `.github/skills/test-planning/SKILL.md` |
| Write or revalidate analysis files | `.github/skills/documentation-generation/SKILL.md` |

## Layer 3 - skills

```
.github/skills/<name>/
├── SKILL.md      read when the skill is chosen
├── references/   skill-local knowledge, read on demand
├── templates/    documentation-generation only
└── examples/     illustrative runs, not rules
```

Discovery (Confirmed, 1.108.2): with `chat.useAgentSkills` on, Copilot scans `.github/skills/<dir>/SKILL.md`, reads only `name` and `description`, injects a `<skills>` list, and the model reads the chosen file with `readFile`. Agent mode and `readFile` are required. With the flag off, the router table gives the same paths (router fallback).

Contract: frontmatter `name` (= folder) and `description` only; description "Use when ... Read-only; answers in chat. Do not use for ... (use <skill>)"; body order Purpose, Inputs, Steps, Stop and ask points, Output (last line `Suggested next: <skill> - <reason>`), References, Hard constraints; 120 lines or fewer. Full contract: [ADDING-A-SKILL.md](ADDING-A-SKILL.md#the-contract-in-one-screen).

| Skill | Mode | Reads on demand |
|---|---|---|
| `cobol-analysis` | read-only | `cobol-rules.md`, `call-resolution.md`; `shared/checklists/{db2,cics,mq,vsam}.md` by marker; `shared/references/edge-types.md` |
| `copybook-analysis` | read-only | `layout-rules.md`; the COPY and nested-COPY part of `shared/references/edge-types.md` |
| `jcl-analysis` | read-only | `jcl-rules.md`, `dataset-tracking.md`, `condition-handling.md`; `shared/checklists/vsam.md` for IDCAMS |
| `trace-dependencies` | read-only | `batch-extraction.md`, `jcl-symbolics-utilities.md`, `graph-assembly.md` (batch mode only); `shared/references/edge-types.md`; `shared/templates/retro-code-rows.md` |
| `impact-analysis` | read-only | `impact-classes.md`, `dependency-trace.md` (chain only); "Reverse lookups" of `shared/references/dependency-search.md`; `shared/references/edge-types.md`; `shared/templates/finding-format.md` |
| `test-planning` | read-only | `test-scenarios.md`, `test-data-rules.md`; what `impact-analysis` established for dependencies, never re-derived here |
| `documentation-generation` | writer | `output-structure.md`, `provenance.md`, `templates/*.template.md`, `shared/templates/finding-format.md`; `references/ctd-rules.md` and `templates/ctd.template.md` only for `Set type: ctd`; the four test templates only when test planning produced content |

All eight also reference `shared/references/evidence-rules.md`, `shared/references/no-fabrication.md`, `shared/references/workspace-inputs.md` and `shared/templates/required-next-format.md`. The task language rule is in `.github/copilot-instructions.md`, so it reaches every skill; `shared/references/language.md` (what is written in the selected language, what stays English, and the glossary) is referenced by `documentation-generation`, which writes the prose.

## Layer 4 - references

- **Skill-local** - `.github/skills/<name>/references/*.md`. Used by one skill only.
- **Shared** - `shared/references/` (cross-skill rules), `shared/checklists/` (DB2, CICS, MQ, VSAM), `shared/terminology/` (glossary). A rule used by two or more skills lives here and is referenced, never copied.

Each reference is self-contained and 150 lines or fewer. Skills cite them as backticked repository-root-relative paths, never as Markdown links, so nothing is attached eagerly.

## Layer 5 - templates

Only `documentation-generation` has `templates/` (program, copybook, job, impact, analysis-index, `ctd.template.md` for a CTD, and `test-plan.template.md`, `test-case.template.md`, `test-data-prep.template.md`, `io-validation.template.md` for the test outputs). The shared formats every skill emits are in `shared/templates/`: `required-next-format.md` and `finding-format.md`. Templates are read only when writing.

## Layer 6 - examples

One `examples/example-01-*.md` per skill shows an illustrative run with synthetic `ZZ` names. Examples are not rules and are not read during a run unless the user asks.

## Progressive disclosure in practice

Run of "explain ZZBILL01":

1. Global rules attached; orchestrator body loaded.
2. Router (or `<skills>` list) selects `cobol-analysis`; its `SKILL.md` is read.
3. ZZBILL01's raw source is read per `shared/references/workspace-inputs.md`.
4. `EXEC SQL` present: `shared/checklists/db2.md` is read. No `EXEC CICS`: the CICS checklist is not.
5. `COPY` and `CALL` statements are listed via `shared/references/edge-types.md`.
6. Evidence rules and the `Required next:` format are applied.
7. Chat answer ends with `Suggested next:`. Nothing is written.

## Skill-to-skill handoff

Skills do not activate each other. Each skill ends with one `Suggested next: <skill> - <reason>` line. Examples:

- `cobol-analysis` sees `COPY ZZCUST01` -> suggests `copybook-analysis`.
- `jcl-analysis` sees `EXEC PGM=ZZBILL01` -> suggests `cobol-analysis`.
- `test-planning` has derived a plan -> suggests `documentation-generation` to write it under `tests/`.
- Any skill, when the user wants files -> suggests `documentation-generation`.

The orchestrator does not run the suggestion unprompted. The only exception is a prompt's declared pipeline, for example `/impact-analysis` writing its result through `documentation-generation`.

## Write guard

`documentation-generation` is the only skill that writes. Its first step is the guard: proceed only when the invoking prompt declares `Writes files: yes` or the user explicitly asks to create, write, save, update or revalidate files. Otherwise answer in chat and stop.

`Confirm rule <ID>` and `Reject rule <ID>` are such an explicit request, and they take the one branch that writes outside an output root: a single appended entry in `.github/skills/jcl-analysis/references/jcl-local-rules.md`, the company JCL rules store. That run has no output root, writes no index and appends no version-history entry, and it touches no other file under `.github/`. `jcl-analysis` proposes the rule and never writes it, so the single-writer rule holds; what is narrowed is "`.github/` is never an output target", to exactly that one path. `.github/` remains never evidence, and a stored rule supports `Inference` at most, never `Confirmed`.

## Shared evidence model

Defined once in `shared/references/evidence-rules.md`: Confirmed (seen in raw source read in this run, with citation), Inference (reasoned, with 0-100 confidence), Unknown (not determinable; documentation gaps use `To be confirmed`).

## Output location and shape

Defined in `.github/skills/documentation-generation/references/output-structure.md`: output root resolution, `analysis-index.md`, `programs/<MEMBER>.md`, `copybooks/<MEMBER>.md`, `jobs/<JOB>.md`, `impact.md`, `traceability.md`, project set 01-06, and the conditional `resolved-questions.md`, `ctd.md` and `tests/` files. The JCL rules store is the one file written outside an output root; see the write guard above.

`tests/test-plan.md`, `tests/test-cases.md` and `tests/test-data.md` are additional and conditional: written only when `test-planning` produced content, normally through `/plan-tests`. `tests/io-validation.md` is written only when file-based testing is in scope. The plan itself is derived by the read-only `test-planning` skill; the writer renders it from the four test templates and adds no scenario, dataset or result of its own.

`ctd.md` (`Set type: ctd`) is additional and conditional: written only for a CTD request, it renders evidence the read-only skills already established, in six sections, per `.github/skills/documentation-generation/references/ctd-rules.md` and `.github/skills/documentation-generation/templates/ctd.template.md`. Its section headings follow the task language - the single, deliberate exception to English headings, stated and bounded in `ctd-rules.md`; every machine-read marker inside the document stays English.

## Out of scope

- Migration tooling and automated tests (static checks are listed in [ADDING-A-SKILL.md](ADDING-A-SKILL.md#static-validation)).
- Multi-agent coordination: one orchestrator, one skill at a time.
- Dynamic skill registration: the router table is edited by hand.
- Caching across runs.
