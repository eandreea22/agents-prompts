# Reading the outputs

How to read, check, and act on the files the agent writes into `analysis/`, and how to answer its questions.
See also: [guide index](README.md), [04-project-workflow.md](04-project-workflow.md), [03-prompts.md](03-prompts.md), [project-output rules](../simple-agents/.github/instructions/project-output.instructions.md), [traceability rules](../simple-agents/.github/instructions/traceability.instructions.md).

## Where the files are

- The first line of every chat answer that writes files names the output root. Start there.
- A project set (`/project-analysis`, `/log-anomaly`) goes flat into `analysis/` next to `documents/`, or into `analysis/<project-slug>/` if `analysis/` already holds another project.
- Other prompts write to a path you give, to an existing analysis of the same subject, or to `analysis/<slug>/` (slug from the change id, program, or job name).
- Nothing is ever written into `.github/` folders or your source folders. If you find output there, see [07-troubleshooting.md](07-troubleshooting.md).

## Project set, file by file

Suggested reading order: `analysis-index.md`, `06_open_questions.md` (what blocks progress), `01`, `02`, then the rest.

| File | What it tells you | What you do with it |
|---|---|---|
| `analysis-index.md` | `Set type: project`, phase, open anomaly count, file registry (`Files` table), Blocking `Required next` items, version history | Check the phase, the Blocking items, and the latest version-history entry |
| `01_overview.md` | Description, business objective, scope in/out, components, phase, mode (full or partial), overall confidence | Confirm the agent understood the project and its scope |
| `02_analysis.md` | Requirements `REQ-nn` (with Source ID), current behavior, direct/indirect/potential impact, findings, document/code conflicts, Sources table, traceability chain | Review impact and conflicts; conflicts need a stakeholder decision |
| `programs/<MEMBER>.md`, `jobs/<JOB>.md` | Only for directly impacted artifacts read in full: purpose, inputs/outputs, flow, evidence, and a `Required modifications` table (location, current text, change, `REQ-nn`, label) | Use as the change specification per member |
| `03_implementation_plan.md` | Order of work, changes per artifact, code proposals, compile/bind/test/rollback considerations | Review proposals (see "Reviewing code snippets safely") |
| `04_tasks.md` | `TSK-nn` tasks: category (analysis, dev, test, doc, deploy), artifact, dependencies, links, status (To do, In progress, Blocked, Done) | Plan and assign work |
| `05_progress.md` | Phase, per-artifact status, blockers, next actions, update log | Track the project; statuses change only when you report them |
| `06_open_questions.md` | Full register of open questions `Q-nn`, Blocking first | Answer them (see below) |
| `07_anomalies.md` | Test anomalies `ANO-nnn`, created by the first `/log-anomaly` | Follow severity and status |
| `diagrams.md` | Optional Mermaid diagram, only when evidence supports it | Treat a partial diagram as partial |

An artifact the agent only saw through a reference, a search hit, or a partial read gets a row in `02_analysis.md`, not its own file. A section without evidence says `Unknown - To be confirmed` and links the `Q-nn` that would resolve it. There are no empty or "N/A" files.

Outside project mode, a set holds `analysis-index.md` plus only what is needed: `impact.md` or `traceability.md` when the section is too long for the index, `programs/`/`jobs/` files for in-depth analysis, `implementation.md` or `tasks.md` only when you ask, and `diagrams.md`. Open questions then stay in the index `Required next` section ([analysis-output rules](../simple-agents/.github/instructions/analysis-output.instructions.md)).

## Labels and confidence

| Label | Meaning | How to check it |
|---|---|---|
| `Confirmed` | Evidence in the code, JCL/PROC, copybook, or DDL/resource definition itself | A citation must point to that artifact (for example `src:118` with quoted text). Open the file and look |
| `Inference` | Reasoned from evidence, or supported only by documents, comments, earlier analyses, or your statement | Read the named source and the score; decide whether the reasoning holds |
| `Unknown` | Cannot be established from the workspace: `Unknown (not analyzed)` or `Unknown (assumed: ...)` | Usually paired with `To be confirmed` and a `Q-nn` or `Required next` item |

- Scores (0-100) follow the label, for example `Inference (60)`. Bands: 0-20 very low, 21-40 low, 41-60 medium, 61-80 high, 81-100 very high. The overall confidence has a one-line justification.
- `To be confirmed` is wording that goes with Unknown, not a label of its own.
- `Not validated in the current environment.` means nothing was compiled, run, or tested.
- `Original not checked - To be confirmed` means the conclusion comes from a Markdown copy of source, not the raw member.
- Citations: `src:<n>` is a line in the raw source file; `md:<n>` a line in a Markdown copy. They are never converted into each other.
- Mode `partial` means artifacts were missing; conclusions are weaker and the missing items are listed.

## Required next: Blocking vs Non-blocking

- `Blocking`: without the item, no Confirmed or Inference conclusion is possible on an in-scope question. Resolve these first.
- `Non-blocking`: improves confidence or completeness only.
- Each item gives the type and name, `Category` (missing source artifact, missing documentation, dependency question, stakeholder decision, environment/runtime question), `Reason`, `Needed to determine`, `Retrieve` (dataset or Zowe path only if visible, otherwise `Unknown - To be confirmed`), and `Owner` (or `Unknown`).
- The agent never invents library names: if `Retrieve` says Unknown, find the library yourself.
- System members (SQLCA, DSNTIAR, DFHAID, IDCAMS, CSQ* copybooks, and similar) are never requested.
- In a project set, the chat answer and the index list only the Blocking items; the full register is `06_open_questions.md`, numbered `Q-nn`.

## IDs: REQ-, Q-, TSK-, ANO-

| ID | Meaning | Closed by status |
|---|---|---|
| `REQ-nn` | Requirement; `REQ-01` is the change itself, others come from the description and `documents/` (the document's own ID, for example `BR-02`, is kept as Source ID) | - |
| `Q-nn` | Open question | `Answered` or `Obsolete` |
| `TSK-nn` | Task | `Done` |
| `ANO-nnn` | Test anomaly | `Closed` or `Rejected` |

IDs are never renumbered, reused, or deleted; new items take the next free number. Closed items keep their row and the reason. Each run adds exactly one entry to the index Version history (and the same line to the `05_progress.md` update log), for example `Q-01 Answered, TSK-04 added`.

Anomaly severity: `Blocking` stops testing or a release, `Major` wrong results without workaround, `Minor` with workaround or limited effect, `Cosmetic` layout or text only. Status flow: New -> Analyzing -> Fix proposed -> Awaiting retest -> Closed (back to Analyzing on a failed retest; Rejected from any status with a reason). `Closed` is written only as `reported by user YYYY-MM-DD`.

## How to answer open questions

1. Open `06_open_questions.md` and start with the Blocking items.
2. Write your answer in the `Answer:` field of the question. Keep the rest of the item as it is. Example:

   ```text
   Q-03 [Blocking]
   ...
   Status: Open
   Answer: CUSTVAL is in SYN.CUST.COBOL; member downloaded to programs/ on 2026-10-07 (synthetic example).
   ```

3. If the answer is an artifact, retrieve it into `programs/` (or `documents/` for converted documents) and say so in the answer.
4. Run `/project-analysis` with no text. The agent reads `06_open_questions.md` first, applies your answers, and is expected to mark the questions `Answered` with the date (expected behavior).
5. Remember the label rules: an answer you give is your statement, so it is Inference at most until the source confirms it. Dataset, member, and retrieval date you state stay Confirmed as provenance.

Do not delete questions you consider irrelevant; write the reason in `Answer:` so the agent can mark them `Obsolete`.

## Reviewing code snippets safely

Proposals in `03_implementation_plan.md` and rows of `Required modifications` are drafts, never applied changes.

- Each snippet is headed `Proposal - Not validated in the current environment.` and cites `Source:`, `Paragraph:`, and `Line: src:<n>`, then the current text verbatim, then the proposed text. A snippet without these is not reliable.
- Compare the quoted current text with the source line yourself. If it differs, the workspace copy may be outdated: check the `Retrieved` date in the Sources table against the current mainframe member.
- Check columns: COBOL column 7 indicator, Area A 8-11, Area B 12-72, nothing past 72; JCL nothing past 71, `//*` comments.
- Each `Required modifications` row needs a `REQ-nn` (or a `Q-nn` if unclear); a change without a requirement is a review finding.
- Apply changes yourself through your normal change process. Compile, bind, and test yourself; then report the result so `05_progress.md` can record it as `Compiled (reported by user YYYY-MM-DD)` (see [04-project-workflow.md](04-project-workflow.md)).

## Red flags

- `Confirmed` with no citation, or citing only a document or comment.
- A dataset, table, return code, or abend code you cannot find in the source or in your own input.
- `Compiled`, `Tested`, or `Closed` without `reported by user`.
- Renumbered or missing IDs, empty files, or files written into `.github/` folders or source folders.

If you see one, ask the agent to recheck with `/revalidate-analysis`, and report it as described in [07-troubleshooting.md](07-troubleshooting.md).
