# Guide: the skills-based architectural pattern

This guide explains the skills-based pattern that this repository implements. It is the only implementation here. It replaced an earlier single-agent set - one large `cobol-analyst` agent with its own prompts - which remains in git history and, as design notes, under `docs/history/`.

For the technical mechanics (layers, routing, progressive disclosure in practice) see [architecture.md](architecture.md). To extend the set, see [ADDING-A-SKILL.md](ADDING-A-SKILL.md). This document focuses on the pattern itself: why it exists, what it changed, where it helps and where it may not.

---

## 1. In one paragraph

Instead of one large agent that carries the entire workflow, this repository splits the workflow into **small skills** stored as Agent Skills in `.github/skills/<name>/SKILL.md`. Each skill is a Markdown module with a clear purpose, a description that says when to use it and when not to, and numbered steps. Knowledge a skill may need (rules, checklists, templates) lives next to it or in `shared/` and is **read only when a step asks for it**. A thin orchestrator agent picks one skill per request from its router table, which is the single skill registry. Skills never run each other: each ends with a `Suggested next:` line and the user decides. The point is **progressive disclosure**: the agent reads only what the current question needs.

---

## 2. The core design principles

### 2.1 Small core skills

Each `SKILL.md` is 120 lines or fewer and follows a fixed order: Purpose, Inputs, Steps, Stop and ask points, Output, References, Hard constraints. Frontmatter holds only `name` and `description`, the two keys Copilot 1.108.2 reads. Large knowledge does not live in `SKILL.md`; it lives in `references/` files (150 lines or fewer each) read on demand.

Why: `SKILL.md` is read every time the skill is chosen. References are read only when the workflow branches into their topic.

### 2.2 Separate workflow from knowledge

- **Skills** describe *what to do* and *when*.
- **References and checklists** describe *the rules*: COBOL conventions, JCL semantics, layout rules, DB2/CICS/MQ/VSAM checklists.
- **Templates** describe *output structure*. Only the writer skill, `documentation-generation`, owns templates.
- **Examples** illustrate *what a run looks like*. They are not rules.

A reader asking "how do I resolve a dynamic CALL?" opens `.github/skills/cobol-analysis/references/call-resolution.md`. A reader asking "when does the agent read that reference?" opens `.github/skills/cobol-analysis/SKILL.md`.

### 2.3 Progressive disclosure

Two levels, both model-driven:

1. **Skill selection.** With `chat.useAgentSkills` on, Copilot lists every skill's `name` and `description`; the model reads only the matching `SKILL.md`. With the flag off, the orchestrator's router table does the same job.
2. **Conditional reads inside a skill.** Steps say "If <marker>, read `<path>`". Example: `.github/skills/cobol-analysis/SKILL.md` says to read `shared/checklists/db2.md` only if the program contains `EXEC SQL`. Programs without `EXEC SQL` never pay that cost.

### 2.4 Explicit execution branches

Each conditional step names the reference it needs. A reviewer can read a `SKILL.md` and see every path the agent could take, with the knowledge each path requires.

### 2.5 Disjoint triggers

Each description states "Use when ..." and "Do not use for ... (use <skill>)". The eight descriptions are written to be disjoint (see the table in [ADDING-A-SKILL.md](ADDING-A-SKILL.md#trigger-disjointness-table)). A live reverse lookup ("who uses X") for one question belongs only to `impact-analysis`, and extracting, storing and inverting edges across many members belongs only to `trace-dependencies`; writing files belongs only to `documentation-generation`.

### 2.6 Write guard and no automatic chaining

- Five skills are read-only and answer in chat.
- `documentation-generation` writes only when a prompt declares `Writes files: yes` or the user explicitly asks to write, save or update files, which includes `Confirm rule <ID>` (see 2.11).
- A skill ends with `Suggested next: <skill> - <reason>`. The orchestrator does not run it unprompted; a prompt's declared pipeline is the only exception.

### 2.7 The CTD is a render, not a new analysis

`Set type: ctd` writes a CTD - a technical design document meant for colleagues - to `ctd.md` in the output root, in six sections: Summary, Design, Data, Open points, Tests, Reference documents. It is the only output whose section headings follow the task language, because it is read by people and nothing in a later run anchors to them; every machine-read marker inside it still stays English.

Nothing in it is discovered by the writer. The read-only skills establish the evidence first and the writer renders what they established, under the same labels, citations and `Required next:` rules as every other set type. So a section with no evidence is omitted rather than filled, a needed-but-missing value is `To be confirmed`, Open points carries only items still open, and Tests never states a result the user did not report. Each program, copybook, job and file in scope gets a short entry by default; depth is produced only for an artifact the user names. That keeps the document proportional to the evidence actually gathered instead of forcing a deep analysis of everything in scope. Shape: `.github/skills/documentation-generation/templates/ctd.template.md`. Rules: `.github/skills/documentation-generation/references/ctd-rules.md`.

### 2.8 Human checkpoints only where they matter

Each skill has a short "Stop and ask points" section: no subject or an ambiguous subject, multiple candidate analyses, reuse of an earlier analysis. Skills do not add chatter.

### 2.9 Context efficiency

Prefer references over duplication: a rule used by two or more skills lives once in `shared/`. Keep each file inside its size budget.

### 2.10 Test planning reasons, the single writer renders

Deciding which tests a change needs is reasoning: which components the change can break, which scenarios cover them, which boundary and exceptional conditions the code actually handles, and what data each path requires. Writing `tests/test-plan.md` and its companions is rendering. The set keeps the two apart, as it does everywhere else: `test-planning` is read-only, answers in chat and ends with `Suggested next: documentation-generation`, which owns the four test templates and remains the only writer.

Two alternatives were rejected. Folding the reasoning into `documentation-generation` would make the renderer produce findings and widen its trigger from "the act of writing a named file" to a subject, weakening the one guard that stops it firing on every analysis request. A second skill that both plans and writes would break the single-writer rule and duplicate output-root resolution, the write guard and the version history, with no arbitration when two skills target the same root.

The boundary with `impact-analysis` matters as much: it stays the owner of live reverse lookups, so `test-planning` consumes the dependencies it established instead of re-deriving them, and says `Unknown (not analyzed)` with a `Required next:` item when no impact analysis exists. And because no test is ever run here, the plan states what to verify and how it is observable; `Actual result` and `Status` are left for the tester.

---

### 2.11 Learned rules are proposed, confirmed, then appended

A company JCL convention is not something the set may infer. `jcl-analysis` proposes it in a fixed
block - what it saw, with citations and an occurrence count, the rule, its scope, and any existing
entry it matches or contradicts - and stores nothing. Only the phrase `Confirm rule <ID>` turns a
proposal into an entry, and the user may equally paste the entry by hand from the template in the
store. The evidence bar to propose at all is two independent members or one named authoritative
statement, so a single job's choice never becomes a convention. A stored rule supports `Inference`
at most: `Confirmed` means read in the analysed source this run, and a rules file is documentation
however trusted.

Two alternatives were rejected. Letting `jcl-analysis` write its own store would give a second
writer, and the single-writer rule is what keeps output-root resolution, the write guard and the
version history in one place. Keeping the store outside the repository, in the analysis folder,
was the original design, and it was dropped once the repository was known to travel one way into
the company: the store belongs with the skill that reads it, and the confidentiality boundary is
the copy, not the folder. What was narrowed instead is the weaker rule, "`.github/` is never an
output target", to exactly one appended path - leaving "never evidence" untouched, which is the
half that protects the evidence model.

## 3. The layers

1. **Global instructions** - `.github/copilot-instructions.md`, 80 lines or fewer, attached to every request.
2. **Prompt** - Copilot slash command. Thin: selects the orchestrator, names the entry skill, declares `Writes files`.
3. **Orchestrator agent** - router table and rules. 100 lines or fewer.
4. **Skill** (`SKILL.md`) - workflow module. 120 lines or fewer.
5. **Reference / checklist** - knowledge read on demand. 150 lines or fewer each.
6. **Template** - output structure, writer skill only.
7. **Example** - concrete illustration, optional.

---

## 4. A worked example - how a request flows

Request: `/analyze-program ZZBILL01` (chat only).

1. **Prompt loads** (`.github/prompts/analyze-program.prompt.md`). It selects the orchestrator, declares `Writes files: no`, and names the three content skills by path.
2. **Orchestrator** reads the source, sees `PROGRAM-ID`, and picks `cobol-analysis` from its router table (or Copilot's `<skills>` list offers it when the flag is on).
3. **Skill loads** (`.github/skills/cobol-analysis/SKILL.md`).
4. The agent reads **ZZBILL01's raw source** following `shared/references/workspace-inputs.md`.
5. **Marker detection.** The source contains `EXEC SQL`; the skill reads `shared/checklists/db2.md`.
6. **Forward edges.** `COPY ZZCUST01`, `COPY ZZDAT01`, `CALL 'ZZRATE02'` are listed using `shared/references/edge-types.md`. Missing members go to `Required next:` per `shared/templates/required-next-format.md`.
7. **Labels.** Every claim is Confirmed, Inference or Unknown per `shared/references/evidence-rules.md`.
8. **Chat answer.** Purpose, flow, dependencies, findings, `Required next:`, and a last line such as `Suggested next: copybook-analysis - ZZCUST01 layout drives the billing fields`.
9. **Nothing is written.** If the user then asks for files, `/generate-documentation ZZBILL01` routes to `documentation-generation`, whose guard passes because the prompt declares `Writes files: yes`.

If the program had no `EXEC SQL`, the DB2 checklist would never load.

---

## 5. What carries over from the earlier single-agent set

- **The evidence model** - Confirmed / Inference / Unknown with 0-100 confidence. See `shared/references/evidence-rules.md`.
- **No fabrication** - same prohibitions. See `shared/references/no-fabrication.md`.
- **`Required next:` format** - see `shared/templates/required-next-format.md`.
- **Finding format** - see `shared/templates/finding-format.md`.
- **Provenance record and traceability chain** - same columns.
- **Output file structure** - `analysis-index.md`, per-artifact files, project set.
- **Multilingual answers** - the earlier set switched to French when the request looked French. This set replaces that with a **stated task language** (see section 6).
- **State in files, not in agent memory.**

Outputs keep the same shape, so analyses produced under the earlier set stay readable without conversion.

---

## 6. What changes

### Monolithic agent -> thin orchestrator + skills

The earlier `cobol-analyst` agent carried the whole workflow in one file. This set splits it into an orchestrator (router + rules) and eight skills. Only the chosen skill is read.

### Rules in always-on instruction files -> rules read on demand

The earlier set attached output and traceability instructions whenever they applied. This set keeps that detail in `shared/` and skill references, read only by the step that needs it.

### Domain checklists auto-attached -> checklists read by marker

The earlier set attached `db2`, `cics`, `mq`, `vsam` instructions by `applyTo` pattern. This set keeps them in `shared/checklists/` and reads each one only when its marker appears.

### Prompts carry workflow steps -> prompts carry routing and the write declaration

The nine prompts here name the entry skill and state `Writes files: yes|no`. The workflow lives in skills.

### Language detected from the request -> a stated task language

The earlier rule fired when a request "was written in French", so a single French-worded follow-up flipped the language of an English task and back again. This set makes the language a **task-level requirement**: the user states `Task language: English` or `Task language: French` (or appends `lang: en|fr` to a prompt argument), English is the default when nothing is stated, and it is never inferred from the wording of a request. The agent restates it in the first line of its answer, and it is persisted - not remembered - as a `Language: en | fr` field in the index `## Mode and status` block and in `01_overview.md`, so an update run inherits it unless the user restates it.

The split is deliberate. Chat answers and the narrative prose inside generated files follow the selected language. Section headings, table headers, field names, the label vocabulary, the fixed phrases, the status terms and the `Required next:` / `Set type:` style markers stay English, because they are the contract between prompt, router, skill, template and the next run: translating them breaks detection and cross-run comparison. Code identifiers and quoted source lines are never translated. A French document therefore reads as French prose under English headings; the headings are also anchors that other files link to. The CTD's own six section headings are the single, deliberate exception, for the reason given in 2.7 and bounded in `.github/skills/documentation-generation/references/ctd-rules.md`. The rule lives in `.github/copilot-instructions.md`, with the glossary and a worked example in `shared/references/language.md`.

### An open-questions register that empties

`06_open_questions.md` (and the `## Required next` section of a single-artifact set) holds only items with `Status: Open`. The user writes an answer into the item's `Answer:` field; on the next run the writer applies it - creating or updating the matching `REQ-nn` in `02_analysis.md`, the declared requirements source of truth, labelled `Inference` because a user statement is not a source - and then moves the whole item verbatim into `resolved-questions.md` in the same folder. That file is unnumbered on purpose, so it is not read as part of the mandatory `01`-`06` set, and it is created only once something has actually been resolved. Nothing is deleted and `Q-nn` numbers are never renumbered or reused, so the origin of an Inference-grade requirement stays auditable while the open register stays short enough to act on.

---

## 7. Strengths

- **Scales to more domains without growing the orchestrator.** Add a skill folder and one router row ([ADDING-A-SKILL.md](ADDING-A-SKILL.md)).
- **Lazy loading is explicit.** Conditional reads are written in the steps.
- **Each layer has one job.**
- **Skills can be versioned independently.**
- **Cross-cutting rules live once** in `shared/`.
- **Native discovery when available.** With `chat.useAgentSkills` on, Copilot's own skill list supports routing; with it off, the router table still works.
- **Safe by default.** Read-only unless the write guard passes.

---

## 8. Weaknesses and risks

- **Routing is a new failure mode.** The wrong skill can be picked. Disjoint descriptions and the router table reduce, not remove, the risk.
- **Native discovery depends on a setting.** Confirmed: in 1.108.2 `chat.useAgentSkills` is default off and needs Agent mode with `readFile`. The router fallback covers the flag-off case.
- **Progressive disclosure depends on model discipline.** If the model reads everything, the saving disappears. Confirmed working in a user test (2026-12); per-scenario results not recorded, so the size of the saving is Unknown until V1-V3 are re-run.
- **More files, more surface area** for a first-time reader.
- **Cross-skill consistency requires discipline.** The shared/ rule and the static checks in [ADDING-A-SKILL.md](ADDING-A-SKILL.md#static-validation) mitigate drift.
- **No automatic chaining means more user turns** for multi-step work. This is deliberate: the user controls scope and writing.
- **Testing is per skill** (V1-V3 in [README.md](README.md#verification)).

This pattern is not a Pareto improvement over one large agent. It is a different point in a design space.

---

## 9. Where this pattern fits best

- You expect to add many workflows or domains over time.
- You need independent versioning of components.
- Users ask narrow questions that benefit from clear skill boundaries.
- You can maintain cross-skill consistency with the shared/ rule and static checks.

A single large agent remains the simpler choice for one tightly scoped domain with a stable workflow, few maintainers, and auditability valued over modularity. The reasoning behind choosing this pattern instead is archived in [docs/history/migration/recommendations.md](docs/history/migration/recommendations.md).

---

## 10. Open questions

- **How much does conditional reading actually save?** Unknown. The set was Confirmed working in a user test (2026-12), but per-scenario results were not recorded, so no token measurement exists. Re-run V1-V3 to measure it.
- **Is `chat.useAgentSkills` allowed by corporate policy?** Unknown. Inference (70): the organisation's "Editor preview features" policy must also allow it.
- **Is cross-skill consistency maintainable long-term?** Depends on team practice; the `shared/` rule and the static checks are the mitigation.

---

## 11. What to read next

- [architecture.md](architecture.md) - the mechanics.
- `.github/skills/cobol-analysis/SKILL.md` - a canonical skill.
- `.github/skills/cobol-analysis/references/call-resolution.md` - a canonical reference.
- `shared/references/evidence-rules.md` - the evidence model.
- [ADDING-A-SKILL.md](ADDING-A-SKILL.md) - extending the set.
- [README.md](README.md) - setup, daily flow and the `## Verification` procedure.
- [docs/research.md](docs/research.md) - verified 1.108.2 facts.
- Archive: [docs/history/migration/mapping.md](docs/history/migration/mapping.md), [docs/history/migration/comparison.md](docs/history/migration/comparison.md), [docs/history/migration/recommendations.md](docs/history/migration/recommendations.md).
