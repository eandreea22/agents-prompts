---
description: 'Provenance record, source citation formats, traceability chain, full Required next format, and finding format for COBOL/mainframe analysis. Read before writing analysis outputs or citing evidence.'
---
# Provenance and traceability

All names below (`ZZ...`, `SYN...`) are synthetic placeholders that show a format. Never copy them into an analysis.

## Ground rules

- Treat the raw mainframe source as authoritative. A converted Markdown copy of source is optional and secondary; read it only if no raw file exists.
- Do not rely on converter internals. Use a member name, paragraph, step, DD, or line number only when it is visible in the file read; otherwise write `Unknown - To be confirmed`.
- Label every claim `Confirmed`, `Inference`, or `Unknown` (with `(not analyzed)` or `(assumed: ...)`), plus an optional `(0-100)` score.

## Provenance record

Keep one row per analyzed artifact in a Sources table of the analysis output:

| Field | Content | If not visible |
|---|---|---|
| Artifact | Name as used in the analysis (program ID, copybook, JCL/PROC member, ...) | Required; never guessed |
| Type | COBOL, COPYBOOK, JCL, PROC, DB2 DDL/SQL, VSAM definition, CICS definition, MQ definition, document, other | `Unknown` |
| Mainframe source | Dataset and member as retrieved through Zowe, or the temporary DSN used | `Unknown - To be confirmed` |
| Retrieved | Retrieval date (YYYY-MM-DD) and, if known, who retrieved it | `Unknown - To be confirmed` |
| Local original | Workspace path (local folder or Zowe workspace folder) of the raw source file read | `Not kept` |
| Converted Markdown (if any) | Workspace path of a converted Markdown copy of the source | `None` (cite the raw source) |
| Version marker | Anything visible that identifies the version (change log line, date, level) | `Unknown` |
| Label | `Confirmed` if each field was read from the workspace or stated by the user; otherwise `Unknown` | - |

A local folder name is not evidence of a data set name. Mainframe source is Confirmed only from a user statement in the provenance or from a Zowe workspace folder path.

## Citing Markdown vs original source

- Cite the file actually read: the raw source file (default) or, only if no raw file exists, a converted Markdown copy.
- Add a line number only after checking that line in that file: `src:118` for raw source (default); `md:120` only if a Markdown copy was read. Never translate one into the other; the converter's line mapping is Unknown.
- Quote evidence text as it appears. If the Markdown may differ from the original (for example reformatted code), say so and confirm decisions that matter against the original.
- A conclusion drawn only from a Markdown copy is Confirmed for the Markdown. When fidelity matters, add `Original not checked - To be confirmed`; this note applies only to Markdown copies, never to raw source.

## Reference blocks

Use the block that matches the artifact. Omit a field that does not apply; write `Unknown` for one that applies but is not visible. `Line:` is optional and follows the citation rules above.

```text
Source: <file read>              (COBOL)
Paragraph: <name>                (or Section:, Division:)
Line: src:<n>  (md:<n> only for a Markdown copy)
Evidence: <quoted statement>

JCL: <job>                       (or PROC:)
Step: <step>
DD: <ddname>
Evidence: <quoted statement>

Copybook: <name>
Included by: <program> / <division or section> (COPY statement)
Field: <field and PIC>
Evidence: <quoted statement>

DB2: <schema.table or view>
Accessed by: <program> / <paragraph>
Operation: <SELECT | INSERT | UPDATE | DELETE | cursor name>
Evidence: <quoted statement>

VSAM: <dataset>                  (or sequential dataset)
Accessed by: <program> / FD <file>, JCL <job> / <step> / DD <ddname>
Organization: <KSDS | ESDS | RRDS | sequential>  (only if visible)
Evidence: <quoted statement>

CICS: transaction <id> / program <name>
Command: <LINK | XCTL | START | READ | SEND MAP | ...>
Location: <program> / <paragraph>
Evidence: <quoted statement>

MQ: queue <name or variable holding it>
Operation: <MQOPEN | MQPUT | MQGET | ...>
Location: <program> / <paragraph>
Evidence: <quoted statement>
```

If a resource name comes from a variable or a JCL symbolic whose value is not visible, cite the variable and write the resolved name as `Unknown - To be confirmed`.

## Traceability chain

```text
Requirement -> Documents -> Programs -> Copybooks -> DB2 / VSAM / datasets -> CICS / MQ interfaces -> JCL / PROC -> Tasks
```

- Create a link only when evidence exists, and give each link its own label and reference.
- Mark a link that cannot be confirmed as Inference (with a score) or Unknown; never as Confirmed.
- List every gap (a link without evidence, or an artifact not yet retrieved) and raise it in `Required next:`.
- Write `-` for a column that does not apply and `Unknown` for one not yet determined.

| Req | Document | Program | Copybook | Data (DB2/VSAM/dataset) | Interface (CICS/MQ) | JCL/PROC | Task | Label (confidence) | Evidence / gap |
|---|---|---|---|---|---|---|---|---|---|

## Required next (full format)

Use this format in chat and mirror it in `analysis-index.md`. Number items continuously; `Blocking` items come first. In project mode, the `Q-nn` IDs in `06_open_questions.md` replace this sequential numbering.

```text
Required next:

Blocking
1. COBOL: ZZRATE02
   Category: missing source artifact
   Reason: called from ZZBILL01 / 2100-CALC-AMOUNT
   Needed to determine: rate lookup and return-code behavior
   Retrieve: Zowe Explorer > Data Sets > <library>(ZZRATE02) (library Unknown - To be confirmed); add the data set to the workspace or download the member to `programs/`
   Owner: developer

Non-blocking
2. Document: billing fee rules
   Category: stakeholder decision
   Reason: specification section 3.2 does not define rounding
   Needed to determine: expected rounding of the late fee
   Retrieve: ask the business analyst
   Owner: Unknown
```

- `Blocking`: without the item, no Confirmed or Inference conclusion can be reached on an in-scope question. `Non-blocking`: every other item; it only improves confidence or completeness.
- Never list IBM-supplied or system members (for example SQLCA, DSNTIAR, DFHAID, IDCAMS, CSQ* copybooks) as missing; name them as system-supplied.
- Category is one of: missing source artifact, missing documentation, dependency question, stakeholder decision, environment/runtime question.
- Retrieve names the dataset/member or Zowe path only if it is visible; otherwise write `Unknown - To be confirmed`. Never invent a library name. Owner is suggested only if inferable; otherwise write `Unknown`.

## Finding format

```text
Finding: <one-sentence statement>
Evidence: <reference block fields, condensed>
Impact: <direct | indirect | potential> - <reason>
Confidence: <label> (<0-100>) - <one-line justification>
Recommendation: <action>; state what was not validated
```

- Impact states direct, indirect, or potential, always with the reason. Confidence is the label plus an optional 0-100 score (0-20 very low, 21-40 low, 41-60 medium, 61-80 high, 81-100 very high).
- Recommendation separates analysis from implementation and ends with `Not validated in the current environment.` when nothing was validated.
