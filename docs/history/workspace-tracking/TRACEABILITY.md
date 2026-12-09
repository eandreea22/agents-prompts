# Provenance and traceability standard

> **Archived 2026-12-09.** Pre-restructure project tracking from the local development workspace, superseded by the current repository documentation.
> Paths named below, such as `simple-agents/...`, `copilot-skills-lab/...` and `agents-prompts/`-relative paths, no longer exist, and links outside this folder no longer resolve. The body is kept unchanged as a record.

How every analysis records where its evidence came from and how conclusions trace back to authoritative mainframe source. This page is the design master. Copilot cannot read `docs/` at runtime (ARCHITECTURE.md C-5), so the corporate files use a condensed runtime copy, `agents-prompts/simple-agents/.github/instructions/traceability.instructions.md`, which the global instructions, the agent, and the prompts link to (D-013). Keep the two in sync: mirror every change to sections 1-7 in the runtime copy in the same session (risk R-5 in [ARCHITECTURE.md](ARCHITECTURE.md#9-open-risks)). Policy source: [project_description.md](../project_description.md#evidence-standard); labels per [D-005](DECISIONS.md#d-005-three-evidence-labels-plus-a-0-100-confidence-scale); converter treated as a black box per [D-006](DECISIONS.md#d-006-keep-the-existing-converter), narrowed by D-015 in [DECISIONS.md](DECISIONS.md): source is read raw; only documents are converted.

## 1. Ground rules

1. The raw mainframe source is authoritative and is read directly (local files such as `programs/`, or Zowe data-set workspace folders). A converted Markdown copy of source is optional and secondary: read it only if no raw file exists; it is never independent truth.
2. Do not depend on converter internals. Its output format and preserved identifiers are Unknown. Use an identifier (member name, paragraph, step, DD, line number) only when it is visible in the file being read.
3. Never invent members, datasets, paragraphs, steps, DD names, line numbers, DB2/VSAM/CICS/MQ objects, or evidence. If a value is not visible, write `Unknown` and add `To be confirmed`.
4. Every claim carries one label: **Confirmed**, **Inference**, or **Unknown** (with `(not analyzed)` or `(assumed: ...)` where it applies). A 0-100 confidence score is an optional companion, most useful for Inference; it never replaces the label.
5. **Confirmed** requires evidence in the code, JCL/PROC, copybook, or DDL/resource definition itself (raw source, or a Markdown copy of it), cited. A statement supported only by code comments, specifications, other documents, earlier analyses, or a user statement is Inference at most, with that source named.
6. When documentation (including specifications and code comments) and code disagree, record both and flag the conflict. The code is authoritative for current behavior; the discrepancy goes to "Required next:" as a stakeholder decision.

## 2. Provenance record

Keep one record per analyzed artifact, in the analysis output (for example a "Sources" table). Fields:

| Field | Content | If not visible |
|---|---|---|
| Artifact | Name as used in the analysis (program ID, copybook, JCL/PROC member, etc.) | Required; never guessed |
| Type | COBOL, COPYBOOK, JCL, PROC, DB2 DDL/SQL, VSAM definition, CICS definition, MQ definition, document, other | `Unknown` |
| Mainframe source | Dataset and member as retrieved through Zowe, e.g. `HLQ.SRC.COBOL(MEMBER)`, or the temporary DSN used; add the Zowe profile when a `[...]` workspace folder prefix shows it (the prefix is read as the profile or system name: Inference) | `Unknown - To be confirmed` |
| Retrieved | Retrieval date (YYYY-MM-DD) and, if known, who retrieved it | `Unknown - To be confirmed` |
| Local original | Workspace path (local folder or Zowe workspace folder) of the raw source file read | `Not kept` |
| Converted Markdown (if any) | Workspace path of a converted Markdown copy of the source | `None` (analysis then cites the raw source) |
| Version marker | Anything visible that identifies the version (change log line, date, level) | `Unknown` |
| Label | Confirmed if each field was read from the workspace or stated by the user; otherwise Unknown | — |

A local folder name is not evidence of a data set name. The mainframe source (DSN) is Confirmed only from a user statement in the provenance (the D-005 provenance exception) or from a Zowe workspace folder path.

Example row (synthetic):

| Artifact | Type | Mainframe source | Retrieved | Local original | Converted Markdown (if any) | Version marker | Label |
|---|---|---|---|---|---|---|---|
| ZZBILL01 | COBOL | `SYN.TEST.COBOL(ZZBILL01)` | 2026-10-05 | `programs/ZZBILL01.cbl` | None | Unknown | Confirmed |

## 3. Citing Markdown vs original source

- Cite the file actually read: the raw source file (default) or, only if no raw file exists, a converted Markdown copy.
- Add a line number only after checking that line in that file: `src:118` for raw source (default); `md:120` only if a Markdown copy was read. Never translate one into the other; the converter's line mapping is Unknown.
- Quote the evidence text as it appears. If the Markdown wording may differ from the original (for example reformatted code), say so and, for decisions that matter, confirm against the original.
- A conclusion drawn only from a Markdown copy is Confirmed for the Markdown; when fidelity matters, add `Original not checked - To be confirmed`. This note applies only to Markdown copies, never to raw source.

## 4. Source reference formats

Use the block that matches the artifact. Omit a field that does not apply; write `Unknown` for one that applies but is not visible. `Line:` is optional and follows section 3.

```text
Source: ZZBILL01.cbl           (COBOL)
Paragraph: 2100-CALC-AMOUNT    (or Section:, Division:)
Line: src:118                  (md:<n> only for a Markdown copy)
Evidence: CALL 'ZZRATE02' USING WS-RATE-AREA
```

```text
JCL: ZZBILLD                   (or PROC:)
Step: STEP020
DD: INFILE
Evidence: DSN=SYN.BILL.DAILY.INPUT,DISP=SHR
```

```text
Copybook: ZZCUSTRC
Included by: ZZBILL01 / WORKING-STORAGE (COPY statement)
Field: CUST-STATUS PIC X(01)
Evidence: 88 CUST-ACTIVE VALUE 'A'
```

```text
DB2: SYNSCHEMA.ZZ_INVOICE      (table or view)
Accessed by: ZZBILL01 / 3000-WRITE-INVOICE
Operation: INSERT              (SELECT, UPDATE, DELETE, cursor name, ...)
Evidence: EXEC SQL INSERT INTO ZZ_INVOICE ...
```

```text
VSAM: SYN.BILL.CUSTMAST.KSDS   (or sequential dataset)
Accessed by: ZZBILL01 / FD CUSTMAST, JCL ZZBILLD / STEP020 / DD CUSTMAST
Organization: KSDS             (from SELECT/ASSIGN or a definition, if visible)
Evidence: SELECT CUSTMAST ASSIGN TO CUSTMAST ORGANIZATION IS INDEXED
```

```text
CICS: transaction ZZB1 / program ZZBILL09
Command: LINK                  (XCTL, START, READ, SEND MAP, ...)
Location: ZZBILL09 / 1000-MAIN
Evidence: EXEC CICS LINK PROGRAM('ZZRATE02')
```

```text
MQ: queue SYN.BILL.REQUEST     (queue name or the variable holding it)
Operation: MQPUT               (MQGET, MQOPEN, ...)
Location: ZZBILL05 / 4000-SEND-REQUEST
Evidence: CALL 'MQPUT' USING HCONN HOBJ ...
```

If a resource name comes from a variable or a JCL symbolic and its value is not visible, cite the variable and mark the resolved name `Unknown - To be confirmed`.

## 5. Traceability chain

Trace from the change or requirement down to the work items:

```text
Requirement -> Documents -> Programs -> Copybooks -> DB2 / VSAM / datasets -> CICS / MQ interfaces -> JCL / PROC -> Tasks
```

- Create a link only when evidence exists; each link gets its own label and reference.
- A link that cannot be confirmed is Inference (with confidence) or Unknown; never present it as Confirmed.
- List gaps explicitly (a link with no evidence, or an artifact not yet retrieved) and raise them through section 6.
- Not every column applies to every change; write `-` for not applicable and `Unknown` for not yet determined.

Template:

| Req | Document | Program | Copybook | Data (DB2/VSAM/dataset) | Interface (CICS/MQ) | JCL/PROC | Task | Label (confidence) | Evidence / gap |
|---|---|---|---|---|---|---|---|---|---|

Filled example (all names synthetic):

| Req | Document | Program | Copybook | Data (DB2/VSAM/dataset) | Interface (CICS/MQ) | JCL/PROC | Task | Label (confidence) | Evidence / gap |
|---|---|---|---|---|---|---|---|---|---|
| REQ-01 Add late fee | `docs/ZZ-billing-spec.md` 3.2 | ZZBILL01 | ZZCUSTRC | ZZ_INVOICE (DB2) | - | ZZBILLD / STEP020 | TSK-01 | Confirmed | ZZBILL01.cbl / 2100-CALC-AMOUNT / INSERT INTO ZZ_INVOICE |
| REQ-01 | same | ZZRATE02 | Unknown | Unknown | - | Unknown | TSK-02 | Inference (60) | Called from ZZBILL01 / 2100-CALC-AMOUNT; source not retrieved (see Required next 1) |
| REQ-01 | same | ZZBILL09 | ZZCUSTRC | SYN.BILL.CUSTMAST.KSDS | CICS ZZB1 | - | Unknown | Unknown (not analyzed) | Online path shares the copybook; impact potential only |

## 6. Missing artifacts and open questions

Never guess the contents of an unavailable dependency. Continue with limited scope and end the answer with a "Required next:" block. Blocking items come first. Items are numbered continuously; in project mode the `Q-nn` IDs in `06_open_questions.md` replace this sequential numbering.

```text
Required next:

Blocking
1. COBOL: ZZRATE02
   Category: missing source artifact
   Reason: called from ZZBILL01 / 2100-CALC-AMOUNT
   Needed to determine: rate lookup and return-code behavior
   Retrieve: Zowe Explorer > Data Sets > SYN.TEST.COBOL(ZZRATE02) (library Unknown - To be confirmed); add the data set to the workspace or download the member to `programs/`
   Owner: developer (or Unknown)

Non-blocking
2. Document: billing fee rules
   Category: missing documentation | stakeholder decision
   Reason: spec 3.2 does not define rounding
   Needed to determine: expected rounding of the late fee
   Retrieve: ask the business analyst
   Owner: business analyst
```

- **Blocking:** without it, no Confirmed or Inference conclusion can be reached on an in-scope question. **Non-blocking:** every other item; improves confidence or completeness only.
- IBM-supplied or system members (for example SQLCA, DSNTIAR, DFHCOMMAREA, DFHAID, DFHBMSCA, IKJEFT01, IDCAMS, IEFBR14, CSQ* MQ copybooks) are never requested as missing artifacts; name them as system-supplied.
- **Category:** missing source artifact, missing documentation, dependency question, stakeholder decision, environment/runtime question.
- **Retrieve:** the dataset/member or Zowe path if known; otherwise `Unknown - To be confirmed`. Never invent a library name.
- **Owner:** suggested only if inferable; otherwise `Unknown`.

## 7. Finding format

```text
Finding: ZZBILL01 writes ZZ_INVOICE without checking SQLCODE after INSERT.
Evidence: Source: ZZBILL01.cbl / Paragraph: 3000-WRITE-INVOICE / Evidence: EXEC SQL INSERT ... (no IF SQLCODE follows)
Impact: direct - failed inserts are not detected in the daily run (ZZBILLD / STEP020)
Confidence: Confirmed (90)
Recommendation: add SQLCODE handling; confirm the error-handling standard with the owner. Not validated in the current environment.
```

- **Impact** states direct, indirect, or potential, with the reason.
- **Confidence** is the label plus an optional 0-100 score (bands: 0-20 very low, 21-40 low, 41-60 medium, 61-80 high, 81-100 very high).
- **Recommendation** separates analysis from implementation and states what was not validated.
