# Project workflow: from documents to closing

Purpose: walk through the life of one project with the toolkit, from preparing the inputs to closing the project set, using one worked example.

See also: [README](README.md) | [01 Getting started](01-getting-started.md) | [03 Prompts](03-prompts.md) | [05 Reading the outputs](05-reading-the-outputs.md) | [07 Troubleshooting](07-troubleshooting.md)

> Status: the steps follow the current `.github` files. Results described as "expected" have not yet been checked in a real corporate Copilot run (test T-023 pending).

## The lifecycle at a glance

| Phase | You do | You run | Main files touched |
|---|---|---|---|
| 1. Prepare | Convert documents, download sources | - | `documents/`, `programs/` |
| 2. Analyze | Describe the project | `/project-analysis <description>` | `analysis-index.md`, `01`-`06`, `programs/<MEMBER>.md` |
| 3. Clarify | Answer questions, fetch missing members | `/project-analysis` (no text) | `06_open_questions.md` and the rest of the set |
| 4. Develop | Change the code in your normal process, report status | `/project-analysis` with a status note | `05_progress.md`, `04_tasks.md` |
| 5. Test | Report anomalies and retests | `/log-anomaly` | `07_anomalies.md`, `04`, `05`, `06`, index |
| 6. Close | Confirm everything is resolved | `/project-analysis` with a closing note | `01_overview.md`, `05_progress.md`, index |

The phase recorded in the set is one of `Analysis`, `Development`, `Testing`, `Closed` ([project-output](../simple-agents/.github/instructions/project-output.instructions.md)).

## Worked example (synthetic)

All names below are **synthetic** test data, not a real application: change request `CR-SYN-001` ("extend customer status code to 2 characters"), programs `CUSTBAT`, `CUSTDB2`, `CUSTINQ`, copybooks `CUSTREC`, `DCLCUST`, jobs `CUSTJOB`, `CUSTVDEF`, data sets `SYN.CUST.*`. Use your own names in a real project.

## 1. Prepare the inputs

Folder layout of the analysis workspace (setup: [01 Getting started](01-getting-started.md)):

```text
<analysis-folder>/
  documents/   change-request.md, CUST-functional-spec.md, CUST-test-plan.md
  programs/    CUSTBAT.cbl  CUSTDB2.cbl  CUSTINQ.cbl  CUSTREC.cpy  DCLCUST.cpy  CUSTJOB.jcl  CUSTVDEF.jcl
  analysis/    (written by the agent)
```

1. **Documents.** Convert business documents (Word, PDF) to Markdown with the existing converter and put them in `documents/`. In the example, `CUST-test-plan.docx` must be converted first; a `.docx` left as is will be listed as `Unknown (not analyzed)` with a request to convert it.
2. **Sources.** Download the members raw into `programs/` with Zowe Explorer **Download All Members...** (untick Generate Directory Structure, set Override File Extension), or add the data set with **Add to Workspace**. Do not convert source to Markdown.
3. **Provenance.** Note the data set, member, and retrieval date of what you downloaded (for example `SYN.CUST.COBOL(CUSTBAT)`, 2026-10-06). The agent can mark the mainframe data set and member Confirmed (as provenance) only if you state them; a local folder name is not evidence of a data set name.
4. **Earlier analyses.** If an older analysis exists (in the example, a previous CUSTBAT analysis in another format), leave it where it is. The agent treats it as a hypothesis and links it; it never overwrites it.

## 2. First analysis

The prompt selects `cobol-analyst` itself. Pick your model in the model picker, then run:

```text
/project-analysis CR-SYN-001 extend customer status code from 1 to 2 characters; keep A, S, C meanings
```

Expected behavior:

- The first line of the answer names the output root, by default `analysis/` next to `documents/`.
- The set is written: `analysis-index.md` (`Set type: project`, `Phase: Analysis`), `01_overview.md` to `06_open_questions.md`, and `programs/<MEMBER>.md` only for directly impacted members read in full. `07_anomalies.md` is not created yet.
- The change becomes `REQ-01`; document rules keep their own ID in a Source ID column (for example `BR-02`).
- A called program that is not in the workspace is not guessed. In the example, `CUSTBAT` calls `CUSTVAL`, which is not in `programs/`; expect it as a `Q-nn` item with a Retrieve hint (library `Unknown - To be confirmed` unless visible).
- Code proposals appear in `03_implementation_plan.md` under `Proposal - Not validated in the current environment.` Your source files are not changed.

Read the result with [05 Reading the outputs](05-reading-the-outputs.md).

## 3. Answer open questions and re-run

`06_open_questions.md` is the full register of `Q-nn` items, Blocking first. For each one you can resolve:

1. Write the answer in the item's `Answer:` field (for example "CUSTVAL downloaded to programs/ from SYN.CUST.COBOL, 2026-10-07" or "Business confirms: pad old values with a space").
2. Retrieve the missing members into `programs/` through Zowe.
3. Run `/project-analysis` with **no text**. The prompt then updates the existing set:
   - it reads `06_open_questions.md` first and applies your answers;
   - it marks items `Answered` or `Obsolete` and adds new items with the next free number (IDs are never renumbered);
   - it appends exactly one Version-history entry and an update-log line in `05_progress.md`.

Repeat until no Blocking item remains, or until you consciously accept a partial analysis. Do not edit the `Q-nn` numbers yourself.

## 4. Development

The agent does not compile, test, or deploy, and it never sets `Implemented`, `Reviewed`, `Compiled`, `Tested`, or `Production validated` on its own. Those statuses are recorded only as `<status> (reported by user YYYY-MM-DD)`.

1. Implement the change in your normal process (editor, mainframe change tool). The proposals in `03_implementation_plan.md` are a starting point to review, not validated code.
2. Report progress, for example:

   ```text
   /project-analysis phase Development; CUSTREC and CUSTBAT Implemented 2026-10-08; TSK-03 Done
   ```

   Expected: `05_progress.md` and `04_tasks.md` are updated with the reported statuses, and one Version-history entry is appended. (Passing a status note as the prompt text is expected to work as an update of the existing set; if the agent asks whether this is a new project, answer that it is an update.)
3. If you change sources after the analysis, run `/project-analysis` again so the plan and snippets are rechecked against the current code.

## 5. Testing with /log-anomaly

Paste one tester report per run. Example (synthetic report 1, shortened):

```text
/log-anomaly TC-STAT-07 (BR-02): closed customer C0000*** changed to "A " was reported as UPDATED; expected rejected. STEP010 RC 0000 as seen by the tester. No job log.
```

Expected behavior: a new `ANO-001` in `07_anomalies.md` (created on first use) with status `New`, the symptom as given, Expected taken from `BR-02`/`REQ-nn`, a suspected program and paragraph labelled (usually `Inference (score)`), and linked `TSK-nn` (fix, retest) and `Q-nn` items. Return codes, abends, or messages that you did not provide are never invented. Personal data is masked.

Update the status with the same prompt:

```text
/log-anomaly ANO-001 fix proposed in CUSTDB2, see TSK-07
/log-anomaly ANO-001 awaiting retest, build of 2026-10-10
/log-anomaly ANO-001 retest passed
```

| Status flow | Rule |
|---|---|
| `New` -> `Analyzing` -> `Fix proposed` -> `Awaiting retest` -> `Closed` | Normal path |
| `Awaiting retest` -> `Analyzing` | Retest failed |
| any -> `Rejected` | Not a defect; a reason is required |
| `Closed` | Needs a Resolution (or `Unknown - To be confirmed`), written as reported by user |

The index shows `Open anomalies` (count not Closed or Rejected). Anomaly IDs are never renumbered or deleted.

## 6. Closing

Before you report the project closed, check in the set:

- `06_open_questions.md`: every `Q-nn` is `Answered` or `Obsolete`.
- `04_tasks.md`: every `TSK-nn` is `Done` (or kept with a reason).
- `07_anomalies.md`: every `ANO-nnn` is `Closed` or `Rejected`; `Open anomalies: 0`.

Then report it, for example `/project-analysis phase Closed; Production validated 2026-11-02 (CHG ticket in our change tool)`. Expected: phase `Closed` in `01_overview.md` and the index, the status recorded as reported by you, one final Version-history entry. Keep the set in your repository as the documentation of the change.

## Later changes

When sources, documents, or requirements change after closing, run `/revalidate-analysis analysis/analysis-index.md`. It rechecks every conclusion against the current sources and records what changed. For a new, unrelated change, start a new set (the agent asks or uses `analysis/<project-slug>/` if `analysis/` already holds another project).

## Tips

- One project per set. Keep `documents/` and `programs/` complete before the first run; fewer Blocking questions follow.
- Answer questions in `06_open_questions.md`, not only in chat: the file is what the next run reads.
- Prompt details and arguments: [03 Prompts](03-prompts.md). Problems: [07 Troubleshooting](07-troubleshooting.md).
