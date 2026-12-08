# Guide: the "simple agents" architectural pattern

This guide explains the architectural pattern used by the production Copilot customization — the files that live in `.github/` inside this `simple-agents/` folder. It is written for a reader who wants to understand the pattern, evaluate its strengths and weaknesses, and compare it to the skills-based alternative in `../copilot-skills-lab/`.

The repository-root `guide/` folder documents how to **use** the implementation day-to-day. This document is about **what it is** as a pattern.

**One rule set per window.** Add exactly one of `simple-agents/` or `copilot-skills-lab/` as a workspace folder per VS Code window; both together load two conflicting rule sets. The skills lab is opt-in: see [../copilot-skills-lab/README.md](../copilot-skills-lab/README.md) and [../copilot-skills-lab/ADDING-A-SKILL.md](../copilot-skills-lab/ADDING-A-SKILL.md).

---

## 1. In one paragraph

A single COBOL-focused agent (`cobol-analyst`) is defined once. Five prompts (`/analyze-change`, `/document-program`, `/project-analysis`, `/revalidate-analysis`, `/log-anomaly`) are thin entry points that select that agent and frame a specific question. Rules, templates, and domain checklists live in `.github/copilot-instructions.md` and `.github/instructions/*.instructions.md`. Nothing about the architecture tries to be modular or orchestrated — the agent carries the whole workflow in its own definition, and discipline is enforced by Markdown rules the Copilot agent is required to follow. The state of any analysis lives in Markdown files the agent writes (`analysis-index.md`, `programs/<MEMBER>.md`, project-set `01`–`07`), not in the agent's memory.

---

## 2. The three roles

The implementation has exactly three roles, each with a well-defined place in the filesystem under `.github/`.

### 2.1 Agent — `.github/agents/cobol-analyst.agent.md`

One file. Defines the analyst persona: responsibilities and limits, inputs, the full workflow (progressive context gathering, analysis method, impact classification, existing-analysis handling, full vs. partial mode, challenge requirements), the domain-checklist routing table, the five response modes (simple question, code review, design change, production issue, documentation), writing-outputs rules, and change-control rules.

Every prompt sets `agent: cobol-analyst` in its frontmatter. Copilot activates this one agent and the agent then follows its own workflow regardless of which prompt invoked it.

### 2.2 Prompts — `.github/prompts/*.prompt.md`

Five files, one per Chat command:

| Prompt | Purpose |
|---|---|
| `/analyze-change` | Change requests, impact analysis, pre-development |
| `/document-program` | Technical documentation of a single program or job |
| `/project-analysis` | Full project set (overview → implementation plan → tasks → open questions) |
| `/revalidate-analysis` | Re-check an existing analysis against current sources |
| `/log-anomaly` | Record or update a test anomaly inside a project set |

Each prompt delegates to the agent and declares its own steps, output structure, and final-answer shape. The prompts never duplicate what the agent already specifies — they say "Follow the cobol-analyst agent" and then add the prompt-specific framing.

### 2.3 Instructions — `.github/instructions/*.instructions.md` + `.github/copilot-instructions.md`

Markdown files that Copilot attaches as context when triggered. Three categories:

**Global** — `.github/copilot-instructions.md`. Attached to every request. Contains the evidence model (`Confirmed` / `Inference` / `Unknown` with 0–100 confidence scores), the no-fabrication rules, the `Required next:` minimum format, fixed-wording terms (`To be confirmed`, `Not validated in the current environment.`), security rules, and style rules including the "chat does not restate what was written to files" principle. Also carries the French-language exception rule.

**Output structure** — `analysis-output.instructions.md`, `project-output.instructions.md`, `traceability.instructions.md`. Read when writing analysis files. Define output-folder resolution, the files to create under which conditions, the per-program/per-job template, the project-set template (`01`–`07`), the provenance record format, the finding format, the full `Required next:` format with example, and the traceability chain.

**Domain checklists** — `cobol.instructions.md`, `jcl.instructions.md`, `db2.instructions.md`, `vsam.instructions.md`, `cics.instructions.md`, `mq.instructions.md`. The agent reads the one(s) whose markers appear in the artifact (e.g., `EXEC SQL` triggers `db2.instructions.md`; `MQOPEN` triggers `mq.instructions.md`). Each checklist has three sections: "Check when present" (the risks to look for), "Do not claim without evidence" (what the agent must not state without a cited source), and "Cite as" (which traceability reference block to use).

**Language** — `french.instructions.md`. A canonical translation table loaded on demand only when the user's request is in French. English requests do not load it.

---

## 3. How a request flows through

Concrete walkthrough of `/document-program ZZPROG1`:

1. **Copilot attaches `.github/copilot-instructions.md`** to the request as context. Global rules are now in play.
2. **The prompt `document-program.prompt.md` loads.** Its frontmatter sets `agent: cobol-analyst`.
3. **Copilot activates the `cobol-analyst` agent** by loading `cobol-analyst.agent.md`. The agent's full workflow is now in context.
4. **The user's text ("ZZPROG1 — analyze its purpose") is parsed.** Per the prompt's Step 1, the agent locates the artifact by name.
5. **The agent reads the raw source** of `ZZPROG1` from the workspace (local `programs/` folder or a Zowe data-set folder named `[SDEV]…`).
6. **Domain checklists load by marker.** The agent sees `PROGRAM-ID` and `EXEC SQL`, so it reads `cobol.instructions.md` and `db2.instructions.md`.
7. **Dependencies are mapped one level deep.** Called programs, copybooks, DD names, DB2 tables, CICS commands, MQ queues.
8. **For each dependency with an existing analysis file**, the agent (per the "existing analysis reuse" rule in the workflow) asks the user whether to reuse that analysis as `Inference`-level context or re-read the raw source.
9. **The agent reads `analysis-output.instructions.md` and `traceability.instructions.md`** before writing anything.
10. **The output folder is picked** by the resolution order: user-given path → existing matching `analysis-index.md` → fallback `analysis/<slug>/`.
11. **The agent writes `programs/ZZPROG1.md`** using the per-program template, with every statement labeled `Confirmed` / `Inference` / `Unknown` and cited via the appropriate reference block.
12. **The chat answer** gives the output root path, a short summary, impact/dependency counts, overall confidence, and `Required next:` for anything missing. Full lists live in the files, not in chat.

Every one of these steps is defined by Markdown rules the agent is required to follow. There is no code, no orchestration logic, no state machine — just discipline enforced by instruction files.

---

## 4. The evidence model

Non-negotiable, used throughout:

- **Confirmed** — directly evidenced in raw source read by the agent in this run. Must be cited (file + src:n or md:n).
- **Inference** — reasoned from evidence, not directly stated. A statement supported only by code comments, documentation, an earlier analysis, or a user statement is `Inference` at most. Carries a 0–100 confidence score with a one-line justification.
- **Unknown** — not determinable from available artifacts. Comes in two flavors: `Unknown (not analyzed)` for out-of-scope items; `Unknown (assumed: ...)` when the agent must proceed with a working assumption.

Every claim, impact classification, finding, and traceability link gets one label. Significant findings and the overall analysis carry a score with a justification. The agent is forbidden from inventing a program name, SQLCODE, abend, file-status, dataset name, or any artifact that isn't in the workspace or stated by the user.

This evidence model is the single most important architectural property of this approach: it is what makes the output trustworthy for mainframe maintenance work.

---

## 5. State lives in files, not in the agent

A key design choice. Instead of the agent remembering what it did last turn, every piece of state is written to a Markdown file in the user's analysis workspace:

- Analysis conclusions and provenance → `analysis-index.md`
- Per-artifact deep dive → `programs/<MEMBER>.md`, `jobs/<JOB>.md`
- Open questions with user-fillable `Answer:` fields → `06_open_questions.md`
- Tasks → `04_tasks.md`
- Progress → `05_progress.md`
- Anomalies → `07_anomalies.md`
- Version history → appended to `analysis-index.md`

On a re-run, the agent reads these files back and treats their content as a **hypothesis** to be validated against current sources. Confirmed items that still match the source stay. Unsupported items get relabeled. The design calls earlier analyses "a hypothesis until the current sources confirm it".

This has two consequences: the system is **safe to interrupt and resume** across days or weeks, and it is **auditable** — anyone can read the Markdown and see what the agent concluded and why.

---

## 6. How domain checklists are routed

The checklist-loading rule is deliberately simple: the agent reads whichever checklist whose markers appear in the artifact being analyzed. The marker table lives in `.github/agents/cobol-analyst.agent.md` under "Domain checklists":

| Marker in content | Checklist loaded |
|---|---|
| `IDENTIFICATION DIVISION`, `PROGRAM-ID`, `COPY` | `cobol.instructions.md` |
| `//<name> JOB`, `EXEC PGM=`, DD statements | `jcl.instructions.md` |
| `EXEC SQL`, `DECLARE … CURSOR`, `SQLCODE` | `db2.instructions.md` |
| `ORGANIZATION IS INDEXED`, `DEFINE CLUSTER`, `IDCAMS` | `vsam.instructions.md` |
| `EXEC CICS`, `DFHCOMMAREA`, BMS maps | `cics.instructions.md` |
| `MQOPEN`, `MQPUT`, `MQGET` | `mq.instructions.md` |

A single program commonly matches several (e.g., a COBOL program with `EXEC SQL` + `EXEC CICS`). The agent loads all applicable checklists.

The checklists also carry `applyTo` glob patterns so that Copilot *may* auto-attach them when editing a matching file — but the agent's marker-based routing is the authoritative mechanism; `applyTo` is treated as a convenience.

---

## 7. Prompts are thin — the agent does the work

The five prompts are each 30–80 lines. They do not duplicate the agent's workflow. A typical prompt structure:

1. Frontmatter: `agent: cobol-analyst`, tool list, argument hint.
2. One-line pointer: "Follow the cobol-analyst agent — its Inputs, Workflow, Domain checklists, and Writing outputs apply here and are not repeated."
3. Input: how to parse the user's text; what to ask if empty.
4. Steps: 5–12 numbered steps specific to this task (interpret / discover / inspect / document / collect missing).
5. Outputs: which files to create under which conditions.
6. Final answer: the shape of the chat response (summary, counts, confidence, `Required next:`).

This split works because the agent carries the invariant discipline (evidence, no fabrication, never writing into `.github/` folders), while each prompt carries the task-specific framing. New prompts can be added without touching the agent.

---

## 8. Human checkpoints

The design deliberately keeps checkpoints few and focused:

- **Empty input** → ask what to analyze.
- **Multiple matching earlier analyses** → list and ask which to use.
- **Zowe `[SDEV]…` bracket folder** → agent handles with `listDirectory` / `readFile` (user told it the folder name in the request; no mid-run question).
- **Existing dependency analysis found** → batch-list candidates with path, `Last updated`, confidence; ask per-candidate whether to reuse as `Inference` or re-read raw source.

No surprise questions. No chatty confirmations. The agent proceeds unless it genuinely cannot continue without input.

---

## 9. Strengths of this pattern

- **Correctness is easy to reason about.** One agent file, five prompt files, eleven instruction files. A reviewer can read the whole thing in an afternoon and understand exactly what the agent will do.
- **The evidence model is uniform.** Confirmed/Inference/Unknown labels mean the same thing everywhere; no translation between skills or layers.
- **State is portable.** All state is in Markdown in the user's workspace. Switch machines, switch tools, hand off to a colleague — the artifacts travel.
- **Progressive context gathering is explicit.** The agent reads only what the current question needs; no "preload everything" mindset.
- **Checklists are decoupled from workflow.** Adding a seventh domain (e.g., IMS, VSAM/CICS extensions) is adding one more `*.instructions.md` file plus one row in the marker table.
- **Easy to extend with new prompts.** The agent provides the shared workflow; prompts frame specific tasks.
- **No orchestration bugs are possible.** There is nothing to orchestrate.

---

## 10. Weaknesses

- **One large agent file.** `cobol-analyst.agent.md` carries the whole workflow (~130 lines after optimization). Every prompt loads it in full even if a given prompt only needs part of it.
- **Duplicated loading cost.** `analysis-output.instructions.md` + `traceability.instructions.md` + applicable domain checklists are read on every analysis-writing run, whether or not the current task needs every section. Partial deferral helps but doesn't eliminate the overhead.
- **No native branching granularity.** The workflow is linear; the agent can't lazily load only the half of a checklist it needs. It's "load the whole checklist or none".
- **Prompt/agent delegation is implicit.** The agent and prompts have co-evolved; a reader has to hold both in their head to follow a flow. There is no formal interface definition.
- **Growth creates duplication risk.** As the agent and output instructions grow, rules that *should* be in one place drift into two (the evidence-label definitions, the `Required next:` format, the finding format have all duplicated in the past and had to be de-duplicated).
- **Hard to version per-domain.** A change to the COBOL checklist cannot be versioned independently of the rest of the system; everything is in one repo with one version history.

---

## 11. When to prefer this pattern

- You have **one domain** (or a small, closely related set) with a **shared workflow** across all tasks. Mainframe analysis is a good fit.
- Your users are **comfortable with a few prompts and one agent** and prefer predictability over flexibility.
- You value **auditability** (one agent file, one evidence model, one trace format) over modularity.
- You expect **slow growth** in the number of distinct workflows — maybe three to seven prompts, not thirty.
- You want **minimal orchestration** and are willing to accept redundant loading as a cost.

If any of these flip (many domains with different workflows; need for independent versioning of components; routine addition of specialized sub-workflows), consider the skills-based approach in `../copilot-skills-lab/`.

---

## 12. What to read next

- **The agent itself:** `.github/agents/cobol-analyst.agent.md`. Short enough to read front to back.
- **The global rules:** `.github/copilot-instructions.md`. The evidence model and style rules in one place.
- **A prompt:** `.github/prompts/document-program.prompt.md` is the cleanest example of the thin-wrapper pattern.
- **A domain checklist:** `.github/instructions/cobol.instructions.md` to see the three-section pattern (check / don't claim / cite as).
- **The provenance format:** `.github/instructions/traceability.instructions.md`.
- **The project-set structure:** `.github/instructions/project-output.instructions.md`.

- **For the alternative:** `../copilot-skills-lab/GUIDE.md`.
- **For the end-user documentation:** `../guide/README.md`.
