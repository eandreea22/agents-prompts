# Example: documentation-generation producing a project set

Illustrative walkthrough. Synthetic names.

## Context

Activated by the orchestrator after `impact-analysis` finished classifying artifacts for `/project-analysis CR-2026-089: widen CUST-STATUS from PIC X to PIC XX`. `cobol-analysis` has produced in-depth analysis for `ZZBILL01` and `ZZREPT02`.

## Skill execution (abridged)

1. **Receive the evidence package** from the parent skills: impact table, findings, provenance rows, missing items.
2. **Load `references/output-structure.md`.** Resolve output root.
   - User gave no path.
   - No existing matching `analysis-index.md` found.
   - Fallback: `analysis/cr-2026-089-widen-cust-status/`.
3. **Detect project mode.** The entry prompt is `/project-analysis`, so `Set type: project` applies.
4. **Load `references/provenance.md`** and `references/required-next-format.md`.
5. **Decide which files to write.** In project mode: `analysis-index.md` + `01_overview.md` through `06_open_questions.md` always. Plus `programs/ZZCUST01.md` (copybook, direct-impact), `programs/ZZBILL01.md` (direct-impact), `programs/ZZREPT02.md` (indirect; still "analyzed in depth" because its source was read for impact classification).
6. **Apply templates.** `analysis-index.template.md` → index; per-program template → each `programs/*.md`.
7. **Register every file in the index Files table.**
8. **Append version-history entry.**
9. **Produce chat answer.**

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
└── programs/
    ├── ZZCUST01.md
    ├── ZZBILL01.md
    └── ZZREPT02.md
```

9 files.

## Chat answer (abridged)

```
Output root: analysis/cr-2026-089-widen-cust-status/

1. **Project:** CR-2026-089 — widen CUST-STATUS from PIC X to PIC XX in ZZCUST01, propagated through dependents. In scope: ZZCUST01, ZZBILL01, ZZREPT02, DB2.CUSTOMER.STATUS. Out of scope: offline/archival jobs.
2. **Mode:** partial — DDL and ZZBILJOB not in workspace.
3. **Inputs:** 1 document read (CR-2026-089), 0 not analyzed; 3 sources read (local), 0 sources read (Zowe) (full list in 02_analysis.md Sources).
4. **Files written:** analysis-index.md, 01_overview.md, 02_analysis.md, 03_implementation_plan.md, 04_tasks.md, 05_progress.md, 06_open_questions.md, programs/ZZCUST01.md, programs/ZZBILL01.md, programs/ZZREPT02.md.
5. **Impact:** 4 direct (ZZCUST01, ZZBILL01, DB2 CUSTOMER, …), 1 indirect (ZZREPT02), 1 potential (ZZBILJOB) (details in 02_analysis.md).
6. **Conflicts:** 1 — CR §2 states 2-char values but no mapping from existing 1-char values (details in 02_analysis.md).
7. **Overall confidence:** Confirmed (68/100) — three sources read in full; DDL and JCL not retrieved; two documents ambiguous.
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
```

## What this illustrates

- Terminal skill: receives evidence from other skills, does not produce its own findings.
- Project-set mode: automatic file set based on the prompt type.
- Chat shape: counts + Blocking Q-items in full + link to the full register. No restatement of per-artifact detail.
- Version history: one entry per run; the file registry grows but the earlier version-history rows stay.
