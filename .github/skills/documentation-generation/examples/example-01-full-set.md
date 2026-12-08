# Example: documentation-generation producing a project set

Illustrative walkthrough. Synthetic names.

## Context

The user ran `/generate-documentation CR-2026-089: widen CUST-STATUS from PIC X to PIC XX, project set`. The prompt declares `Writes files: yes`. Earlier in the conversation `impact-analysis` classified the artifacts and `cobol-analysis` / `copybook-analysis` analyzed `ZZBILL01`, `ZZREPT02` and `ZZCUST01` in depth.

## Skill execution (abridged)

0. **Guard.** Prompt declares `Writes files: yes`: writing allowed.
1. **Apply answers.** First run: no existing set, so no open register to read and nothing to apply. `resolved-questions.md` is not created.
2. **Collect the evidence** from the conversation: impact table, findings, provenance rows, missing items. Nothing stale, so no content skill is re-run.
3. **Resolve the output root** per `.github/skills/documentation-generation/references/output-structure.md`. No user path, no matching `analysis-index.md`: fallback `analysis/cr-2026-089-widen-cust-status/`.
4. **Choose the files.** Project set: `analysis-index.md` + `01` to `06`. Plus `copybooks/ZZCUST01.md`, `programs/ZZBILL01.md`, `programs/ZZREPT02.md` (each analyzed in depth).
5. **Render** with the templates in `.github/skills/documentation-generation/templates/`. The task language was not stated, so `Language: en` is recorded in the index `## Mode and status` block and in `01_overview.md`.
6. **Cite** per `.github/skills/documentation-generation/references/provenance.md`; findings and gaps per `shared/templates/finding-format.md` and `shared/templates/required-next-format.md`.
7. **Register** every file in the index Files table.
8. **Append** one Version history entry.
9. **Answer in chat.**

## Files written

```
analysis/cr-2026-089-widen-cust-status/
├── analysis-index.md
├── 01_overview.md
├── 02_analysis.md
├── 03_implementation_plan.md
├── 04_tasks.md
├── 05_progress.md
├── 06_open_questions.md
├── copybooks/
│   └── ZZCUST01.md
└── programs/
    ├── ZZBILL01.md
    └── ZZREPT02.md
```

10 files.

## Chat answer (abridged)

```
Task language: English
Output root: analysis/cr-2026-089-widen-cust-status/

1. **Project:** CR-2026-089 — widen CUST-STATUS from PIC X to PIC XX in ZZCUST01, propagated through dependents. In scope: ZZCUST01, ZZBILL01, ZZREPT02, DB2.CUSTOMER.STATUS. Out of scope: offline/archival jobs.
2. **Mode:** partial — DDL and ZZBILJOB not in workspace.
3. **Inputs:** 1 document read (CR-2026-089), 0 not analyzed; 3 sources read (local), 0 sources read (Zowe) (full list in 02_analysis.md Sources).
4. **Files written:** analysis-index.md, 01_overview.md, 02_analysis.md, 03_implementation_plan.md, 04_tasks.md, 05_progress.md, 06_open_questions.md, copybooks/ZZCUST01.md, programs/ZZBILL01.md, programs/ZZREPT02.md.
5. **Impact:** 4 direct (ZZCUST01, ZZBILL01, DB2 CUSTOMER, …), 1 indirect (ZZREPT02), 1 potential (ZZBILJOB) (details in 02_analysis.md).
6. **Conflicts:** 1 — CR §2 states 2-char values but no mapping from existing 1-char values (details in 02_analysis.md).
7. **Overall confidence:** Inference (68) — three sources read in full; DDL and JCL not retrieved; two documents ambiguous.
8. **Required next:**

   Blocking (2)
   Q-01 — DDL for CUSTOMER table
      Category: missing source artifact
      Reason: STATUS column widening confirmation
      Needed to determine: current column definition and migration constraints
      Retrieve: Zowe > HLQ.PROD.DDL(CUSTOMER)
      Owner: DBA
   Q-02 — ZZBILJOB JCL
      Category: missing source artifact
      Reason: potential dependent on ZZBILL01's RC conventions
      Needed to determine: whether the job needs recompile scheduling
      Retrieve: Zowe > HLQ.PROD.JCL(ZZBILJOB)
      Owner: developer

   See 06_open_questions.md for the full register (2 Blocking + 1 Non-blocking).

Suggested next: impact-analysis - re-run once the CUSTOMER DDL and ZZBILJOB are retrieved.
```

## Follow-up run: an answer arrives

The user writes the DDL definition into the `Answer:` field of `Q-01` in `06_open_questions.md` and re-runs `/generate-documentation CR-2026-089 lang: fr`.

Step 1 **Apply answers** now has work: `REQ-07` is created in `02_analysis.md`, labelled `Inference (60)` and citing `(from Q-01)`, because a user answer is the user's statement until a source confirms it; a Sources row is added for the retrieved DDL; `Q-01` gets `Status: Answered` and moves verbatim to `resolved-questions.md`; `06_open_questions.md` keeps only `Q-02` and `Q-03`. The move is logged in the `05_progress.md` update log and in the index `## Version history`. `Language: fr` replaces `Language: en`, so narrative prose is written in French while headings, table headers, field names, labels and `Required next:` stay English.

```
analysis/cr-2026-089-widen-cust-status/
├── analysis-index.md
├── 01_overview.md
├── 02_analysis.md
├── 03_implementation_plan.md
├── 04_tasks.md
├── 05_progress.md
├── 06_open_questions.md
├── resolved-questions.md
├── copybooks/
│   └── ZZCUST01.md
└── programs/
    ├── ZZBILL01.md
    └── ZZREPT02.md
```

11 files. The chat answer opens with `Task language: French`.

## What this illustrates

- Write guard first: files are written only because the prompt declared `Writes files: yes`.
- Writer only: renders evidence from other skills; produces no new findings.
- Copybooks get their own `copybooks/` folder.
- Chat shape: counts + Blocking Q-items in full + pointer to the full register. No restatement of file content.
- Version history: one entry per run; earlier rows stay.
- Answers are applied before anything is written; resolved questions move to `resolved-questions.md`, which exists only once something has been resolved.
- The task language is stated, restated in the first line, and persisted as `Language:`; markers stay English.
