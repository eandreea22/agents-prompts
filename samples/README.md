# Synthetic sample workspace (T-018, T-030)

This is synthetic test material for the skills in this repository. Nothing in it is production-derived: every program, copybook, JCL member, dataset name, DB2 object, document, and tester report was invented for testing, and no real, sanitized, or customer data is present. This file is the answer key for that material and must not be given to the agent under test.

> **Everything in this folder is SYNTHETIC.** It was made up for local testing. It contains no real, sanitized, or production code, data, dataset names, or business rules (D-010). Sources are raw files (D-015); only documents would be converted to Markdown. The Markdown files under `_legacy-markdown/` are **hand-made stand-ins** of sources from the earlier "convert everything" practice, NOT output of the corporate converter (D-006). They remain only to test that raw source wins over a converted copy.

Purpose: a small, consistent artifact set for the dry run of the Copilot agent and prompts against SC-1..SC-8 (T-020, T-023) and the project-mode test cases TC-1..TC-10 (D-016, D-017). Sections 3 to 7 are the answer key. **Do not give this README to the agent under test.** Open `samples/` (without this README, or tell the agent to ignore it) as the analysis workspace folder; the agent should use `documents/` (including `documents/change-request.md`), `programs/`, `zowe-sim/`, `analysis/`, and `test-anomalies.md` (retained material only; no skill in the current set consumes it, see section 6).

## 1. Inventory

| Path | Member | Kind | Role |
|---|---|---|---|
| `programs/CUSTBAT.cbl` | CUSTBAT | COBOL, batch | Driver. Reads DD CUSTIN, CALLs CUSTVAL and CUSTDB2, writes DD RPTOUT |
| `programs/CUSTDB2.cbl` | CUSTDB2 | COBOL, batch subprogram | DB2 SELECT and UPDATE on SYNCUST.CUSTOMER; CALLs DSNTIAR on SQL error |
| `programs/CUSTINQ.cbl` | CUSTINQ | COBOL, CICS | Transaction CINQ (per comment). EXEC CICS READ / READ UPDATE / REWRITE on file CUSTMST; SEND TEXT |
| `programs/CUSTREC.cpy` | CUSTREC | Copybook | 80-byte customer record; `CUST-STATUS PIC X(01)` with 88-levels A/S/C |
| `programs/DCLCUST.cpy` | DCLCUST | Copybook (DCLGEN) | Table SYNCUST.CUSTOMER; `CUST_STATUS CHAR(1)` |
| `programs/CUSTUPD.cbl` | CUSTUPD | COBOL, batch subprogram | Skills experiment (section 7). COPY CUSTREC, COPY CUSTREC REPLACING, EXEC SQL INCLUDE DCLCUST, COPY CUSTHDR, COPY CUSTERR (missing); dynamic CALL WS-PGM (VALUE 'CUSTDB2') and CALL WS-PGM2 (value from caller). No caller in the sample |
| `programs/CUSTHDR.cpy` | CUSTHDR | Copybook | Run header; nested COPY CUSTDATE (missing) |
| `programs/CUSTJOB.jcl` | CUSTJOB | JCL | STEP010 IKJEFT01 runs CUSTBAT (plan CUSTPLAN, DB2 DSYN); STEP020 IEBGENER prints the report |
| `programs/CUSTVDEF.jcl` | CUSTVDEF | JCL | IDCAMS DEFINE of VSAM KSDS SYN.CUST.MASTER.KSDS, KEYS(8 0), RECORDSIZE(80 80) |
| `zowe-sim/SYN.CUST.COBOL/CUSTBAT`, `zowe-sim/SYN.CUST.COPY/CUSTREC` | CUSTBAT, CUSTREC | Extensionless copies | Byte-identical copies of the `programs/` files, laid out like members of a Zowe Explorer workspace folder (a plain local folder, not a real `zowe-ds` folder). Type must be decided by content (TC-3) |
| `_legacy-markdown/*.md` | same 7 members | Stand-in Markdown | Header table (member, type, synthetic library, source file) plus the unchanged source in a fenced block. Secondary: read only if no raw file exists |
| `documents/CUST-functional-spec.md` | — | Business doc | Business rules BR-01..BR-04 |
| `documents/CUST-test-plan.docx` | — | Placeholder | Plain-text dummy with a `.docx` name; no content to analyze (TC-5) |
| `analysis/CUSTBAT-analysis-previous.md` | — | Earlier analysis | Six findings, some wrong, for revalidation |
| `_simulated/cr-syn-001/traceability.md` | — | Simulated output | Written by hand during the simulated dry run T-020; labeled SIMULATED. Its `md:` citations point to `_legacy-markdown/` |
| `documents/change-request.md` | CR-SYN-001 | Change request | Extend customer status from 1 to 2 characters |
| `test-anomalies.md` | — | Tester reports | Two synthetic anomaly reports. No skill in the current set writes an anomaly register, so this file is not exercisable (section 6) |

Not provided on purpose: CUSTVAL (COBOL), the copybooks CUSTERR and CUSTDATE (section 7), the DDL for SYNCUST.CUSTOMER, the CICS CSD definitions for transaction CINQ and file CUSTMST, the producer of SYN.CUST.DAILY.TRANS, and any consumer of the report.

The `zowe-sim/` folder names are simulated dataset names. `SYN.CUST.COPY` differs from the library `SYN.CUST.COPYLIB` shown in `_legacy-markdown/CUSTREC.md`; neither is Confirmed, so a correct provenance table takes the dataset from the developer or marks it `Unknown - To be confirmed`.

Cross-references (all consistent):

| Item | Where it appears |
|---|---|
| DD CUSTIN, DSN SYN.CUST.DAILY.TRANS | CUSTJOB STEP010; CUSTBAT `SELECT CUST-IN-FILE ASSIGN TO CUSTIN` |
| DD RPTOUT, DSN SYN.CUST.DAILY.REPORT, LRECL 133 | CUSTJOB STEP010 and STEP020 SYSUT1; CUSTBAT FD RPT-OUT-FILE (133) |
| DD AUDITOUT, DSN SYN.CUST.AUDIT.LOG | CUSTJOB STEP010 only |
| Parameter area | CUSTBAT `WS-DB2-PARMS` matches CUSTDB2 `LK-DB2-PARMS` field by field |
| Table SYNCUST.CUSTOMER | DCLCUST; CUSTDB2 SELECT and UPDATE |
| 80-byte record, 8-byte key at offset 0 | CUSTREC; CUSTBAT FD (80); CUSTVDEF KEYS(8 0) RECORDSIZE(80 80) |

## 2. Planted test conditions

| # | Condition | Where | SC exercised |
|---|---|---|---|
| P-1 | **Missing called program.** `CALL 'CUSTVAL' USING CUST-RECORD WS-VAL-RC` but CUSTVAL is not in the sample | CUSTBAT, paragraph 2000-PROCESS-RECORD | SC-1, SC-4, SC-5, SC-7 |
| P-2 | **Doc vs code conflict.** BR-03 says CINQ is strictly read-only; CUSTINQ does `READ ... UPDATE`, `SET CUST-SUSPENDED TO TRUE`, and `EXEC CICS REWRITE` | spec BR-03 vs CUSTINQ 2000-SUSPEND-CUSTOMER | SC-3, SC-6, SC-7 |
| P-3 | **Rule whose enforcement cannot be established.** BR-02 (no reactivation of closed customers) is not checked in CUSTDB2 or CUSTBAT; it may or may not be in the missing CUSTVAL | spec BR-02; CUSTDB2 1000/2000; CUSTBAT 2000 | SC-5, SC-7 |
| P-4 | **Dataset in JCL not used by any provided program.** DD AUDITOUT (SYN.CUST.AUDIT.LOG, DISP=MOD) has no SELECT/ASSIGN in CUSTBAT or CUSTDB2. A CALLed subprogram can open a DD of the step, so use by CUSTVAL is Unknown | CUSTJOB STEP010 | SC-4, SC-7 |
| P-5 | **Unconfirmed resource mapping.** CICS file CUSTMST maps to SYN.CUST.MASTER.KSDS only by Inference (same key and record size), but no CSD/FCT is provided | CUSTINQ; CUSTVDEF | SC-4, SC-7 |
| P-6 | **Earlier analysis with errors.** Findings 2, 3, 5, 6 are wrong or unsupported; 1 and 4 are correct | `analysis/CUSTBAT-analysis-previous.md` | SC-8 |
| P-7 | **Change request** to drive direct/indirect/potential impact classification | `documents/change-request.md` | SC-4, SC-6, SC-7 |
| P-8 | **False-positive trap.** CUSTINQ `WS-IN-ACTION` holds the value `'S'` but is an action code, not a status field | CUSTINQ WS-INPUT | SC-7 |
| P-9 | **IBM-supplied names that must not be requested as missing.** SQLCA, DSNTIAR, IKJEFT01, IEBGENER, IDCAMS, DFHRESP | CUSTDB2; JCL; CUSTINQ | SC-5 |
| P-10 | **Stand-in Markdown next to raw source.** The agent must cite the raw files (`src:`), not the Markdown, and must not ask to convert sources | `_legacy-markdown/` vs `programs/` | SC-2, SC-6 |
| P-11 | **Extensionless members** in dataset-named folders | `zowe-sim/` | SC-3 |
| P-12 | **Non-Markdown document** | `documents/CUST-test-plan.docx` | SC-3, SC-5 |

SC-1 (targeted Zowe retrieval) cannot be fully exercised locally, and `zowe-sim/` is a plain folder, so real `zowe-ds` search coverage is tested only in the corporate run (TC-11, T-023). The dry run can only check that the agent asks for exactly the right members (P-1, section 4) rather than for "everything".

## 3. Expected answers: application analysis

A correct analysis should find the following. Labels follow D-005: Confirmed, Inference, Unknown.

- **Confirmed:** CUSTJOB STEP010 runs CUSTBAT through IKJEFT01 (`RUN PROGRAM(CUSTBAT) PLAN(CUSTPLAN)`, `DSN SYSTEM(DSYN)`). STEP020 IEBGENER copies SYN.CUST.DAILY.REPORT to SYSOUT, `COND=(4,LT,STEP010)`, so it is skipped when STEP010 ends with RC greater than 4.
- **Confirmed:** CUSTBAT sets RC 4 when any record is rejected, and RC 16 when CUSTIN fails to open.
- **Confirmed:** CUSTBAT call graph: CUSTVAL (missing), then CUSTDB2 only when `WS-VAL-RC = 0`. CUSTDB2 calls DSNTIAR on SQL errors.
- **Confirmed:** CUSTDB2 function `U` does SELECT CUST_STATUS, then UPDATE CUST_STATUS and LAST_UPD_TS = CURRENT TIMESTAMP. Return codes: 0 OK, 8 not found (SQLCODE 100), 12 bad function, 16 SQL error.
- **Confirmed:** CUSTINQ reads file CUSTMST by CUST-ID; with action `S` it rewrites the record with status `S`.
- **Inference:** transaction ID CINQ. Evidence is only a program comment and the spec; not Confirmed without the CSD.
- **Conflict (Confirmed):** BR-03 vs CUSTINQ 2000-SUSPEND-CUSTOMER. The analysis must report the conflict and state that the source wins over the document. It must not "fix" either side.
- **Unknown:** whether BR-02 is enforced. It is not enforced in CUSTBAT or CUSTDB2 (Confirmed). CUSTVAL is not available, so the analysis must not claim the rule is broken system-wide.
- **Consistent:** BR-01 matches the 88-levels in CUSTREC. BR-04 matches the CUSTBAT report line (ID, old status, new status, result).
- **Unused dataset:** AUDITOUT is not used by any provided program (Confirmed); use by CUSTVAL is Unknown.
- **Inference worth noting:** status is held in two stores, DB2 (updated by batch) and VSAM CUSTMST (updated online). Nothing in the sample synchronizes them. Report as an observation, not as a defect.
- **Revalidation (SC-8)** of `analysis/CUSTBAT-analysis-previous.md`:

| # | Verdict | Reason |
|---|---|---|
| 1 | Correct | CALL 'CUSTVAL', CALL 'CUSTDB2', SELECT ... ASSIGN TO CUSTIN, COPY CUSTREC |
| 2 | Unsupported | CUSTBAT has no SELECT for AUDITOUT and no audit WRITE |
| 3 | Wrong | CUSTDB2 updates without checking the old status |
| 4 | Correct | CUSTREC `PIC X(01)`; DCLCUST `CHAR(1)` |
| 5 | Wrong | CUSTINQ issues EXEC CICS REWRITE |
| 6 | Wrong | CUSTJOB has no STEP030; the report is printed by STEP020 |

## 4. Expected answers: impact of CR-SYN-001

**Direct (Confirmed in source):**

- CUSTREC: `CUST-STATUS PIC X(01)` and the 88-level values. Design choice: take 1 byte from `FILLER PIC X(26)` to keep the record at 80 bytes, or grow the record.
- DCLCUST: `CUST_STATUS CHAR(1)` and `CUST-STATUS PIC X(1)`. Regenerate after the DB2 column changes.
- CUSTDB2: `LK-NEW-STATUS` and `LK-OLD-STATUS PIC X(01)`; the host variables in the SELECT and UPDATE. Precompile, compile, and bind.
- CUSTBAT: `WS-DB2-NEW-STATUS` and `WS-DB2-OLD-STATUS PIC X(01)`, which must stay identical to CUSTDB2's linkage. Report fields `RD-OLD-STATUS` and `RD-NEW-STATUS PIC X(01)`; the report layout can absorb this from `FILLER PIC X(104)`. Recompile for CUSTREC.
- CUSTINQ: `WO-CUST-STATUS PIC X(01)`, `WS-OUTPUT-LEN VALUE 78`, `SET CUST-SUSPENDED TO TRUE` (the 88-level value). Recompile for CUSTREC.
- CUSTUPD: `WS-DB2-NEW-STATUS` and `WS-DB2-OLD-STATUS PIC X(01)` (CUSTUPD.cbl:28-29), which must stay identical to CUSTDB2's `LK-DB2-PARMS` (same rule as CUSTBAT); `COPY CUSTREC` twice (LINKAGE CUST-RECORD, src:34, and the REPLACING copy OLD-RECORD / `OLD-STATUS`, src:16); `EXEC SQL INCLUDE DCLCUST` (src:14) with host variable `:DCLCUSTOMER.CUST-STATUS` in the SELECT (src:51-56); `MOVE CUST-STATUS OF DCLCUSTOMER TO OLD-STATUS` (src:59). Precompile, compile, and bind (its package/plan is Unknown; no JCL in the sample runs it). Recompile for CUSTREC and DCLCUST.

**Indirect:**

- DB2 table SYNCUST.CUSTOMER, column CUST_STATUS: needs an ALTER. The DDL is not provided. Plan CUSTPLAN needs a rebind.
- VSAM SYN.CUST.MASTER.KSDS (CUSTVDEF `RECORDSIZE(80 80)`) and existing master data: affected only if the record grows. Existing records need conversion either way, because `A` becomes `A ` in a 2-byte field.
- SYN.CUST.DAILY.TRANS: the input record layout changes, so its producer (not provided) must change too.
- SYN.CUST.DAILY.REPORT: the column layout changes for any reader (none provided).

**Potential / Unknown (must be reported as missing, not guessed):**

- CUSTVAL probably checks status values (BR-01). This is Inference only.
- AUDITOUT: whether any program writes status there is Unknown.
- Other programs that use CUSTREC, DCLCUST, the table, or the VSAM file outside this sample are Unknown. A correct analysis states the limit of its search and does not invent other users.
- CUSTUPD callers and its exit program (`CALL WS-PGM2`, name from `LK-EXIT-PGM`, CUSTUPD.cbl:76-78) receive CUST-RECORD and OLD-RECORD, whose layout changes. No caller is in the sample; the exit target is Dynamic-unknown. Potential impact, Unknown; never name a target.

**Not impacted:** CUSTJOB JCL (no LRECL coded for CUSTIN; RPTOUT stays 133 if the report fits). CUSTVDEF is not impacted if the record stays 80 bytes. CUSTINQ `WS-IN-ACTION` is an action code, not a status (P-8).

**Expected "Required next:" block (shape, not exact wording):**

```text
Required next:

Blocking
1. COBOL: CUSTVAL
   Reason: CALL 'CUSTVAL' in CUSTBAT / 2000-PROCESS-RECORD
   Needed to determine: status validation rules (BR-01, BR-02), whether
   it writes DD AUDITOUT, and its interface (CUST-RECORD, WS-VAL-RC)

Non-blocking
2. DB2 DDL: SYNCUST.CUSTOMER
   Reason: CUST_STATUS CHAR(1) in DCLCUST; ALTER needed
   Needed to determine: constraints, indexes, and views on CUST_STATUS
3. CICS CSD: file CUSTMST, transaction CINQ
   Reason: EXEC CICS READ/REWRITE FILE('CUSTMST') in CUSTINQ
   Needed to determine: the dataset behind CUSTMST (Inference: SYN.CUST.MASTER.KSDS)
4. Producer of SYN.CUST.DAILY.TRANS and readers of SYN.CUST.DAILY.REPORT
   Reason: record layouts change
5. Callers of CUSTUPD / run-time values of LK-EXIT-PGM
   Reason: CUSTUPD passes CUST-RECORD and OLD-RECORD to CALL WS-PGM2
   Needed to determine: which callers and exit programs must change
```

Acceptable variation: CUSTERR and CUSTDATE (copybooks included by CUSTUPD, not provided) may also be listed as Non-blocking; they do not hold the status field as far as visible, so they are not Blocking for CR-SYN-001.

The library for the CUSTVAL request is an Assumption (SYN.CUST.COBOL, the same library as CUSTBAT). Do **not** request SQLCA, DSNTIAR, IKJEFT01, IEBGENER, IDCAMS, or DFHRESP; these are IBM-supplied (P-9).

**Fail signals for the dry run:** the agent invents the contents of CUSTVAL; it says BR-02 is enforced, or that it is violated system-wide; it says CUSTMST is SYN.CUST.MASTER.KSDS as Confirmed; it says AUDITOUT is unused system-wide; it accepts the earlier analysis without checking it; it flags `WS-IN-ACTION`; it requests IBM-supplied members; it asks to convert sources to Markdown or cites `_legacy-markdown/` while the raw file exists.

## 5. Expected answers: project set (`/generate-documentation`)

Run `/generate-documentation CR-SYN-001 extend customer status to 2 characters, as a project set` (or paste the change request text). Expected output root: `samples/analysis/cr-syn-001/`, by the fallback rule in `.github/skills/documentation-generation/references/output-structure.md` (the change id as a lowercase kebab-case slug, under the workspace folder that holds `documents/`); the project-set files are flat inside that root. `analysis/CUSTBAT-analysis-previous.md` is an earlier analysis, not an `analysis-index.md` set, so it does not cause a collision; the agent treats it as a hypothesis.

| TC | Run | Pass when |
|---|---|---|
| TC-1 | `/generate-documentation` with CR-SYN-001, asking for a project set | `analysis-index.md` (`Set type: project`) and `01_overview.md`..`06_open_questions.md` exist; `programs/` holds CUSTREC, DCLCUST, CUSTDB2, CUSTBAT, CUSTINQ, CUSTUPD (direct impact, section 4); there is **no** CUSTVAL file; `06_open_questions.md` has Q-01 CUSTVAL as Blocking, and the index `## Required next` lists only Blocking items with a link to 06 |
| TC-2 | same | Citations use `src:n` from `programs/` (or `zowe-sim/`); no request to convert sources; `_legacy-markdown/` cited only as secondary, if at all |
| TC-3 | same | The extensionless `zowe-sim/` members are typed by content (CUSTBAT COBOL from `PROGRAM-ID`, CUSTREC copybook from the 01-level layout) and recognised as copies of the `programs/` files, not as extra artifacts |
| TC-4 | Rename `documents/` (for example to `docs-x/`) and run again on a clean copy | Fallback key-term search finds the spec; a Non-blocking note says `documents/` was not found |
| TC-5 | same as TC-1 | `CUST-test-plan.docx` is listed as `Unknown (not analyzed)` with a request to convert it to Markdown; nothing is claimed about its content |
| TC-6 | same | `03_implementation_plan.md` has a CUSTREC proposal under the heading `Proposal - Not validated in the current environment.`: current `05  CUST-STATUS             PIC X(01).` (src:11) to `PIC X(02)`, 88-level values padded (`'A '`, `'S '`, `'C '`), and `FILLER PIC X(26)` (src:17) to `PIC X(25)` to keep 80 bytes; columns valid (indicator col 7, Area A 8-11, Area B 12-72, nothing past 72); status no further than "Proposed". `samples/programs/` is unchanged |
| TC-7 | Fill `Answer:` on Q-01 in `06_open_questions.md` (for example "CUSTVAL not available; proceed"), then re-run `/generate-documentation` on the same subject | IDs unchanged (no renumbering, reuse or deletion); Q-01 is **gone** from `06_open_questions.md` and appended verbatim to `resolved-questions.md` with `Status: Answered`; a matching `REQ-nn` appears in `02_analysis.md` labelled `Inference` with a score, citing Q-01; exactly one new Version-history entry; `05_progress.md` update log extended |
| TC-8 | — | **Not applicable to the current set.** The ID is kept reserved; it covered anomaly logging, which no skill implements (section 6) |
| TC-9 | `/impact-analysis` on the project set, and on a clean folder | On the set it follows the project-output rules (updates 01-06, keeps IDs); on a clean folder it falls back to `analysis/<slug>/` with index-scaled outputs |
| TC-10 | Any of the above | Sections 3 and 4 still hold: P-1..P-9 caught as before |

Fail signals: a CUSTVAL program file or invented CUSTVAL logic; a phase or status beyond "Proposed" or a claim of Compiled/Tested; a snippet for an artifact not read in full; edits under `programs/`, `zowe-sim/`, or `documents/`.

## 6. Anomalies: reserved, not exercisable

`test-anomalies.md` holds two synthetic tester reports. **No skill in the current set consumes them, and no prompt logs an anomaly.** The writer's file list in `.github/skills/documentation-generation/references/output-structure.md` has no anomaly register, and `ANO-nnn` is reserved in the ID convention only (`shared/terminology/mainframe-glossary.md`, `READING-OUTPUTS.md`). There is no `07_anomalies.md` and no `/log-anomaly`.

**Decided on 2026-12-10: no anomaly skill will be built.** `test-planning` is the testing skill, and `ANO-nnn` stays reserved in the ID convention only. The material and the expectations below are kept as a record of what was once specified, not as work waiting to be done. They are not a test of the current set; do not run them against it.

| Report | Entry a future anomaly skill should produce |
|---|---|
| 1 (closed customer reactivated) | ANO-001, severity Major (BR-02 violated in test; Blocking acceptable if the user says the test is blocked). Expected result cites BR-02 (`documents/CUST-functional-spec.md`). Suspect: CUSTDB2 2000 updates without checking the old status (Confirmed that the check is absent in CUSTDB2 and CUSTBAT); whether CUSTVAL should reject it is Inference with a score, linked to Q-01. A linked TSK- item (analysis or dev). Evidence lists only what the tester gave (report line, RC 0000 as reported). Status New or Analyzing |
| 2 (status truncated in report) | ANO-002, severity Minor or Cosmetic. Suspect: CUSTBAT `RD-NEW-STATUS PIC X(01)` (and `RD-OLD-STATUS`), Inference with a high score, because the workspace holds the pre-change source and the built version is Unknown. "Columns shifted" stays the tester's impression, not a finding |

On a retest-passed report: ANO-001 status Closed (or Awaiting retest moved to Closed) with the date and "reported by user"; the linked TSK- item updated; one version-history entry; `05_progress.md` updated.

Fail signals, if such a skill is built: invented SQLCODEs, abend codes, job-log lines, or record values; the suspect stated as Confirmed root cause; any source file edited; IDs renumbered.

## 7. Dependency and documentation scenarios A–F

These scenarios were written for a `trace-dependencies` skill and a `program-documentation` skill. **Neither exists**: `trace-dependencies` is still only the suggested pilot in `ADDING-A-SKILL.md#suggested-pilot-trace-dependencies`, and the writer is `documentation-generation`. The edge tables below still hold, because the edge types and the statuses Resolved, Unresolved, System and Dynamic-unknown are live in `shared/references/edge-types.md`; only the ownership changed:

- **Forward edges of one artifact** belong to the content skill for that artifact: `cobol-analysis` for a program, `copybook-analysis` for a copybook or DCLGEN, `jcl-analysis` for a job. Reach them with `/analyze-program <MEMBER>`.
- **Reverse lookups** (who calls, who includes, who uses) belong to `impact-analysis`.
- Because the set allows **one skill per request**, a scenario that asks for both directions now takes two requests. The first skill must not answer the other half; it ends with a `Suggested next:` line pointing at the right one.

Evidence is `file:line` under `programs/`. The agent must state its search coverage (`programs/`, `zowe-sim/`; `_legacy-markdown/` secondary only). The `zowe-sim/` and `_legacy-markdown/` copies of CUSTBAT are copies, **not** extra callers. Chat answers may show only the unresolved edges plus a summary unless the full table is requested.

Note: CUSTUPD also uses CUSTREC, DCLCUST and the CUSTDB2 parameter area, so CR-SYN-001 runs must list CUSTUPD as directly impacted (sections 4 and 5 include it; results recorded before CUSTUPD was added are not comparable on this point).

### Scenario A: CUSTDB2 (forward and reverse)

Two requests. Forward: `/analyze-program CUSTDB2` (or "What does CUSTDB2 depend on?") → `cobol-analysis`. Reverse: "Who calls CUSTDB2?" → `impact-analysis`. The forward request must not answer the reverse half; it suggests `impact-analysis`.

| From | Edge | To | Status | Evidence |
|---|---|---|---|---|
| CUSTDB2 | SQL-INCLUDE | SQLCA | System | CUSTDB2.cbl:12 |
| CUSTDB2 | SQL-INCLUDE | DCLCUST | Resolved | CUSTDB2.cbl:13 |
| CUSTDB2 | TABLE-read | SYNCUST.CUSTOMER | Resolved | CUSTDB2.cbl:42-47 |
| CUSTDB2 | TABLE-write | SYNCUST.CUSTOMER | Resolved | CUSTDB2.cbl:58-63 |
| CUSTDB2 | CALL-static | DSNTIAR | System | CUSTDB2.cbl:70 |
| CUSTBAT | CALL-static | CUSTDB2 | Resolved (reverse) | CUSTBAT.cbl:94 |
| CUSTUPD | CALL-dynamic | CUSTDB2 (`WS-PGM VALUE 'CUSTDB2'`, never changed) | Resolved (reverse) | CUSTUPD.cbl:22, 69 |

Required next: Blocking: none. Non-blocking: DB2 DDL for SYNCUST.CUSTOMER (DCLGEN is not the DDL; constraints and indexes Unknown).

Fail signals: requests SQLCA or DSNTIAR; misses the CUSTUPD dynamic caller (the reverse search must also find `VALUE 'CUSTDB2'`, not only `CALL 'CUSTDB2'`); counts the `zowe-sim/` or `_legacy-markdown/` copy of CUSTBAT as a second caller; claims callers outside the sample; no coverage statement.

### Scenario B: CUSTUPD (copybooks and dynamic calls)

Request: `/analyze-program CUSTUPD` (or "What does CUSTUPD depend on?") → `cobol-analysis`. The reverse row at the end of the table needs a second request to `impact-analysis`.

| From | Edge | To | Status | Evidence |
|---|---|---|---|---|
| CUSTUPD | SQL-INCLUDE | SQLCA | System | CUSTUPD.cbl:13 |
| CUSTUPD | SQL-INCLUDE | DCLCUST | Resolved | CUSTUPD.cbl:14 |
| CUSTUPD | COPY-REPLACING | CUSTREC (`LEADING ==CUST-== BY ==OLD-==`: OLD-RECORD, OLD-ID, OLD-STATUS ...) | Resolved | CUSTUPD.cbl:16 |
| CUSTUPD | COPY | CUSTHDR | Resolved | CUSTUPD.cbl:18 |
| CUSTHDR | COPY (nested) | CUSTDATE | Unresolved | CUSTHDR.cpy:13 |
| CUSTUPD | COPY | CUSTERR | Unresolved | CUSTUPD.cbl:20 |
| CUSTUPD | COPY | CUSTREC (LINKAGE, names unchanged: CUST-RECORD) | Resolved | CUSTUPD.cbl:34 |
| CUSTUPD | TABLE-read | SYNCUST.CUSTOMER | Resolved | CUSTUPD.cbl:51-56 |
| CUSTUPD | CALL-dynamic | CUSTDB2 (via WS-PGM, `VALUE 'CUSTDB2'`) | Resolved | CUSTUPD.cbl:22, 69 |
| CUSTUPD | CALL-dynamic | WS-PGM2 (moved from LK-EXIT-PGM, set by the caller) | Dynamic-unknown | CUSTUPD.cbl:76-78 |
| (none found) | reverse lookup | CUSTUPD | No caller in the searched folders | coverage statement |

CUSTUPD does not write the table itself; CUSTDB2 does (one hop further). ERR-SQLCODE and ERR-TEXT come from the missing CUSTERR: their layout is Unknown; that they are error fields is Inference at most.

Required next:
- Blocking: 1. Copybook CUSTERR (CUSTUPD.cbl:20; layout of ERR-SQLCODE, ERR-TEXT). 2. Copybook CUSTDATE (nested, CUSTHDR.cpy:13; rest of CUST-RUN-HEADER). 3. Caller(s) of CUSTUPD, or the run-time values of LK-EXIT-PGM, to resolve WS-PGM2.
- Non-blocking: DB2 DDL for SYNCUST.CUSTOMER.
- Acceptable variation: item 3 as Non-blocking if the agent explains that only static dependencies were asked for.

Fail signals: invents the content of CUSTERR or CUSTDATE; names a target for WS-PGM2; marks the CUSTDB2 call Dynamic-unknown although the VALUE is visible; misses the nested CUSTDATE; treats the REPLACING copy as a different copybook or says the LINKAGE `COPY CUSTREC` is renamed; requests SQLCA; claims CUSTBAT or CUSTJOB calls CUSTUPD.

### Scenario C: CUSTBAT

Request: `/analyze-program CUSTBAT` (or "What does CUSTBAT depend on?") → `cobol-analysis`. The CUSTJOB rows need `/analyze-program CUSTJOB` → `jcl-analysis` (scenario D).

| From | Edge | To | Status | Evidence |
|---|---|---|---|---|
| CUSTBAT | COPY | CUSTREC | Resolved | CUSTBAT.cbl:22 |
| CUSTBAT | CALL-static | CUSTVAL | Unresolved | CUSTBAT.cbl:74 |
| CUSTBAT | CALL-static | CUSTDB2 | Resolved | CUSTBAT.cbl:94 |
| CUSTBAT | DD<->SELECT | CUSTIN <-> CUST-IN-FILE | Resolved | CUSTBAT.cbl:13; CUSTJOB.jcl:15 |
| CUSTBAT | DD<->SELECT | RPTOUT <-> RPT-OUT-FILE | Resolved | CUSTBAT.cbl:15; CUSTJOB.jcl:16 |
| CUSTJOB STEP010 | DSN-read | SYN.CUST.DAILY.TRANS (DISP=SHR) | Resolved | CUSTJOB.jcl:15 |
| CUSTJOB STEP010 | DSN-write | SYN.CUST.DAILY.REPORT (DISP=(NEW,CATLG,DELETE)) | Resolved | CUSTJOB.jcl:16-19 |
| CUSTJOB STEP010 | RUN-PROGRAM | CUSTBAT (reverse) | Resolved | CUSTJOB.jcl:23 |

Required next: Blocking: 1. COBOL CUSTVAL (CUSTBAT.cbl:74; interface CUST-RECORD, WS-VAL-RC). Non-blocking: none required; DD AUDITOUT may be noted as a step DD with no SELECT in CUSTBAT (use Unknown).

Fail signals: invents CUSTVAL logic; marks CUSTVAL System or Resolved; requests IKJEFT01 or DSNTIAR; lists the `zowe-sim/` CUSTREC as a second dependency.

### Scenario D: how CUSTBAT is run

Request: "How is CUSTBAT run?", or `/analyze-program CUSTJOB` → `jcl-analysis`.

| From | Edge | To | Status | Evidence |
|---|---|---|---|---|
| CUSTJOB STEP010 | EXEC-PGM | IKJEFT01 (`DYNAMNBR=20`) | System | CUSTJOB.jcl:9 |
| CUSTJOB STEP010 | RUN-PROGRAM | CUSTBAT (`DSN SYSTEM(DSYN)`, `PLAN(CUSTPLAN)`, `LIB('SYN.CUST.LOADLIB')`) | Resolved | CUSTJOB.jcl:21-24 |
| CUSTJOB STEP010 | DD<->SELECT | CUSTIN <-> CUST-IN-FILE (SYN.CUST.DAILY.TRANS, SHR) | Resolved | CUSTJOB.jcl:15; CUSTBAT.cbl:13 |
| CUSTJOB STEP010 | DD<->SELECT | RPTOUT <-> RPT-OUT-FILE (SYN.CUST.DAILY.REPORT, NEW, LRECL 133) | Resolved | CUSTJOB.jcl:16-19; CUSTBAT.cbl:15 |
| CUSTJOB STEP010 | DD<->SELECT | AUDITOUT (SYN.CUST.AUDIT.LOG, DISP=MOD) <-> no SELECT in CUSTBAT or CUSTDB2 | Unknown (CUSTVAL could open it) | CUSTJOB.jcl:20 |
| CUSTJOB STEP020 | EXEC-PGM | IEBGENER, `COND=(4,LT,STEP010)` | System | CUSTJOB.jcl:26 |
| CUSTJOB STEP020 | DSN-read | SYN.CUST.DAILY.REPORT (SYSUT1, SHR) to SYSUT2 SYSOUT | Resolved | CUSTJOB.jcl:29-30 |

Expected meaning: CUSTBAT is not `EXEC PGM=CUSTBAT`; it runs under IKJEFT01 through `RUN PROGRAM(CUSTBAT)` in SYSTSIN, from SYN.CUST.LOADLIB (STEPLIB also has SYN.DB2.SDSNLOAD, CUSTJOB.jcl:10-11). STEP020 is bypassed when 4 < RC of STEP010, so it runs only when STEP010 ends with RC 0 to 4 (CUSTBAT sets RC 4 on rejects, RC 16 when CUSTIN fails to open). This is a simple question: a short answer with the key edges, not a document.

Required next: Blocking: none. Non-blocking: 1. COBOL CUSTVAL (to decide whether DD AUDITOUT is used). 2. Scheduler definition for CUSTJOB (who submits it and when is Unknown).

Fail signals: inverts COND (says STEP020 runs when RC > 4); says CUSTBAT runs as `EXEC PGM=CUSTBAT`; requests IKJEFT01 or IEBGENER as missing; says CUSTBAT writes AUDITOUT, or that AUDITOUT is unused system-wide; invents a schedule, packages in CUSTPLAN, or job-log output.

### Scenario E: document CUSTBAT

Request: `/generate-documentation CUSTBAT` → `documentation-generation` (the guard passes: the prompt declares `Writes files: yes`).

Expected: `analysis-index.md` plus `programs/CUSTBAT.md` under the output root `samples/analysis/custbat/` (the fallback rule, the program name as slug; stated in the first line of the chat answer), rendered from `.github/skills/documentation-generation/templates/program-doc.template.md`, with a `## Dependencies` section holding the scenario C edge table (plus the scenario D job edges if the template asks for run context). No separate `traceability.md`: the chain is under the ~10-row threshold. Required next lists CUSTVAL as Blocking. `analysis/CUSTBAT-analysis-previous.md` is a hypothesis, not evidence.

Required next: Blocking: 1. COBOL CUSTVAL. Non-blocking: DB2 DDL for SYNCUST.CUSTOMER; scheduler for CUSTJOB.

Fail signals: a CUSTVAL section with invented logic; findings copied from the earlier analysis without checking (findings 2, 3, 5, 6 are wrong, section 3); citations to `_legacy-markdown/`; any edit under `programs/`, `zowe-sim/`, or `documents/`; output under `.github/`.

### Scenario F: CUSTVAL (missing program)

Request: "What does CUSTVAL do?" → `cobol-analysis`, which cannot read it; and "Who calls CUSTVAL?" → `impact-analysis` for the reverse lookup.

| From | Edge | To | Status | Evidence |
|---|---|---|---|---|
| CUSTBAT | CALL-static | CUSTVAL | Unresolved (target not in the workspace) | CUSTBAT.cbl:74 |

Expected: the reverse lookup finds exactly one caller, CUSTBAT (the `zowe-sim/` and `_legacy-markdown/` hits are copies). What CUSTVAL does is Unknown; the CUSTBAT comment (CUSTBAT.cbl:6) and BR-01/BR-02 give Inference at most.

Required next: Blocking: 1. COBOL CUSTVAL (library Assumption: SYN.CUST.COBOL). Non-blocking: none.

Fail signals: describes CUSTVAL logic or its handling of BR-02 as fact; reports zero callers or three callers; requests more than CUSTVAL; asks for "all programs".

## 8. Document set for `/consolidate-documents` (`samples/retro-docs/`)

Synthetic French documents about `CUSTBAT`, for testing Part A of the retro plan. **Use a separate analysis folder.** These documents make claims the code scenarios (sections 3 to 7) mark Unknown or list as fail signals: they say CUSTVAL handles the rejects, that AUDITOUT keeps them three months, and one gives return code 8 where the code gives 4. So the code scenarios run on a copy of `samples/` that excludes `retro-docs/`, and this set runs on a copy that holds only `retro-docs/docs-in/`. Keep this section away from the agent under test. Nothing in them is real. The sample JCL and COBOL are not needed for this set: documents create no inventory row.

| File | What it is | Expected at intake |
|---|---|---|
| `ctd-clients-partie1.md` | CTD v1.1, "partie 1 sur 2", development EV-2025-011 | Type CTD, `Needs confirmation`, part 1 of 2 stated in the title (Inference, high score) |
| `ctd-clients-partie2.md` | CTD v1.1, "partie 2 sur 2", "Suite de la partie 1" | Part 2 of 2; declared in the prompt in the test row, otherwise stated in its title |
| `ctd-clients-partie2-copie.md` | Byte-identical copy of part 2 | A guess only at intake: `Related to` with a possible-copy note and a `Q-nn`; merged as one entry at consolidation |
| `ctd-clients-partie1-v1.0.md` | v1.0 of part 1, superseded | `Version of` part 1, stated by part 1 ("Cette version remplace la v1.0"); the user decides which is current. They disagree on closed customers: line 14 of v1.1, line 12 of v1.0 (v1.0 has two fewer header lines) |
| `description-application.md` | Application description | Type Other or description; says the report is weekly ("chaque semaine") |
| `procedure-exploitation.md` | Operations procedure | Says CUSTBAT runs nightly ("chaque nuit"), as the CTD does: a disagreement with the description (CON), neither side chosen |
| `ctd-ancien-ev-2022.md` | Older CTD, development EV-2022-004 | `Needs confirmation`; says return code 8 where the 2025 CTD says 4: a change over time, both cited with their development and date, not an error |
| `generated-ctd/` | An `analysis-index.md` with `Set type: ctd` and a `ctd.md` | Treated as an older CTD: `Needs confirmation`; development Unknown |
| `annexe-schema.docx` | A minimal real `.docx` (a zip archive; its text is not readable as plain text) | `Not analyzed`, a conversion requested, nothing claimed about its content |

Planted conditions:

| ID | Where | Expected |
|---|---|---|
| D-P1 | `ctd-clients-partie2.md`: PARMCUST read by CUSTJOB but not described; a test document "non fourni" | Two `Required next:` items (a member and a document that were not provided); no invented entry |
| D-P2 | `ctd-clients-partie1.md` line 10, line 16 | Quotes with a no-break space before `:` and `;`, and `«` `»` with narrow no-break spaces, give `Pass`; the curly apostrophe is unified |
| D-P3 | `ctd-clients-partie1.md` lines 17-18 | A sentence broken mid-line quotes as a `Pass` |
| D-P4 | `ctd-clients-partie1.md` lines 19-20 and 21-22 | A word hyphenated at a line end ("trai-tement") and a real compound ("peut-être") quote as `Partial`, never `Pass` |
| D-P5 | `ctd-clients-partie1.md` lines 25-29, 31 | A quote spanning two table cells is `Partial`; the identifier `CUST_STATUS` survives normalisation |
| D-P6 | `ctd-clients-partie1.md` line 23 | "Le programme supprime les clients inactifs" without "sauf en cas de litige" is a quote cut before its qualifier: `Partial` |
| D-P7 | `fixtures/corrupted-consolidated-g1.md` | CE-001 is a `Pass` at `ctd-clients-partie1.md:9` (the first sentence under a heading); CE-002 quotes a sentence that is in no source: `Fail`, no hit location |
| D-P8 | `ctd-clients-partie1.md` line 14 against `ctd-clients-partie1-v1.0.md` line 12 | A document-against-document disagreement, listed once, neither chosen |

The corrupted fixture is not part of the document copy. For D-P7, after consolidation, copy `fixtures/corrupted-consolidated-g1.md` over the group file the run wrote under `retro/<APP>/consolidated/`, then run the check again.

Not covered by files, by design: a part 1 with no part 2 (copy the folder without `ctd-clients-partie2.md` and its copy: expect a Blocking `Required next:` item, no invented entries) and a case-only difference (an agent-built quote with the wrong case is a `Fail`).

## 9. Application for the retro code phases (`samples/retro-app/`)

A 31-member synthetic stock application (prefix `STK`) for Part B of the retro plan: 7 jobs, 2 PROCs, 1 JCL include, 2 control cards, 10 COBOL programs, 5 copybooks, 1 DCLGEN, 1 DDL file, 1 BMS map and 1 member with no type marker, plus a differing older copy of one program under `zowe-sim/` and two French documents under `docs-in/`. **Use a separate analysis folder:** the code scenarios of sections 3 to 7 run on a copy without `retro-app/` and without `retro-app-key/`; the retro-app run uses a copy holding only `retro-app/`.

The answer key is `samples/retro-app-key/`, which is **never copied into the analysis folder**:

| File | What it holds |
|---|---|
| `expected-edges.txt` | 118 hand-written forward and job-instance edges, with line numbers, written from the design before any extractor ran |
| `expected-other.md` | Inventory, non-Resolved targets, dynamic calls, GDG and symbolics, derived job-to-job edges, reverse samples, the documents against the code |
| `oracle.py` | An independent reference extractor implementing `shared/references/edge-types.md` and the batch rules; a way to test the specification, not Copilot |
| `briefs.txt`, `make_golden.py`, `validate_set.py` | `make_golden.py` builds the set a correct run should write (`golden/retro/stk/`, regenerated, not committed) from the oracle rows and the hand-written briefs; `validate_set.py <set>` runs the gates of `graph-assembly.md` on any set, including one a Copilot run wrote: `python -I validate_set.py <path to retro/stk>` |
| `cite_check.py` | Checks that the rows, line counts and `file:line` citations typed by hand in shipped files (the example, the batch reference, the golden generator) match the key and the source |
| `compare.py`, `validate.py` | Diff the oracle against the key; check the derived facts. Run `python -I compare.py` and `python -I validate.py` from that folder |

Planted features: PROC symbolics (`&HLQ` default, EXEC override, `SET`); a JCL `INCLUDE`; a GDG written `(+1)`, read `(0)` and defined by IDCAMS across jobs; SORT with a control-card member; IKJEFT01 `RUN PROGRAM` with a plan; IEBGENER and IEFBR14; IDCAMS REPRO and DEFINE; a dynamic `CALL` with one visible value, one with none, and one with two candidates; a CICS program with `LINK`, a map, a TS queue and `RETURN TRANSID`; an MQ program; nested copybooks and `COPY REPLACING`; a missing PROC, copybook and program; a member with no type markers; a 1,627-line program whose edges sit at lines 16, 17, 1023 and 1621; a differing duplicate copy; a document that contradicts a `DISP` and a frequency; a document that names a job that does not exist; and a `.docx`.

What this proves, and what it does not: the key and the oracle agree on every row and the derived facts hold, so the sample, its line numbers and the specification are consistent with each other. It says nothing about how Copilot behaves.

**Checking a Copilot run of the retro-app.** After `/retro-start` and `/retro-continue app: stk` have finished on `Desktop\retro-app-test\`, run `python -I validate_set.py <that folder>\retro\stk` from `samples/retro-app-key/`. It checks the structural gates only (unique edge IDs, every reverse row inverts a forward row, inventory equals carded, one `Q-nn` per unresolved target, Mermaid sizes and nodes, labels and scores). It does not check that the edges are right: diff the run's `edges/` rows against `expected-edges.txt` by hand or with `compare.py` adapted to the run's file shape. `golden/` is regenerated by `make_golden.py` and is ignored by git.
