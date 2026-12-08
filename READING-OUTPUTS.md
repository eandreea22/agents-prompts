# Reading the outputs

How to read, check and act on what Copilot answers in chat and on the files `documentation-generation` writes. Setup and the daily flow are in [README.md](README.md); symptoms are in [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

## Where the files are

- `/analyze-program` and any read-only skill answer **in chat only**. Nothing is written.
- `/impact-analysis` and `/generate-documentation` declare `Writes files: yes`. The **first line** of their answer names the output root; start there.
- Output root resolution (first match wins): a path you gave in the request, then an existing `analysis-index.md` matching the subject, then `analysis/<slug>/` at the root of the workspace folder holding the sources or `documents/`. Rules: `.github/skills/documentation-generation/references/output-structure.md`.
- Nothing is ever written into `.github/`, `shared/`, `documents/` or your source folders, and sources are never edited. If you find output there, see [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

## The file set

Suggested reading order: `analysis-index.md`, then the `Required next` register, then the per-artifact files.

| File | What it tells you | What you do with it |
|---|---|---|
| `analysis-index.md` | Subject, mode (full or partial), file registry, Sources (provenance) table, findings, impact and traceability sections, `Required next`, overall confidence, version history | Check the mode, the Blocking items and the latest version-history entry |
| `programs/<MEMBER>.md` | Only for a COBOL program analyzed in depth: purpose, inputs and outputs, flow, evidence, and a `Required modifications` table | Use as the change specification for that member |
| `copybooks/<MEMBER>.md` | Only for a copybook or DCLGEN read in full: every 01-level layout, offsets, sizes, `REDEFINES`, `OCCURS DEPENDING ON` | Use as the record contract |
| `jobs/<JOB>.md` | Only for a job read step by step: steps, programs run, DD-to-dataset, DISP and GDG, conditions, restart | Use for scheduling and operational impact |
| `impact.md` | The impact table when it outgrows the index (roughly 15 rows or 80 lines) | Review the direct / indirect / potential classification and its reasons |
| `traceability.md` | The traceability chain when it has more than roughly 10 rows | Check that every requirement reaches an artifact |
| `implementation.md`, `tasks.md`, `diagrams.md` | Only when you ask for them, or when evidence supports a Mermaid diagram | Treat a partial diagram as partial |

An artifact seen only through a reference, a search hit or a partial read gets a **row in the index, not its own file**. A section without evidence says `Unknown - To be confirmed`. There are no empty or "N/A" files, and every written file is registered in the index.

**Project set.** When the index says `Set type: project`, the output root also holds flat files `01_overview.md` (objective, scope, components, phase, mode, overall confidence), `02_analysis.md` (requirements, current behavior, impact, findings, Sources, traceability), `03_implementation_plan.md` (order of work, per-artifact changes, proposed snippets), `04_tasks.md` (`TSK-nn`), `05_progress.md` (phase, per-artifact status, blockers, update log) and `06_open_questions.md` (the full `Q-nn` register). All six are always written, and exactly one version-history entry is appended per run.

## Labels and confidence

| Label | Meaning | How to check it |
|---|---|---|
| `Confirmed` | Directly evidenced in raw source read during that run: code, JCL/PROC, copybook, DDL or resource definition | A citation must point at that artifact (for example `src:118` with the text quoted). Open the file and look |
| `Inference` | Reasoned from evidence, or supported only by documents, comments, an earlier analysis, or something you stated | Read the named source and the score, then decide whether the reasoning holds |
| `Unknown` | Not determinable from the workspace: `Unknown (not analyzed)` or `Unknown (assumed: ...)` | Usually paired with `To be confirmed` and a `Required next` item |

- Scores follow the label, for example `Inference (60)`. Bands: 0-20 very low, 21-40 low, 41-60 medium, 61-80 high, 81-100 very high. The overall confidence carries a one-line justification.
- `To be confirmed` is fixed wording that goes with Unknown, not a fourth label.
- `Not validated in the current environment.` means nothing was compiled, bound, run or tested.
- `Original not checked - To be confirmed` means the conclusion came from a Markdown copy of source because no raw member was available.
- Citations: `src:<n>` is a line in the raw source, `md:<n>` a line in a Markdown copy. They are never translated into each other.
- Mode `partial` means artifacts were missing, so conclusions are weaker; the missing items are listed.
- An item is never promoted from `Inference` to `Confirmed` without a new citation, and a `Confirmed` item from an earlier run is never downgraded without a stated reason.

Full rules: `shared/references/evidence-rules.md` and `.github/skills/documentation-generation/references/provenance.md`.

## Required next: Blocking vs Non-blocking

- **Blocking**: without the item, no `Confirmed` or `Inference` conclusion is possible on an in-scope question. Resolve these first.
- **Non-blocking**: improves confidence or completeness only.
- Each item gives `Type` and name, `Category` (missing source artifact, missing documentation, dependency question, stakeholder decision, environment/runtime question), `Reason`, `Needed to determine`, `Retrieve` and `Owner`.
- `Retrieve` names a dataset, member or Zowe path **only** if it is visible in the workspace or you stated it; otherwise `Unknown - To be confirmed`. Library names are never invented, so find the library yourself.
- IBM-supplied members (SQLCA, DSNTIAR, DFHAID, DFHBMSCA, IKJEFT01, IDCAMS, IEFBR14, CSQ* copybooks and similar) are never requested as missing.
- In a project set, chat and the index list the Blocking items in full plus a Non-blocking count; the full register is `06_open_questions.md`. Format: `shared/templates/required-next-format.md`.

## IDs: REQ-, Q-, TSK-, ANO-

| ID | Meaning | Closed by status |
|---|---|---|
| `REQ-nn` | Requirement. `REQ-01` is the change itself; the others come from the request and from `documents/`, keeping the document's own identifier (for example `BR-02`) as a Source ID | - |
| `Q-nn` | Open question in a project set's `06_open_questions.md` | `Answered` or `Obsolete` |
| `TSK-nn` | Task in `04_tasks.md` | `Done` |
| `ANO-nnn` | Anomaly. Reserved in the ID convention (`shared/terminology/mainframe-glossary.md`); no skill in this repository writes an anomaly register | `Closed` or `Rejected` |

IDs are never renumbered, reused or deleted: new items take the next free number and resolved items keep their row with the reason. Each run appends exactly one version-history entry to the index, and the same line to the `05_progress.md` update log in a project set.

## How to answer open questions

1. Open `06_open_questions.md` and start with the Blocking items.
2. Write your answer in the item's `Answer:` field and leave the rest of the item as it is:

   ```text
   Q-03 [Blocking]
   ...
   Status: Open
   Answer: ZZRATE02 is in SYN.BILL.COBOL; member downloaded to programs/ on 2026-12-05.
   ```

3. If the answer is an artifact, retrieve it into `programs/` (or `documents/` for a converted document) and say so in the answer.
4. Re-run `/generate-documentation` on the same subject. In update mode it treats the existing set as a hypothesis, applies your answers and reclassifies each earlier conclusion as still confirmed, partly confirmed, changed, unsupported or obsolete.
5. Remember the label rules: an answer you give is your statement, so it is `Inference` at most until the source confirms it. The dataset, member and retrieval date you state stay `Confirmed` as provenance; a local folder name alone is not evidence of a dataset name.

Do not delete a question you consider irrelevant - write the reason in `Answer:` so it can be marked `Obsolete`.

## Reviewing proposed code snippets safely

Snippets in `03_implementation_plan.md` and the rows of a `Required modifications` table are **marked proposals, never applied changes**. Copilot does not edit your source files.

- Each snippet is headed `Proposal - Not validated in the current environment.` and cites `Source:`, `Paragraph:` and `Line: src:<n>`, then the current text verbatim, then the proposed text. A snippet without these is not reliable.
- Compare the quoted current text against the source line yourself. If it differs, the workspace copy may be outdated: check the `Retrieved` date in the Sources table against the current member.
- Check the columns: COBOL column 7 indicator, Area A 8-11, Area B 12-72, nothing past 72; JCL nothing past 71, comments as `//*`.
- Every `Required modifications` row needs a `REQ-nn`, or a `Q-nn` when it is unclear. A change without a requirement is a review finding, not a change.
- Apply, compile, bind and test the change yourself through your normal change process, then report the result so it is recorded as `Compiled (reported by user YYYY-MM-DD)`. `Implemented`, `Reviewed`, `Compiled`, `Tested` and `Production validated` are distinct and are never set on your behalf.

## Red flags

- `Confirmed` with no citation, or citing only a document or a code comment.
- A dataset, table, return code or abend code you cannot find in the source or in your own input.
- `Compiled`, `Tested` or `Production validated` without `reported by user`.
- Renumbered or missing IDs, empty files, or output written into `.github/`, `shared/` or a source folder.

If you see one, ask for a revalidation with `/generate-documentation <path to analysis-index.md>` and report it as described in [TROUBLESHOOTING.md](TROUBLESHOOTING.md).
