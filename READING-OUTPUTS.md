# Reading the outputs

How to read, check and act on what Copilot answers in chat and on the files `documentation-generation` writes. Setup and the daily flow are in [README.md](README.md); symptoms are in [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

## Where the files are

- `/analyze-program` and any read-only skill answer **in chat only**. Nothing is written.
- `/impact-analysis`, `/plan-tests`, `/generate-documentation` and `/generate-ctd` declare `Writes files: yes`. The **first line** of their answer names the output root; start there.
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
| `resolved-questions.md` | The archive of answered and obsolete questions, appended in ID order. Present only once something has been resolved | Check that your answer was applied and look up where a requirement came from |
| `ctd.md` | The CTD (technical design document): a reader-facing render of evidence the other files already hold. Present only when you asked for a CTD | Read it as the design hand-off; see `## Reading a CTD` below |
| `tests/test-plan.md`, `tests/test-cases.md`, `tests/test-data.md`, `tests/io-validation.md` | The unit-test plan derived by `test-planning` and rendered here. Present only when test planning produced content; `io-validation.md` only when file-based testing is in scope | Execute the cases and fill in the results yourself; see `## Reading the test files` below |

An artifact seen only through a reference, a search hit or a partial read gets a **row in the index, not its own file**. A section without evidence says `Unknown - To be confirmed`. There are no empty or "N/A" files, and every written file is registered in the index.

**Project set.** When the index says `Set type: project`, the output root also holds flat files `01_overview.md` (objective, scope, components, phase, mode, overall confidence, `Language:`), `02_analysis.md` (requirements - the source of truth for `REQ-nn` - current behavior, impact, findings, Sources, traceability), `03_implementation_plan.md` (order of work, per-artifact changes, proposed snippets), `04_tasks.md` (`TSK-nn`), `05_progress.md` (phase, per-artifact status, blockers, update log) and `06_open_questions.md` (the `Q-nn` items still `Open`). All six are always written, and exactly one version-history entry is appended per run. `resolved-questions.md` sits beside them but is additional and conditional: it appears only when a question has been answered or declared obsolete.

## Reading a CTD

`ctd.md` appears when the index says `Set type: ctd`, normally after `/generate-ctd`. It is the one file written for colleagues rather than for the next run, and it **adds nothing**: every statement in it was established by the read-only skills and already carries a label and a citation elsewhere in the set. If a claim looks new, treat it as a red flag.

Six sections, in this order:

| Section | What it tells you |
|---|---|
| Summary | The objective in one short paragraph, then a general description of the development |
| Design | Scope and rules (business and technical rules **only as cited**; an uncited rule reads `Unknown - To be confirmed`), then input and output files, programs, copybooks and jobs |
| Data | Data structures and elements, SQL queries with their purpose and logic, transformations and dependencies, written so the data flow is followable without opening the code |
| Open points | Only items still open. Omitted entirely when nothing is open, which is the normal state of a final CTD |
| Tests | The testing approach and the tests performed or planned |
| Reference documents | The documents, specifications and technical references used, from the Sources provenance table |

- **Short entries are the default.** Each file, program, copybook and job in scope gets 2 to 5 lines - what it is, its role in this development, what changes, and a label. An artifact that was only referenced, never read in full, is marked `Unknown (not analyzed)` for whatever was not established, with a `Required next:` item when it matters.
- **Ask for depth per artifact**, never for the whole document: "in depth: ZZBILL01", "detailed analysis of ZZBILL01". That expands only that subsection, or points you at the existing `programs/ZZBILL01.md`, `copybooks/<MEMBER>.md` or `jobs/<JOB>.md` page.
- **Ask for plain language** when you need it ("explain this in plain language"): a short plain-language paragraph is then added to the section you named, or to Summary and Data for a general request. It is never added unasked, because standard mainframe concepts are not explained unless you ask.
- **A missing section is deliberate.** A section with no evidence is omitted rather than left empty or filled with "N/A". A needed-but-missing value inside a section reads `To be confirmed` and comes with a `Required next:` row.
- **Tests makes no claims.** It renders only test evidence you reported or that is evidenced in the workspace. Otherwise it says `Not validated in the current environment.` and raises a `Required next:` item. A result you did not report is never stated.
- **Open points is not the register.** The open items live in `06_open_questions.md` (or the index `## Required next` for a single-artifact set) and resolved ones in `resolved-questions.md`; answer them there, as described below, not in `ctd.md`.
- **Headings follow the task language**, so a French task gives `Synthèse / Conception / Données / Points ouverts / Tests / Documents de référence`. This is the only output where that happens. Inside the document every machine-read marker still stays English: the labels, `Required next:`, `To be confirmed`, `Not validated in the current environment.`, the status terms, the impact classes, `Set type:`, the ID prefixes and the `YYYY-MM-DD` date format. Rules: `.github/skills/documentation-generation/references/ctd-rules.md`.

## Reading the test files

The `tests/` files appear only when test planning produced content, normally after `/plan-tests`. `test-planning` decides what to test and is read-only; `documentation-generation` writes the files. Nothing in them is a test result.

| File | What it tells you | What you do with it |
|---|---|---|
| `tests/test-plan.md` | Subject and change, the components to test with the reason for each, the scenario table (type positive or negative, condition normal, boundary or exceptional, what to verify, how it is observed, label), the dependencies covered, and what is deliberately out of scope | Check the coverage against the change you are making, and the `Required next:` gaps |
| `tests/test-cases.md` | One block per case: `Test case ID`, `Objective`, `Preconditions`, `Input data`, `Execution steps`, `Expected result`, `Actual result`, `Status`, `Comments` | Execute each case and record what happened |
| `tests/test-data.md` | Per scenario: the conditions the data must satisfy, candidate existing data with its citation, whether to reuse or create, how to prepare it, and what makes data unsuitable | Prepare the data through your normal process |
| `tests/io-validation.md` | Only for file-based testing: input files with their structure and record layout, the values each scenario requires, the expected output files and how to validate them field by field | Build the inputs and compare the outputs field by field |

- **`Actual result` and `Status` are yours to fill.** They are written empty on purpose and are never pre-filled. A filled `Actual result`, or a `Status` of `Tested` or `Production validated` without `reported by user`, is a defect: see `## Red flags`.
- **No test result is ever stated.** Nothing here was compiled, bound, run or tested, so a claim about an outcome reads `Not validated in the current environment.` Report what you ran and the result is recorded as reported by you.
- **Data conditions, not invented values.** A dataset or member name appears only if it is cited from the workspace; otherwise it reads `Unknown - To be confirmed` with a `Required next:` item. A dataset named in JCL is a name, not evidence that it holds suitable data, and no record count or volume is ever stated.
- **Dependencies come from the impact analysis.** A dependency nobody analyzed is `Unknown (not analyzed)` with a `Required next:` item rather than a guessed test. Run `/impact-analysis` first if the plan is thin there.
- **Gaps are listed, not filled.** A condition the code or the JCL does not actually handle is not turned into a testable case; it is reported as `Unknown` with a `Required next:` item.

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
- In a project set, chat and the index list the Blocking items in full plus a Non-blocking count; the register of open items is `06_open_questions.md` and the archive of resolved ones is `resolved-questions.md`. Format: `shared/templates/required-next-format.md`.

## IDs: REQ-, Q-, TSK-, ANO-, JCLR-, DOC-, CE-, CON-

| ID | Meaning | Closed by status |
|---|---|---|
| `REQ-nn` | Requirement, held in `02_analysis.md`, which is the source of truth for requirements. `REQ-01` is the change itself; the others come from the request, from `documents/` (keeping the document's own identifier such as `BR-02` as a Source ID) and from answered questions, cited as `(from Q-nn)` | - |
| `Q-nn` | Question. While `Status: Open` it lives in a project set's `06_open_questions.md`, or in the `## Required next` section of the index for a single-artifact set | `Answered` or `Obsolete`, after which it moves to `resolved-questions.md` |
| `TSK-nn` | Task in `04_tasks.md` | `Done` |
| `ANO-nnn` | Anomaly. Reserved in the ID convention (`shared/terminology/mainframe-glossary.md`); no skill in this repository writes an anomaly register | `Closed` or `Rejected` |
| `DOC-nn` | One document in the documents folder of a retro set, in `documents-index.md`. Its relation and type are Inference at most | `Selected` or `Excluded` by the user |
| `CE-nnn` | One consolidated entry in `consolidated/<group>.md`: a quotation from the source documents, in their language, with its sources | Never closed; it can be marked `Conflict (CON-nn)` |
| `CON-nn` | A disagreement between two documents, in `conflicts.md`. Neither side is chosen | Stays open until the user decides, or the code is compared |
| `JCLR-<CAT>-nnn` | Company JCL rule in `.github/skills/jcl-analysis/references/jcl-local-rules.md`. Not part of an analysis set: it lives in the skill and outlives any one run. Only `Validated` entries guide analysis, and each supports `Inference` at most, never `Confirmed` | `Rejected`, `Superseded` or `Stale`; a `Validated` entry is never edited, only superseded |

IDs are never renumbered and never reused: a new item takes the next free number, and a number stays reserved even after its item is resolved. Nothing is deleted either, but a resolved `Q-nn` does **move**: the whole item is taken out of the open register and appended verbatim to `resolved-questions.md`, with its `Answer:`, both dates and its final status. So a gap in the `Q-nn` numbering in `06_open_questions.md` is normal - the missing numbers are in `resolved-questions.md`, and no number should ever appear in both files or be absent from both. Each run appends exactly one version-history entry to the index, and the same line to the `05_progress.md` update log in a project set.

## How to answer open questions

1. Open `06_open_questions.md` (for a single-artifact set, the `## Required next` section of `analysis-index.md`) and start with the Blocking items.
2. Write your answer in the item's `Answer:` field. **Change nothing else**: leave the ID, the `[Blocking]` marker, `Category:`, `Type:`, the question text, the dates and `Status: Open` exactly as they are. The next run needs them to apply the answer.

   ```text
   Q-03 [Blocking]
   ...
   Status: Open
   Answer: ZZRATE02 is in SYN.BILL.COBOL; member downloaded to programs/ on 2026-12-05.
   ```

3. If the answer is an artifact, retrieve it into `programs/` (or `documents/` for a converted document) and say so in the answer.
4. Re-run `/generate-documentation` on the same subject. Before writing anything, update mode reads the open register and applies every filled `Answer:`: it creates or updates the matching `REQ-nn` in `02_analysis.md` citing the `Q-nn`, adjusts scope in `01_overview.md` and the plan in `03_implementation_plan.md` / `04_tasks.md` if the answer changed them, adds a Sources row if an artifact arrived, then sets the item to `Status: Answered` (or `Obsolete`) and **moves the whole item to `resolved-questions.md`**, logging it in `05_progress.md` and in the index version history. It also treats the existing set as a hypothesis and reclassifies each earlier conclusion as still confirmed, partly confirmed, changed, unsupported or obsolete.
5. Check the result: the item is gone from `06_open_questions.md`, present in `resolved-questions.md` with your answer intact, and a `REQ-nn` carries it forward. An empty `Answer:` is left untouched and stays Open - no answer is ever invented for you.
6. Remember the label rules: an answer you give is your statement, so the requirement derived from it is `Inference` (with a score) at most until a source confirms it. The dataset, member and retrieval date you state stay `Confirmed` as provenance; a local folder name alone is not evidence of a dataset name.

**Never delete a question yourself**, not even one you consider irrelevant: write the reason in `Answer:` instead, and the next run marks it `Obsolete` and moves it. Deleting it loses the only record of where a requirement came from.

## Task language

- You state it, once, in the request: `Task language: English` or `Task language: French`, or append `lang: en|fr` to a prompt argument. Unstated means English. It is never guessed from the language your request happens to be written in, so a French-worded follow-up does not switch an English task.
- The answer's first line restates it, for example `Task language: French`. It holds for the whole task and changes only when you state a new one.
- It is persisted, not remembered: a `Language: en | fr` field in the index `## Mode and status` block and in `01_overview.md`. On a re-run the recorded value wins unless you restate it.
- **In your language:** chat answers and explanations, and the narrative prose in the files - objective, scope, flow and behaviour descriptions, summaries, finding sentences, the values of `Reason:` / `Needed to determine:` / `Recommendation:`, confidence justifications, and comments added to files.
- **Always English:** section headings and table headers (other files link to them as anchors and you grep them), field names and keys, the labels `Confirmed` / `Inference` / `Unknown` / `Unknown (not analyzed)` and their bands, the fixed phrases (`To be confirmed`, `Not validated in the current environment.`, `Proposal - Not validated in the current environment.`), the status terms, the impact classes, `Blocking` / `Non-blocking`, `Status` / `Answer` / `Date`, reference-block keys, `src:` / `md:`, the ID prefixes, `YYYY-MM-DD`, file and folder names, and markers such as `Set type:`, `Mode:`, `Phase:`, `Language:`, `Writes files:`, `Required next:` and `Suggested next:`. Translating them breaks detection and makes two runs incomparable.
- **Never translated:** code identifiers, source constructs and quoted source lines.
- So a French set reads as French prose under English headings. The six section headings of `ctd.md` are the single exception, because that document is read by colleagues and nothing anchors to or greps its headings; see `## Reading a CTD` above. Glossary and a worked paragraph: `shared/references/language.md`.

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
- A test case in `tests/test-cases.md` that arrives with `Actual result` or `Status` already filled in, or a dataset, member or record count in `tests/test-data.md` that carries no citation and is not marked `Unknown - To be confirmed`.
- Renumbered or reused IDs, empty files, or output written into `.github/`, `shared/` or a source folder.
- A `Q-nn` that is in neither `06_open_questions.md` nor `resolved-questions.md`, or in both. A number simply absent from the open register is **not** a red flag: the item was resolved and moved.
- An answer you wrote that produced no `REQ-nn` and no version-history entry, or a translated marker (`Set type:`, a label, or a heading anywhere but in `ctd.md`) in a non-English set.

If you see one, ask for a revalidation with `/generate-documentation <path to analysis-index.md>` and report it as described in [TROUBLESHOOTING.md](TROUBLESHOOTING.md).
