# documentation-generation - reference: provenance

Rules for the Sources table and for citing evidence.

## Sources table

One row per analyzed artifact in `analysis-index.md`'s Sources section (also in the Evidence sections of `programs/<MEMBER>.md`, `copybooks/<MEMBER>.md` and `jobs/<JOB>.md`).

| Field | Content | If not visible |
|---|---|---|
| Artifact | Name as used in the analysis (PROGRAM-ID, copybook, JCL/PROC member, …) | Required; never guessed |
| Type | COBOL, COPYBOOK, JCL, PROC, DB2 DDL/SQL, VSAM definition, CICS definition, MQ definition, document, other | `Unknown` |
| Mainframe source | Dataset and member as retrieved through Zowe, or the temporary DSN used | `Unknown - To be confirmed` |
| Retrieved | Retrieval date (YYYY-MM-DD) and, if known, who retrieved it | `Unknown - To be confirmed` |
| Local original | Workspace path (local folder or Zowe workspace folder) of the raw source file read | `Not kept` |
| Converted Markdown (if any) | Workspace path of a converted Markdown copy of the source | `None` (cite the raw source) |
| Version marker | Anything visible that identifies the version (change-log line, date, level) | `Unknown` |
| Label | `Confirmed` if each field was read from the workspace or stated by the user; otherwise `Unknown` | — |

**A local folder name is not evidence of a dataset name.** Mainframe source is Confirmed only from a user statement in the provenance or from a Zowe workspace folder path like `[SDEV]HLQ.SRC.COBOL`.

## Citation rules

- **Cite the file actually read:** the raw source file (default) or, only if no raw file exists, a converted Markdown copy.
- **Line numbers:** add after checking that line in that file. `src:118` for raw source. `md:120` only when a Markdown copy was read. Never translate between the two — the converter's line mapping is Unknown.
- **Quote verbatim.** If the Markdown may differ from the original (reformatted code, etc.), say so and confirm decisions that matter against the original.
- **Markdown-only conclusion:** Confirmed for the Markdown. Add `Original not checked - To be confirmed` when fidelity matters.

## Reference blocks

Use the block that matches the artifact type. Full list in `shared/templates/finding-format.md`:

- **COBOL** — Source / Paragraph / Line / Evidence
- **JCL** — JCL / Step / DD / Evidence
- **Copybook** — Copybook / Included by / Field / Evidence
- **DB2** — DB2 / Accessed by / Operation / Evidence
- **VSAM** — VSAM / Accessed by / Organization / Evidence
- **CICS** — CICS / Command / Location / Evidence
- **MQ** — MQ / Operation / Location / Evidence

Omit fields that do not apply; write `Unknown` for fields that apply but are not visible.

## When a resource name is in a variable

If the agent sees `CALL WS-TARGET` or `EXEC SQL SELECT … FROM :WS-TABLE :END-EXEC`, cite the variable and record the resolved name as `Unknown - To be confirmed`. Add a `Required next:` entry asking for the value.

## Partial workspace

Always state that callers, consumers, or dependents outside the workspace are not analyzed. Do not claim completeness.

See also:
- `.github/skills/documentation-generation/references/output-structure.md`
- `shared/templates/required-next-format.md`
- `shared/templates/finding-format.md`
- `shared/references/evidence-rules.md`
