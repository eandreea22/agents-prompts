# Example: one batch block (synthetic)

Members `STKJOB03` and `STKSUBX1` from a batch of the sample application. Edge IDs are illustrative.

```text
Member: STKJOB03   Type: JOB   File: jcl/STKJOB03.jcl   Lines: 8
Brief: Runs STKRPT01 to write the weekly stock report from the current generation, then calls a PROC that is not in the workspace. A comment says it runs weekly (Sunday): Inference.

| ID | From | Edge | To | Qualifier | Line | Status | Label |
|---|---|---|---|---|---|---|---|
| E-B002-014 | STKJOB03/STEP010 | EXEC-PGM | STKRPT01 | - | 3 | Resolved | Confirmed (95) |
| E-B002-015 | STKJOB03/STEP010/STEPLIB | STEPLIB-JOBLIB | SYN.STK.LOADLIB | order 1 | 4 | Resolved | Confirmed (95) |
| E-B002-016 | STKJOB03/STEP010/RPTIN | DSN-read | SYN.STK.DAILY.GDG | gen 0 | 5 | Resolved | Confirmed (95) |
| E-B002-017 | STKJOB03/STEP010/RPTOUT | DSN-write | SYN.STK.REPORT.WEEKLY | DISP=(NEW,CATLG,DELETE) | 6 | Resolved | Confirmed (95) |
| E-B002-018 | STKJOB03/STEP020 | EXEC-PROC | STKPROC9 | - | 8 | Unresolved | Confirmed (95) |

Member: STKSUBX1   Type: COBOL   File: cobol/STKSUBX1.cbl   Lines: 8
Brief: Calls one sub-program, STKMISS1, and stops.

| E-B002-019 | STKSUBX1 | CALL-static | STKMISS1 | - | 6 | Unresolved | Confirmed (95) |

Counts: 6 edges; 4 Resolved, 2 Unresolved.
Required next:
Blocking
1. PROC: STKPROC9 (referenced from STKJOB03/STEP020)
   Needed to determine: what the second step runs
2. COBOL: STKMISS1 (called from STKSUBX1, line 6)
   Needed to determine: what the sub-program does
Suggested next: documentation-generation - write the batch files
```

Why: no `JOB-FEEDS-JOB` row here, because a link needs a second job's rows and is derived at assembly. The frequency comment is not an edge. The two missing members are named once each and are never described.
