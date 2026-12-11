# Mainframe analysis for GitHub Copilot

GitHub Copilot customization for analyzing COBOL, copybooks and JCL in VS Code: one orchestrator agent, nine prompts, eight Agent Skills and a set of shared rules. This repository is the workspace folder you open; Copilot reads its `.github/` directly.

## 1. What this is

- **No mainframe access.** Copilot reads only what is in your VS Code workspace: raw members you retrieved through Zowe Explorer and business documents already converted to Markdown. It does not compile, bind, run, test or deploy anything.
- **Evidence-based.** Every claim is labeled `Confirmed`, `Inference` (with a 0-100 confidence score) or `Unknown`. Nothing is invented: missing programs, copybooks, datasets, return codes and business rules are named in a `Required next:` block instead of guessed. Rules: `shared/references/evidence-rules.md`, `shared/references/no-fabrication.md`.
- **Local files only.** Seven of the eight skills are read-only and answer in chat. Only `documentation-generation` writes files, and never into source folders or `.github/`.

## 2. Prerequisites

| What | Why |
|---|---|
| VS Code 1.108.2 or later | The version this repository is written against |
| GitHub Copilot Chat 0.36.2 or later, Agent mode available | Custom agents, prompt files and Agent Skills |
| Zowe Explorer 3.5.0 or later | **Download All Members...** for raw members; earlier versions need File > Save As per member |
| The document-to-Markdown converter | Copilot reads only Markdown and plain text documents; source code is never converted |
| An analysis folder with `documents/` and `programs/` | `documents/` for converted documents, `programs/` for raw members; outputs land next to them |

## 3. Open it in VS Code

1. **File > Open Folder** on `agents-prompts/` **itself**. Not a subfolder, and no copying: Copilot reads `.github/` only at the root of a workspace folder.
2. **File > Add Folder to Workspace...** for your analysis folder (the one holding `documents/` and `programs/`).
3. **File > Save Workspace As...** so the two roots come back next time.
4. Trust the workspace (**Manage Workspace Trust**). An untrusted workspace disables the Agent Skills setting in step 4 below.

Notes:

- If you have a saved workspace pointing at `agents-prompts/simple-agents`, **repoint it to `agents-prompts/` itself**. That folder no longer exists; it stays only in git history and is described in `docs/history/`.
- If your analysis folder also has its own `.github/copilot-instructions.md`, two global instruction files load in the same window: remove or rename one.
- **Copy fallback** (when a multi-root workspace is not an option): copy `.github/` **and** `shared/` into the root of the analysis folder, preserving the same relative layout, because every skill references `shared/...` paths from the workspace-folder root.

## 4. Enable Agent Skills

Settings > search `chat.useAgentSkills` > on, or add `"chat.useAgentSkills": true` to the workspace settings.

Confirmed: in 1.108.2 the setting is experimental, default off, and ignored in an untrusted workspace; it needs Agent mode and the `readFile` tool. Inference (70): the organisation's "Editor preview features" policy must also allow it. See [docs/research.md](docs/research.md).

With the setting **off** everything still works: the orchestrator's router table names the same `SKILL.md` paths and the agent reads them with `readFile` (the router fallback).

Then, in Copilot Chat, switch to Agent mode and select `orchestrator`, or type one of the nine prompts.

## 5. Layout

| Path | What it is |
|---|---|
| `.github/copilot-instructions.md` | Global rules for every request: scope, evidence labels, no fabrication, fixed wording, security, style. Points to `shared/` for detail. |
| `.github/agents/orchestrator.agent.md` | Thin router agent. Its router table is the **single skill registry**: one row per skill, mapping a problem to a `SKILL.md` path. |
| `.github/prompts/` | `/analyze-program` (chat only), `/impact-analysis`, `/plan-tests`, `/generate-documentation`, `/generate-ctd`, `/consolidate-documents`, `/retro-start`, `/retro-continue`, `/retro-status` (chat only). Each selects the orchestrator and declares `Writes files: yes|no`. |
| `.github/skills/<name>/` | Eight skills: `cobol-analysis`, `copybook-analysis`, `jcl-analysis`, `impact-analysis`, `test-planning`, `knowledge-consolidation`, `trace-dependencies`, `documentation-generation`. Each has `SKILL.md`, `references/`, `examples/`; only `documentation-generation` has `templates/`. |
| `shared/references/` | Cross-skill rules: evidence labels, no-fabrication, security, workspace inputs, dependency search (forward edges and reverse lookups), task language. |
| `shared/checklists/` | Domain checklists read by content marker: `db2.md`, `cics.md`, `mq.md`, `vsam.md`. |
| `shared/templates/` | `Required next:` and finding formats used by every skill. |
| `shared/terminology/` | Mainframe glossary. |
| `skill-template/` | Skeleton for a new skill. Kept **outside** `.github/skills/` so Copilot does not discover it as a skill. |
| `samples/` | Synthetic test material: COBOL, JCL, copybooks and converted documents to run the skills against. `samples/README.md` is the answer key, so do not give it to the model you are testing. |
| `docs/` | [HANDOFF.md](docs/HANDOFF.md) (state and history of the work), [research.md](docs/research.md) (verified 1.108.2 facts), [retro-documentation-plan.md](docs/retro-documentation-plan.md), and [history/](docs/history/README.md) for the earlier initiative. |

`.github/` is also GitHub's own metadata folder: workflows and `CODEOWNERS` go beside `skills/`, never inside it.

## 6. How it works

- **One skill per request.** The orchestrator picks exactly one skill. With Agent Skills on, Copilot also lists the skills in a `<skills>` block and the model reads the matching `SKILL.md`; with the flag off, the router table names the same paths.
- **Progressive disclosure.** A skill reads its references, shared rules and checklists only when a step says so ("If `EXEC SQL`, read `shared/checklists/db2.md`"). A program without `EXEC SQL` never loads the DB2 checklist.
- **Write guard.** `documentation-generation` is the only writer, and only when the invoking prompt declares `Writes files: yes` or you explicitly ask to write, save, update or revalidate files. Otherwise it answers in chat and stops.
- **Deciding the tests and writing them are separate steps.** `test-planning` derives the plan read-only and answers in chat; the files under `tests/` are written only by `documentation-generation`.
- **No automatic chaining.** Each skill ends with `Suggested next: <skill> - <reason>`. The orchestrator does not run the suggestion unprompted; a prompt's declared pipeline (for example `/impact-analysis` writing through `documentation-generation`) is the only exception.
- **Shared rules referenced, never copied.** A rule used by two or more skills lives once in `shared/` and is cited by path.

## 7. Daily flow

1. **Retrieve.** Zowe Explorer > **Download All Members...** into `programs/` (untick **Generate Directory Structure**, set **Override File Extension**). Note the dataset, member and retrieval date: a local folder name is not evidence of a dataset name.
2. **Convert documents.** Run the document-to-Markdown converter and put the result in `documents/`. A `.docx` or `.pdf` left as is is reported `Unknown (not analyzed)` with a request to convert it. Never convert source code.
3. **Ask or run a prompt.** Free-text questions go to the orchestrator, which routes them to one skill. For a fixed entry point, use a prompt:

   | Prompt | Argument | Entry skill | Writes files |
   |---|---|---|---|
   | `/analyze-program` | A program, copybook or job name, or a file path | `cobol-analysis`, `copybook-analysis` or `jcl-analysis`, by content marker | no |
   | `/impact-analysis` | A change description, a change id, or the artifact under change | `impact-analysis`, then writes through `documentation-generation` | yes |
   | `/plan-tests` | The change, plus the program, copybook or job under test, and optional `lang: en` or `lang: fr` | `test-planning`, then writes through `documentation-generation` | yes |
   | `/generate-documentation` | A subject, or the path to an existing `analysis-index.md` | the matching content skill to gather evidence, then `documentation-generation` | yes |
   | `/generate-ctd` | A subject, plus optional `in depth: <MEMBER>` and `lang: en` or `lang: fr` | the read-only skills to gather evidence, then `documentation-generation` | yes |
| `/retro-start` | `app:`, `libraries:`, optional `documents:`, `Document use:`, `Document language:`, `lang:` | `trace-dependencies` (inventory pass), then `documentation-generation` | yes |
| `/retro-continue` | `app:`, optional `phase=` and `batches=` | the skill of the current phase, then `documentation-generation` | yes |
| `/retro-status` | `app:` | none; reads `retro/<APP>/` | no |
| `/consolidate-documents` | The documents folder, `app: <APP>`, `Document language: fr`, `Document use: guide`, optional `Document roles:` and `lang:` | `knowledge-consolidation`, then `documentation-generation` | yes |

   An empty prompt, or one naming more than one artifact, gets exactly one question back. To work in French, state `Task language: French` in the request or append `lang: fr` to the argument; unstated means English and the language is never guessed from the wording of the request.

4. **Read the answer.** Check the labels, the citations and the stated search coverage. See [READING-OUTPUTS.md](READING-OUTPUTS.md).
5. **Handle `Required next:`.** `Blocking` means no `Confirmed` or `Inference` conclusion is possible on an in-scope question without that item; `Non-blocking` only improves confidence or completeness. Resolve Blocking items first.
6. **Retrieve the missing members** (or answer the question) and record what you did. When files were written, a project set keeps the open items in `06_open_questions.md`: write your answer in the item's `Answer:` field and change nothing else. Never delete a question yourself - if it no longer applies, say so in `Answer:`. `Retrieve: Unknown - To be confirmed` means the library was not visible; find it yourself.
7. **Re-run.** Run the prompt again on the same subject. Before writing, `/generate-documentation` applies every filled `Answer:`: the answer becomes or updates a `REQ-nn` in `02_analysis.md` (labelled `Inference`, because your statement is not a source, and citing the `Q-nn`), and the item then moves out of `06_open_questions.md` into `resolved-questions.md`. Update mode also treats the earlier analysis as a hypothesis, revalidates each conclusion against the current sources and appends exactly one version-history entry. Repeat until no Blocking item remains, or until you knowingly accept a partial analysis.

## 8. Output rules

Only `documentation-generation` writes. It never writes into source folders, `documents/` or `.github/`, never edits sources, and never creates empty or "N/A" files. The first line of its chat answer names the output root. It has exactly one exception, described in section 8.1.

Output root resolution, first match wins (`.github/skills/documentation-generation/references/output-structure.md`):

1. A path you give in the request (use this to force the location).
2. An existing `analysis-index.md` matching the subject - it is updated in place; if several match, Copilot lists them and asks.
3. Otherwise `analysis/<slug>/` at the root of the workspace folder holding the sources, or the folder holding `documents/`.

The file set, relative to the output root:

| File | Written when |
|---|---|
| `analysis-index.md` | Anything is written at all. Holds the file registry, Sources table, `Required next`, overall confidence and the version history |
| `programs/<MEMBER>.md`, `copybooks/<MEMBER>.md`, `jobs/<JOB>.md` | That artifact was analyzed in depth. An artifact seen only through a reference or a search hit gets a row in the index instead |
| `impact.md`, `traceability.md` | The section outgrows the index (roughly 15 rows or 80 lines) |
| `implementation.md`, `tasks.md`, `diagrams.md` | Only when you ask, or when evidence supports a diagram |
| `01_overview.md` - `06_open_questions.md` | The index says `Set type: project`; then all six are always written |
| `resolved-questions.md` | Additional and conditional: created the first time a question is answered or declared obsolete, and then appended to in ID order |
| `ctd.md` | Additional and conditional: only for a CTD (technical design document) request, normally `/generate-ctd`; the index then records `Set type: ctd` |
| `retro/<APP>/` (`documents-index.md`, `consolidated/<group>.md`, `consolidation-check.md`, `conflicts.md`) | Only after `/consolidate-documents`; the index is `index.md` with `Set type: retro`. The documents folder is never written to |
| `tests/test-plan.md`, `tests/test-cases.md`, `tests/test-data.md` | Additional and conditional: only when test planning produced content, normally after `/plan-tests` |
| `tests/io-validation.md` | Additional and conditional: only when file-based testing is in scope |

A CTD gives every program, copybook, job and file in scope a **short entry** (2 to 5 lines with a label); a full subsection, or a pointer to the existing per-artifact page, is produced only when you ask for depth on a named artifact, and a plain-language explanation only when you ask for one. How to read it: [READING-OUTPUTS.md](READING-OUTPUTS.md#reading-a-ctd).

No empty or "N/A" files are created, and every written file is registered in the index. Narrative prose follows the task language recorded as `Language: en | fr` in the index `## Mode and status` block; headings, table headers, labels, fixed phrases and markers such as `Set type:` and `Required next:` stay English so detection and cross-run comparison keep working (`shared/references/language.md`). The CTD's own six section headings are the single exception, bounded in `.github/skills/documentation-generation/references/ctd-rules.md`.


Labels in one line: `Confirmed` needs a citation in raw source read in that run; `Inference` carries a 0-100 score and a justification; `Unknown` appears as `Unknown (not analyzed)` or `Unknown (assumed: ...)`, paired with `To be confirmed`. Full reading guide: [READING-OUTPUTS.md](READING-OUTPUTS.md).

## Verification

The skills set was **Confirmed working in a user test (2026-12)** in VS Code 1.108.2 with Copilot Chat 0.36.2; per-scenario results were not recorded. The three procedures below are how to re-verify after a change. Scenarios and sample member names are in [ADDING-A-SKILL.md](ADDING-A-SKILL.md#test-scenarios).

- **V1 - flag on.** `chat.useAgentSkills` on. Run the scenario rows, at least one per skill. Check the response References list shows the expected `SKILL.md`. Negatives: "explain ZZBILL01" writes no files and never reaches `test-planning`; "who includes ZZCUST01" routes to `impact-analysis`, not `copybook-analysis`.
- **V2 - flag off.** Same scenarios with the flag off. The orchestrator must reach the same `SKILL.md` through the router table; References shows it read by `readFile`.
- **V3 - multi-root.** This repository plus a separate sources folder. Check that the orchestrator reads `.github/copilot-instructions.md` when it is not attached automatically, and that sources in the second root are found (search coverage reported as `Unknown` when incomplete).

Static checks (paths, frontmatter, budgets, LF) are in [ADDING-A-SKILL.md](ADDING-A-SKILL.md#static-validation).

### 8.1. Company JCL rules

`jcl-analysis` can learn your JCL conventions, one confirmed rule at a time. The store is
`.github/skills/jcl-analysis/references/jcl-local-rules.md`, and it ships with no entries, so
it guides nothing until you add some.

When a job shows a convention that is not IBM or vendor behaviour, and it appears in **two or
more members** or a named document states it, Copilot prints a proposal block: what it saw,
with citations and an occurrence count, the rule in one sentence, its rationale and scope, and
any existing entry that matches or conflicts. Nothing is stored yet.

You then either:

- reply `Confirm rule JCLR-<CAT>-nnn`, and `documentation-generation` appends that one entry; or
- copy the template at the top of the store file, fill it in, and paste it under its category
  heading yourself.

`Reject rule <ID>` records it as rejected so it is not proposed again. "Yes", "ok" and
"correct" store nothing: the phrase is required on purpose. A stored rule supports `Inference`
at most, never `Confirmed`, and is cited by its ID. A `Validated` entry is never edited; a
change is a new entry that supersedes it.

**Entries stay inside the company.** The store holds internal conventions. It ships empty, is
filled only in the in-company copy, and is never pushed back out to an outside remote. Never
put credentials, host names, user IDs or production dataset names in an entry.

## 9. Adding a skill

Copy `skill-template/`, write a disjoint description, add one router row, run the checks. Full contract, disjointness table, test scenarios and static validation: [ADDING-A-SKILL.md](ADDING-A-SKILL.md).

## 10. Troubleshooting

| Symptom | First check |
|---|---|
| `orchestrator` or a prompt missing from the picker | This repository is a workspace-folder **root**; workspace trusted; chat in Agent mode; reload the window |
| Answers ignore the rules | References list shows `copilot-instructions.md`; in a multi-root window attach it or use the copy fallback |
| Skills not listed in `<skills>` | `chat.useAgentSkills` off or policy-blocked - the router fallback still works |
| The wrong skill answers | Trigger wording overlap: [ADDING-A-SKILL.md](ADDING-A-SKILL.md#trigger-disjointness-table) |
| `edit` blocked, nothing written | Tool restricted by policy - ask for the output in chat and save it yourself |
| Output in the wrong folder | The first answer line names the output root; give an explicit path to override it |

Full list, including `zowe-ds` search coverage, documents reported as not analyzed, labels that look wrong and how to report an issue: [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

## 11. Files in this repository

| File | Read it for |
|---|---|
| [GUIDE.md](GUIDE.md) | The skills pattern, its rationale, strengths and weaknesses |
| [architecture.md](architecture.md) | The mechanics: layers, routing, progressive disclosure, write guard |
| [ADDING-A-SKILL.md](ADDING-A-SKILL.md) | The skill contract, disjointness table, test scenarios, static validation |
| [READING-OUTPUTS.md](READING-OUTPUTS.md) | Labels, IDs, how to answer open questions, how to review proposed snippets |
| [TROUBLESHOOTING.md](TROUBLESHOOTING.md) | Symptoms and what to check |
| [docs/HANDOFF.md](docs/HANDOFF.md) | The current state of the work, the decisions already taken, and what is still open |
| [docs/research.md](docs/research.md) | Verified VS Code 1.108.2 / Copilot Chat 0.36.2 facts, with sources |
| [docs/retro-documentation-plan.md](docs/retro-documentation-plan.md) | Plan for documenting an existing application retrospectively |
| [docs/improvements-plan.md](docs/improvements-plan.md) | The five improvement phases, what each decided, and what was overridden |
| [docs/test-results.md](docs/test-results.md) | Per-scenario Copilot results, and the environment each was run in |
| [docs/history/](docs/history/README.md) | Archive of the earlier single-agent initiative |

Read next: [GUIDE.md](GUIDE.md), then `.github/skills/cobol-analysis/SKILL.md` as a canonical skill.
