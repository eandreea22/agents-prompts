# Improvements and new features: analysis and implementation plan

Status: Phases 1-5 implemented (2026-12-10). Section 6's two hard constraints were overridden by the user on 2026-12-10; see the note at the head of that section. Source request: `task - corrections.md` (local workspace, not committed). Target: VS Code 1.108.2 / Copilot Chat 0.36.2, this repository opened as the workspace folder. Phases 1-4 landed in commits `a97e3e7` (open questions, task language), `65a343f` (CTD) and `9849bfb` (test planning), and are verified statically only: their behaviour in real Copilot is Inference until tested. Phase 5 landed in the same change as this line. Section 10 item 4 is answered, differently from what it proposed.

Labels used below: Confirmed (read in the files), Inference, Unknown.

## 1. Current architecture, in the parts these changes touch

| Layer | File | Role for this plan |
|---|---|---|
| Always-loaded core | `.github/copilot-instructions.md` (62 lines) | Labels, no-fabrication, fixed wording, the current language rule (`:52-54`), `Required next:` minimum |
| Router | `.github/agents/orchestrator.agent.md` (44) | One skill per request; router table = skills registry; write guard restated |
| Prompts (3) | `.github/prompts/*.prompt.md` | User entry points; each declares `Writes files: yes|no` |
| Read-only skills (4) | `cobol-analysis`, `copybook-analysis`, `jcl-analysis`, `impact-analysis` | Analysis; end with `Suggested next:`; never write |
| Writer (1) | `documentation-generation` (79 lines, budget 120) | The only skill that writes, behind a guard; renders, does not produce findings |
| Shared rules | `shared/references/*`, `shared/templates/*`, `shared/checklists/*` | Referenced once, never copied |

Invariants that constrain every change below (Confirmed): only `documentation-generation` writes and only when a prompt declares `Writes files: yes` or the user asks; `.github/` and `shared/` are context, never evidence and never an output target; skills are read-only and suggest rather than chain; one skill per request; IDs are never renumbered or deleted; version history is append-only; shared rules live once.

## 2. Open questions: why answers do not clear, and the fix

**Why it happens.** Three causes, all Confirmed:
1. Deletion is forbidden on purpose. `output-structure.md:64` - "IDs (REQ-, Q-, TSK-) are never renumbered or deleted; they transition to Answered / Obsolete / Done." The same rule is in `required-next-format.md:40`, `mainframe-glossary.md:91` and `READING-OUTPUTS.md:66`, and `READING-OUTPUTS.md:101` tells the user to report missing IDs as a red flag.
2. Nothing applies the answers. The only sentence that says answers are read is `required-next-format.md:76`, and it sits in a shared template, not in the writer's Steps. `documentation-generation/SKILL.md` never mentions `06_open_questions.md`, never says "read it first", and never says where an answer should land. So in practice the answer is often not propagated at all - which is the real defect behind the complaint.
3. No declared source of truth for requirements, so even a read answer has nowhere mandated to go.

**Proposal.**
- `06_open_questions.md` keeps only items with `Status: Open`. That is exactly the requested behaviour.
- Resolved items move verbatim - ID, question, answer, dates - into a new `resolved-questions.md` in the same folder. Unnumbered on purpose, so it is not read as part of the mandatory `01`-`06` set, and created only when something has actually been resolved (empty files are forbidden, `output-structure.md:33`).
- New Step 1a in the writer, "Apply answers", executed before anything else is written: read `06`; for each filled `Answer:`, update or add the matching `REQ-nn` in `02_analysis.md`, adjust scope in `01_overview.md`, adjust `03_implementation_plan.md` and `04_tasks.md` if the plan changed, add a Sources row if an artifact arrived, log it in `05_progress.md` and in the index version history, then move the item to `resolved-questions.md`.
- `02_analysis.md` is declared the requirements source of truth; `01_overview.md` owns scope.
- An answer you give is your statement, so the derived requirement is labelled `Inference` until a source confirms it (`READING-OUTPUTS.md:82`). Where a `Q-nn` was cited in place of a requirement, it is upgraded to the new `REQ-nn`.

**Rejected:** hard deletion. It breaks four quoted invariants and destroys the only record of where an Inference-grade requirement came from. The two-section variant (`## Open` / `## Resolved` inside `06`) is the fallback if you would rather not have a second file.

## 3. Language selection

**Why the current mechanism fails** (Confirmed):
- The trigger is implicit: the rule fires when "the request is written in French" (`copilot-instructions.md:54`). There is no task-level state, so a French-worded question inside an English task flips the language, and an English-worded question inside a French task flips it back.
- It is one thread wide. `french` appears in exactly one file under `.github/`: `copilot-instructions.md:54`. No skill, no prompt, no reference and not the router points at `shared/references/french.md`, and `architecture.md:84` omits it from the shared references every skill reads. Files nothing points at are never read.
- If `copilot-instructions.md` is not attached in a multi-root window (`architecture.md:31`, Inference), there is no language rule at all.
- Its content contradicts the new requirement anyway: `french.md:8` says analysis files stay in English.

**Proposal: task language as a stated requirement.**
- The user states it once: `Task language: English` or `Task language: French` (or `lang: fr` appended to a prompt argument). Unstated means English; it is never guessed from the wording of a request.
- The rule lives in the always-loaded core as a `## Task language` block, replacing `:52-54`. One line is added to the router's Rules and one to the writer's Hard constraints so it survives into the skill layer.
- It is persisted, not remembered: a `Language: en|fr` field in the `## Mode and status` block of the index and in `01_overview.md`, so a re-run inherits it. The agent restates it in the first line of its answer. It changes only on an explicit new statement.
- Prompt frontmatter cannot carry it: the keys recognised in 1.108.2 are `name`, `description`, `argument-hint`, `tools`, `model`, `handoffs`, `target`, `infer`, `advancedOptions` (Confirmed, `docs/research.md:36`). The vehicle is the free-text argument, advertised in `argument-hint`.

**What the chosen language governs - and the one exception you must agree to.**
- **In the selected language:** chat answers and explanations, and all narrative prose inside generated files - objective, scope, flow descriptions, summaries, finding sentences, recommendations, confidence justifications, and comments or descriptions added to files.
- **Always English:** the machine-read markers. These are the contract between prompt, router, skill, template and the next run. The list is long and exact: `Set type: project`, `Writes files: yes|no`, `Required next:`, `Suggested next:`, the labels `Confirmed`/`Inference`/`Unknown` and their bands, `To be confirmed`, `Not validated in the current environment.`, `Proposal - ...`, the status terms (`Implemented`, `Reviewed`, `Compiled`, `Tested`, `Production validated`), impact classes, `Blocking`/`Non-blocking`, `Category:` and `Type:` values, `Status`/`Answer`/`Date` field names, finding fields, reference-block keys (`Source:`, `Paragraph:`, `JCL:`, `Step:`, `DD:` ...), edge statuses, `src:`/`md:` prefixes, ID prefixes, the date format, file and folder names, section headings, and table headers.
- **Never translated:** code identifiers and source constructs.
- Reason: translating `Set type: project` is precisely what disabled project-mode detection in October. `french.md:8` already states the principle - files must stay machine-comparable across runs and users.
- **Decision needed from you.** Headings are anchors that other files link to, so renaming them breaks links. A French document would therefore read with English headings and French prose. If you want French headings, the only safe forms are a bilingual heading (`## Sources / Sources`) or a translation table appended to the document. Pick one.
- `shared/references/french.md` is not deleted: it shrinks to a prose glossary, is renamed `shared/references/language.md`, and - critically - is referenced from the writer's References and from `architecture.md`, so it is actually reachable.

## 4. CTD structure

**What exists today** (Confirmed): the summary sections (index `## Request and scope`, `## Summary`, `01_overview.md`), per-program, per-copybook and per-job pages with their own templates, open points (`06`, index `## Required next`), and reference documents (index `## Sources`, `provenance.md`).

**Gaps, largest first:**
- **3.3 Data - the big one.** Nothing today explains SQL query purpose and logic, data transformations, or data flow in readable terms. Only fragments exist: record layouts in the copybook template, a "Files, tables, and interfaces" line in the program template, a Datasets table in the job template.
- **3.5 Tests - total gap.** Repo-wide, the only test-related content is the word `Testing` as a phase value and the status-term rule. No section, template or reference.
- **3.2 business/technical rules** - no such section; note that "business rules" is on the never-invent list (`no-fabrication.md:9`), so this section renders only cited rules.
- **3.2 input/output files, one subsection each** - files appear only as rows inside other documents; there is no per-file document.

**Proposal:** a new `Set type: ctd` in the writer, plus `templates/ctd.template.md` for the shape and a new `references/ctd-rules.md` for per-section evidence and label enforcement, plus a `/generate-ctd` prompt. Content comes from the read-only skills through a pipeline declared in the prompt, exactly as `impact-analysis.prompt.md` already does; the writer renders and produces no new findings. Sections with no evidence are omitted, missing values become `To be confirmed` plus a `Required next:` row, and 3.5 may never state test results unless you reported them.

**Two frictions to settle:**
- You want a subsection per involved program, copybook and job. The current rule only writes a detail page for artifacts "analyzed in depth" (`output-structure.md:35-46`); a merely referenced artifact gets an index row. Either the CTD accepts short "referenced only" entries, or everything in scope is analysed in depth, which costs proportionally more context and time. Recommendation: short entries, with depth on request.
- `copilot-instructions.md:58` forbids explaining standard mainframe concepts unless asked, to keep answers short; the CTD wants non-technical readability. Recommendation: scope the exception to CTD rendering rather than relax the global rule.

## 5. Testing: recommendation

**Recommended: a read-only `test-planning` skill that derives the plan, and `documentation-generation` writes it.**

| Option | Verdict |
|---|---|
| Extend `documentation-generation` | Rejected. It is the renderer that "does not produce new findings" (`SKILL.md:10`), but deciding which scenarios, boundaries and data conditions matter is new reasoning. It would also force the writer's trigger from "the act of writing a named file" towards a subject, weakening the one guard that stops it firing on every analysis request. |
| A standalone skill that also writes | Rejected. It breaks the single-writer invariant (`ADDING-A-SKILL.md:20,35`) and duplicates output-root resolution, the guard and version history, with no arbitration if two skills write to the same root. |
| **Hybrid (recommended)** | A read-only `test-planning` skill ends with `Suggested next: documentation-generation`, which gains the test templates. This is the shape the repository already chose for the comparable case - the retro plan pairs a read-only `trace-dependencies` with the writer and records "a second writer skill (breaks the single-writer rule)" as rejected. |

Scope boundary: your 4.1 asks for dependencies between programs, jobs, files and databases. That is `impact-analysis`'s territory ("sole owner of reverse lookups"), so `test-planning` consumes its output instead of duplicating it.

Never-invent enforcement: dataset names, records, DB2 rows and volumes are never produced - only where to look and which conditions matter. Every concrete name is either cited from the workspace or `Unknown - To be confirmed` with a `Required next:` entry. "Actual result" and "Status" stay empty or `Not validated in the current environment.`

**Sequencing consequence:** CTD 3.5 is a summary of the test-planning output, so test planning is built first. Otherwise 3.5 can only ever say the tests were not run.

## 6. JCL rules: dynamic but controlled

> **Superseded in part, 2026-12-10.** The user decided that this repository stays at company
> level and is never shared publicly - it travels one way, into the company, and changes made
> inside never come back out - and that the AI may append a rule the user has confirmed.
> That overturns both hard constraints below. As built: the store is
> `.github/skills/jcl-analysis/references/jcl-local-rules.md`, inside the skill, not in the
> analysis folder; `jcl-analysis` still only proposes, and `documentation-generation` appends a
> confirmed entry through one narrow, named exception to the "never write into `.github/`" rule,
> leaving the single-writer invariant intact. A template in the store file supports the
> by-hand path, and static check 9 in `ADDING-A-SKILL.md` verifies entry integrity. Everything
> else below - the schema, status model, evidence bar, label mapping, conflict and supersede
> protocol, and the guardrails - was built as written. One file, with the seven categories as
> sections, replaced seven category files: IDs carry their category, so splitting later is
> lossless, and the budget is only at risk once real rules exist.

**Today** (Confirmed): `jcl-rules.md` (100 lines), `dataset-tracking.md` (74) and `condition-handling.md` (79) contain IBM and vendor semantics only - zero company content. `jcl-rules.md` is read for every job; the others load on markers. Nothing in the repository is a company-rules store, and there is no `.gitignore`.

**The two hard constraints.**
1. **The AI cannot write the rules file.** Only the writer writes, and never into `.github/` (`copilot-instructions.md:10,46`, `output-structure.md:13`, `workspace-inputs.md:9`). So in Phase 1 the AI *proposes* and **you apply the confirmed entry by hand**. That is also the strongest possible form of your "never add automatically" requirement: the gate is a person, not a convention the model might skip. 1.108.2 has no hooks, MCP is assumed off and custom tools need an install (`docs/research.md`), so no automated gate is available. Phase 2 may give the writer one narrowly guarded extra output target in the analysis folder - a deliberate contract change, to be decided separately.
2. **Confidentiality.** This repository is published on GitHub, so anything committed here is public. Committed: the generic skeleton only - category headings, the metadata schema, placeholder entries, the workflow text. Company rules live in your analysis workspace folder (`<analysis-folder>/jcl-rules/`, one file per category): authorized project storage, never pushed here, and readable because it is a workspace root. A `.gitignore`-excluded file inside this repository is explicitly **not** recommended - none exists today, it is one forced `git add` from publication, and a colleague's clone silently loses it. The skill reads the private store only if it finds it; if absent it continues with generic rules and reports company conventions as `Unknown (not analyzed)` plus a Non-blocking `Required next:`.

**Rule entry.** Mandatory: `ID` (`JCLR-<CAT>-nnn`), `Category`, `Status`, `Rule`, `Rationale`, `Source`, `Validated-by`, `Validated-on`, `Scope`, `History` (append-only). Optional: generic `Example`, `Supersedes`/`Superseded-by`, `Conflicts-with`, `Review-by`. Status: `Proposed` | `Validated` | `Rejected` | `Superseded` | `Stale`. Seven category files, matching your list, each inside the 150-line reference budget.

**Label mapping, important:** a Validated company rule supports **`Inference` at most, never `Confirmed`**. Confirmed requires evidence read in the source this run; a rules file is documentation, however trustworthy. A Proposed rule is `Unknown` or `Inference` at most 40 and carries `Proposal - Not validated in the current environment.`

**Workflow as skill steps:** load Validated rules for the relevant category only; on a candidate, search the store for duplicates and conflicts and report coverage; emit a fixed proposal block (observed text quoted with its citation, occurrence count, proposed rule, category, rationale, whether an existing ID matches or conflicts, label, and the exact confirmation phrase); only on explicit confirmation does it become `Status: Validated`. Evidence bar: at least two independent members or a named authoritative document, otherwise it stays an observation and is not proposed. Validated rules are never edited - they are superseded by a new ID.

**Where it belongs:** not a new skill. "JCL rules and conventions" is already inside `jcl-analysis`'s trigger, and overlapping triggers are forbidden. So: a new `shared/references/jcl-rule-proposals.md` (schema, status model, proposal block, conflict and supersede protocol, label mapping), a new generic `jcl-analysis/references/jcl-local-rules.md` seed, three conditional steps and two hard constraints in `jcl-analysis/SKILL.md`, one bullet in `shared/references/security.md` (it covers secrets today, not internal conventions), and one test row. `jcl-rules.md` stays untouched as vendor semantics, so the public/private boundary is also a file boundary.

**Risks and guardrails:** a Proposed entry later read as validated (the skill reads only `Status: Validated`; proposals stay quarantined and are echoed as "Unvalidated candidates (not applied)"); over-generalising from one job (the evidence bar, mandatory `Scope` and occurrence count with search coverage); staleness (`Validated-on` plus `Review-by`; past the date it becomes `Stale` and is downgraded); conflicts (report both IDs and stop - never pick a winner, never overwrite); leakage (a static check that the committed seed contains placeholders only); context cost (one category file per run, never all seven).

## 7. Files to create, modify, remove

**Create:** `.github/skills/test-planning/{SKILL.md,references/test-scenarios.md,references/test-data-rules.md,examples/example-01-unit-test-plan.md}`; `.github/skills/documentation-generation/templates/{ctd.template.md,test-plan.template.md,test-case.template.md,test-data-prep.template.md,io-validation.template.md}`; `.github/skills/documentation-generation/references/ctd-rules.md`; `.github/prompts/{generate-ctd.prompt.md,plan-tests.prompt.md}`; `shared/references/jcl-rule-proposals.md`; `.github/skills/jcl-analysis/references/jcl-local-rules.md`.

**Modify:** `.github/copilot-instructions.md` (task language; the CTD readability exception); `.github/agents/orchestrator.agent.md` (two router rows, language line); `documentation-generation/SKILL.md` (Step 1a apply answers, `Set type: ctd`, test outputs, language constraint) and `references/output-structure.md` (`resolved-questions.md`, `tests/`, CTD, the file table); `shared/templates/required-next-format.md` (resolved items move out); `shared/references/french.md` -> `language.md` (shrink, rename, make reachable); `shared/references/security.md`; `jcl-analysis/SKILL.md`; the three prompts (`argument-hint` language, pipelines); `ADDING-A-SKILL.md` (disjointness rows, test rows, reciprocal "Do not use" clauses on all skills); `architecture.md`; `README.md`; `READING-OUTPUTS.md`; `GUIDE.md`.

**Remove:** nothing. `french.md` is renamed, not deleted.

## 8. Phases

| Phase | Content | Depends on |
|---|---|---|
| 1 | Open questions: `resolved-questions.md`, Step 1a, requirements source of truth, doc updates | - |
| 2 | Task language: core block, persisted field, `language.md`, prompt arguments | - |
| 3 | `test-planning` skill + test templates in the writer + `/plan-tests` | 2 (so plans honour the language) |
| 4 | CTD: template, `ctd-rules.md`, `Set type: ctd`, `/generate-ctd` | 3 (section 3.5) |
| 5 | JCL rules: shared protocol, seed store with template, skill steps, writer rule branch, security bullet, static check 9 | - (ran last, after 1-4) |

Phases 1 and 2 are small, self-contained and fix defects you have actually hit; they should land first and be tested before the bigger additions.

## 9. Risks and recommendations

- **Skill count.** This adds a 6th skill. The 5-skill set was Confirmed working in your 2026-12 test, but per-scenario routing was not recorded, so whether 1.108.2 still picks correctly among 6 is Unknown. Mitigation: reciprocal "Do not use for" clauses on all six descriptions, and a routing test before the CTD work.
- **Three output set types.** `project`, `retro` (reserved by the paused retro plan) and `ctd` all branch in one writer step. Watch its 120-line budget; move shape detail into references.
- **No mechanical enforcement.** 1.108.2 has no hooks, so every rule here depends on the model following instructions. Each phase needs a negative test: a proposed JCL rule must never appear as Confirmed, `/analyze-program` must still write nothing, and an answered question must disappear from `06` and appear in `resolved-questions.md`.
- **Language drift** in long sessions, and mixed-language sets on re-run. Mitigated by the persisted `Language:` field and a rule that update mode keeps the recorded language unless you restate it.
- **The CTD "non-technical reader" goal fights brevity.** Keep the readable narrative in 3.1 and 3.3 and let the per-artifact sections stay terse, or the document will grow past usefulness.
- **Test the retro plan interaction** before implementing CTD: both reserve a set type and both extend the same writer.

## 10. Decisions needed before implementation

1. ~~Open questions: a separate `resolved-questions.md` (recommended), or two sections inside `06`?~~ **Answered as recommended**, implemented in `a97e3e7`.
2. ~~French headings: English headings with French prose (recommended), bilingual headings, or an appended translation table?~~ **Answered as recommended**, implemented in `a97e3e7`, with one narrow exception added later: the six `ctd.md` section headings follow the task language.
3. ~~CTD per-artifact subsections: short "referenced only" entries (recommended), or analyse everything in scope in depth?~~ **Answered as recommended**, implemented in `65a343f`: short entries by default, depth only for an artifact the user names.
4. ~~JCL rules: confirm Phase 1 is manual application by you, and confirm the private store lives in the analysis folder.~~ **Answered 2026-12-10, both differently:** application is by hand *or* by the AI on `Confirm rule <ID>`, and the store lives inside the skill because the repository travels into the company and nothing modified there is pushed back out. The store ships empty; real entries exist only in the in-company copy.
5. ~~Phase order: confirm 1 and 2 first.~~ **Confirmed and followed:** phases 1 and 2 landed together in `a97e3e7`, then 3, 4 and 5 in order.
