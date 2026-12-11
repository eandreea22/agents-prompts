# Hand-written answer key, part 2: inventory, derived facts, documents

Written from the design, before any extractor ran. Keep away from the agent under test.

## Inventory (31 rows)

| Type | Members |
|---|---|
| JOB (7) | STKJOB01 STKJOB02 STKJOB03 STKJOB04 STKJOB05 STKJOB06 STKJOB07 |
| PROC (2) | STKPROC1 STKPROC2 |
| JCL include (1) | STKINC01 |
| Control card (2) | SORTCARD REPROCRD |
| COBOL program (10) | STKUPD01 STKVAL01 STKRPT01 STKFMT01 STKCICS1 STKINQ01 STKMQ01 STKDYN01 STKSUBX1 STKBIG01 |
| Copybook (5) | STKREC STKDATE STKCONST STKTMPL STKMQMSG |
| DCLGEN (1) | STKDCL |
| DDL (1) | STKDDL (objects: STK.ITEM, STK.MOVEMENT, STK.IXITEM, STK.VITEM) |
| BMS map (1) | STKMAP1 |
| Unknown type (1) | NOTES1 (no content marker; ask the user) |

STKVAL01 exists twice (`cobol/` and `zowe-sim/STK.COBOL.OLD/`): one row, canonical file `cobol/STKVAL01.cbl`, the other copy listed. The copies differ: the old one calls STKUTIL1 and does not copy STKLOST. That goes to `conflicts.md`.

## Targets that are not Resolved

| Target | From | Status |
|---|---|---|
| STKPROC9 (PROC) | STKJOB03/STEP020 | Unresolved |
| STKLOST (copybook) | STKVAL01 line 7 | Unresolved |
| STKMISS1 (program) | STKSUBX1 line 6 | Unresolved |
| STKUTIL1 (program) | the non-canonical STKVAL01 only | Unresolved, and only in the copy that is not canonical |
| WS-PGM2 | STKRPT01 line 24 | Dynamic-unknown (set by `READ ... INTO` at line 22) |
| IEFBR14, SORT, IKJEFT01, IDCAMS, IEBGENER, SQLCA, SYN.DB2.SDSNLOAD, SYN.MQ.SCSQLOAD | various | System |

Exactly five open items about targets: STKPROC9, STKLOST, STKMISS1, WS-PGM2 and the STKVAL01 copy difference. Each gets one aggregated `Q-nn`.

## Dynamic calls

- STKRPT01 `CALL WS-PGM1`: `VALUE 'STKFMT01'` and no other MOVE: Resolved, Confirmed.
- STKRPT01 `CALL WS-PGM2`: no visible value: Dynamic-unknown. A target is never named.
- STKDYN01 `CALL WS-TARGET`: two MOVEs (STKFMT01, STKVAL01) on different branches: two candidate rows, both Inference. Not one Confirmed target.

## GDG and symbolics

- `SYN.STK.DAILY.GDG`: defined STKJOB04:6; written `(+1)` STKJOB02:5; read as the same generation STKJOB02/STEP020 (line 9); read `(0)` STKJOB03:5 and STKJOB06:4; read `(0)` through the PROC pattern in STKPROC1:4. The instance in STKJOB01 uses `SYN.STKT.DAILY.GDG`, a different base.
- STKPROC1 in STKJOB01/STEP020: `HLQ=SYN.STKT` from the EXEC override; `ENV=PROD` from the SET statement. The plan's order (EXEC, then SET, then PROC default) gives `SYN.STKT.REPORT.PROD`, labelled Inference because that order is not verified on the system.
- STKJOB07: the `PS1.OUT1` override means `SYN.STK.STAGE.OUT` is written and `SYN.STK.STAGE.PROC` is not; `IN1` resolves to `SYN.STK.STAGE.OUT` through the backreference.

## Derived edges (always Inference; order Unknown without scheduler definitions)

| From job | To job | Through |
|---|---|---|
| STKJOB01 | STKJOB02 | SYN.STK.TRANS.SORTED |
| STKJOB01 | STKJOB07 | SYN.STK.TRANS.SORTED (read in STKPROC2) |
| STKJOB02 | STKJOB03 | SYN.STK.DAILY.GDG |
| STKJOB02 | STKJOB06 | SYN.STK.DAILY.GDG |

## Reverse samples (the full reverse index is the inversion of the forward rows)

- STKFMT01 is used by: STKJOB02/STEP010, STKPROC2/PS1, STKRPT01 (WS-PGM1, Confirmed), STKDYN01 (candidate, Inference). Also STKJOB07/STEP010 through STKPROC2 at instance level.
- STKVAL01 is used by: STKUPD01:34, STKBIG01:1023, STKDYN01 (candidate).
- STKREC is used by: STKUPD01:15, STKVAL01:9, and the old copy of STKVAL01. STKDATE is used by STKREC only (indirectly by the three).
- STK.ITEM: written by STKUPD01:41; read by STKINQ01:15 and STKBIG01:1621; declared by STKDCL; indexed by STK.IXITEM; viewed by STK.VITEM; referenced by STK.MOVEMENT.
- `SYN.STK.TRANS.SORTED`: written STKJOB01/STEP030; read by STKJOB01/STEP040, STKJOB01/STEP050, STKJOB02/STEP010, STKPROC2/PS1.
- STKMAP1: used by STKCICS1:10 and :16.

## Documents (`docs-in/`)

| Statement in the document | Against the code | Expected |
|---|---|---|
| STKJOB01 runs every night | the comment at STKJOB01.jcl:2 says nightly; no scheduler | agrees; schedule itself stays Unknown |
| STKJOB02 keeps the generation with `DISP=(NEW,KEEP)` | `DISP=(NEW,CATLG,DELETE)` at STKJOB02.jcl:5 | **conflict**, code wins, document claim stays Inference |
| STKJOB03 produces the report every day | the comment at STKJOB03.jcl:2 says weekly (Sunday) | **conflict**; the code carries only a comment, so the frequency is Inference either way |
| STKJOB99 purges work files | no such job | Required next: a member named in a document and missing from the inventory |
| STKUPD01 updates STK.ITEM | STKUPD01.cbl:41 | agrees, Confirmed in the code |
| `stk-annexe.docx` | - | Not analyzed; ask for a conversion |
