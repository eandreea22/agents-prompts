---
name: jcl-analysis
description: "Use when the subject is one JCL job or PROC (//name JOB, EXEC PGM=, EXEC PROC, PROC/PEND, DD, INCLUDE MEMBER): steps, programs run including IKJEFT01 RUN PROGRAM and IDCAMS/SORT control cards, DD-to-dataset mapping, DISP and GDG lifecycle, COND and IF/THEN/ELSE, restart. Read-only; answers in chat. Do not use for the COBOL program a step runs (use cobol-analysis), for which jobs run a program or read/write a dataset (use impact-analysis), or for writing jobs/<JOB>.md (use documentation-generation), or for a test plan, test cases or test data (use test-planning)."
---

# Skill: jcl-analysis

## Purpose

Explain one JCL job or PROC: steps, programs run, DD-to-dataset mapping, dataset lifecycle, condition handling, and restart points.
Read-only: answers in chat and writes no files.
Does not analyze the programs a step runs (cobol-analysis) or search for other jobs that use a program or dataset (impact-analysis).

## Inputs

Read `shared/references/workspace-inputs.md` for where sources live, how to type a member by content, and how to report search coverage.

## Steps

1. **Locate the source.** Find the raw JCL or PROC member by name or content (`//name JOB`, `//name PROC`). Not found: stop and return `Required next:` naming the member.
2. **Read the full member.** Read `.github/skills/jcl-analysis/references/jcl-rules.md`. Then read `.github/skills/jcl-analysis/references/jcl-local-rules.md`, for the categories this job touches only. Apply entries with `Status: Validated` and nothing else; each supports `Inference` at most, cited by its rule ID. Where a category has no `Validated` entry, company conventions there are `Unknown (not analyzed)`: note it for step 11, which collects it as one Non-blocking `Required next:` item naming the category.
3. **Resolve PROCs and INCLUDEs.** For `EXEC PROC=name` or `EXEC name`, find the in-stream PROC (`PROC`/`PEND`) or the cataloged PROC member. For `INCLUDE MEMBER=name`, find the member. Record symbolic overrides (`&VAR`) from the EXEC statement.
4. **Enumerate steps.** For each step: step name, `PGM=` or PROC, `PARM=`, `COND=` or the enclosing `IF/THEN/ELSE/ENDIF`.
5. **Identify the program actually run.** If `PGM=IKJEFT01` (or IKJEFT1A/IKJEFT1B), read SYSTSIN: `RUN PROGRAM(X) PLAN(Y)` runs program X under DB2 plan Y. If `PGM=SORT`/`ICEMAN`/`IDCAMS`, read the SYSIN control cards (rules in `jcl-rules.md`).
6. **If any step runs IDCAMS**, read `shared/checklists/vsam.md`.
7. **Map DD statements.** For each DD: ddname, DSN or `DUMMY`/`SYSOUT=`/in-stream data, `DISP=`, GDG generation. Read `.github/skills/jcl-analysis/references/dataset-tracking.md`.
8. **If the job has `COND=` on a step or an `IF/THEN/ELSE/ENDIF`**, read `.github/skills/jcl-analysis/references/condition-handling.md`. Record for each step when it runs and when it is bypassed.
9. **Restart.** Note `RESTART=` on the JOB card, steps that recreate their outputs (`DISP=(NEW,CATLG,DELETE)` preceded by an IEFBR14 delete), and steps that are not safely re-runnable (`DISP=MOD`, GDG `(+1)` already cataloged).
10. **Record findings.** Use `shared/templates/finding-format.md` (JCL reference block) for significant findings only.
11. **Collect missing items.** PROCs, INCLUDE members, and control-card members not found in the workspace. Use `shared/templates/required-next-format.md`.
12. **Company rule candidates.** Only if the job shows a convention that is neither IBM nor vendor behaviour and is not already in the store. Apply the evidence bar in `shared/references/jcl-rule-proposals.md`: two or more independent members, or one named authoritative document or statement. Below the bar it stays an observation in the findings and is not proposed. At or above it, search the store first, report every matching ID, and emit one proposal block in the fixed format. A conflict with a `Validated` entry: report both IDs and stop.
13. **Confirmation.** `Confirm rule <ID>` from the user is an explicit write request. Do not write the store: hand it to `documentation-generation`, which appends that one entry. `Reject rule <ID>` is stored the same way, as `Rejected`. Any other wording, including "yes" and "correct", is not a confirmation: ask for the phrase.

## Stop and ask points

- A PROC or INCLUDE member is not in the workspace: ask whether to continue in partial mode (mark the expanded steps `Unknown`) or pause for retrieval.
- More than one member matches the requested job name: list the candidates and ask which one.

## Output

Answer in chat, in this order:

1. Job summary: name, purpose (`Inference` unless documented), PROCs and INCLUDEs resolved.
2. Step table: step, program run, PARM or control-card summary, run condition, label.
3. Dataset table: step, ddname, DSN, DISP, GDG generation, read or write.
4. Condition flow and restart notes.
5. Findings (finding format).
6. `Required next:` (minimum format when no files are written).
7. Company rule proposals, if step 12 produced any: one proposal block each, plus `Unvalidated candidates (not applied)` listing any entry already `Proposed` in the store that this job touches.
8. Last line: `Suggested next: <skill> - <reason>`. Typical choices: `cobol-analysis` for a program a step runs, `impact-analysis` for other jobs using a dataset, `documentation-generation` to write `jobs/<JOB>.md`.

## References

Read on demand:

- `.github/skills/jcl-analysis/references/jcl-rules.md`: job structure, utilities, IKJEFT01 and control cards. IBM and vendor semantics only.
- `.github/skills/jcl-analysis/references/jcl-local-rules.md`: the company rules store. Read the touched categories only.
- `shared/references/jcl-rule-proposals.md`: schema, status model, proposal block, conflicts, labels.
- `.github/skills/jcl-analysis/references/dataset-tracking.md`: DISP, GDG, backward references.
- `.github/skills/jcl-analysis/references/condition-handling.md`: COND, IF/THEN/ELSE, abends.
- `.github/skills/jcl-analysis/examples/example-01-batch-job.md`: worked example.
- `shared/checklists/vsam.md`: IDCAMS and VSAM datasets.
- `shared/references/edge-types.md`: edge types and statuses for the step and dataset rows.
- `shared/references/workspace-inputs.md`
- `shared/references/evidence-rules.md`
- `shared/references/no-fabrication.md`
- `shared/templates/finding-format.md`
- `shared/templates/required-next-format.md`

## Hard constraints

- Read-only: never create, edit, or save files, the rules store included.
- Only `Status: Validated` entries in the rules store guide analysis. `Proposed`, `Rejected`, `Superseded` and `Stale` entries are reported, never applied. A `Validated` company rule is `Inference` at most, never `Confirmed`, and is cited by rule ID.
- A convention that is not in the store is not a rule: never invent one, and never promote a single job's choice to a convention.
- Never invent step names, ddnames, dataset names, PROCs, or programs.
- IBM-supplied utilities (IEFBR14, IDCAMS, SORT, ICEMAN, IKJEFT01, IEBGENER, IEBCOPY) are system members: explain them from standard behavior; never request them as missing.
- Never claim a dataset exists or is cataloged in production without explicit evidence.
- The workspace is a partial view: other jobs reading this job's outputs are `Unknown` unless impact-analysis searched for them.
- Do not run the next skill; suggest it.
