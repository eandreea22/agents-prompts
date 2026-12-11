# Shared reference - workspace inputs

How every skill locates and reads its inputs. The workspace is a partial view of the application: no mainframe access; missing items go to `Required next:` (see `shared/templates/required-next-format.md`).

## Locate the artifact

- Start from what the user names (program, copybook, job, change id, path).
- Search file names and content with `fileSearch`, `textSearch`, and `listDirectory` (use `textSearch` if `codebase` is unavailable). Do not assume fixed folders.
- `.github/` and `shared/` hold instructions, never evidence: do not search, cite, or analyze them, and never write output there. The one exception is the JCL rules store, `.github/skills/jcl-analysis/references/jcl-local-rules.md`, appended to only on a confirmed rule per `shared/references/jcl-rule-proposals.md`. Even then it is never evidence: a stored rule supports `Inference` at most.

## Raw source first

- Read raw source first (COBOL, copybooks, JCL, PROCs, DDL) as downloaded; source is never converted.
- Read a Markdown copy of source only when no raw file exists, and cite the file actually read (`md:<n>` instead of `src:<n>`). A statement supported only by the Markdown copy carries `Original not checked - To be confirmed` when fidelity matters (see `shared/references/evidence-rules.md`).
- The same member in several folders (local folder, Zowe data-set folder, Markdown copy) is one artifact: cite the raw local copy and list the others in the coverage line.

## Type by content

Decide the artifact type from content, never from the file name, folder, or extension:

| Marker in the content | Type |
|---|---|
| `IDENTIFICATION DIVISION`, `PROGRAM-ID`, `PROCEDURE DIVISION` | COBOL program |
| `01`/`05` levels with `PIC` and no `PROCEDURE DIVISION` | Copybook |
| `EXEC SQL DECLARE ... TABLE` | DCLGEN |
| `//name JOB`, `EXEC PGM=`, `DD` statements | JCL job |
| `//name PROC` ... `PEND`, or a member run by `EXEC <proc>` | PROC |
| `DEFINE CLUSTER`, IDCAMS control cards | VSAM definition |
| `CREATE TABLE`, `CREATE INDEX` | DB2 DDL |

If the content matches no marker, the type is `Unknown - To be confirmed`; ask the user.

## Documents

- Project documents usually sit in a `documents/` folder; discover them by search, do not assume the folder. For a retro set the user names the documents folder and it is never discovered by search; it is a source folder.
- Read Markdown first (documents are converted to Markdown by an external converter), then plain text.
- List any other format (for example `.docx`, `.pdf`, `.xlsx`) as `Unknown (not analyzed)` and ask for a Markdown conversion in `Required next:`.
- A statement supported only by a document, comment, earlier analysis, or user statement is Inference at most.

## Zowe data-set folders

- A data-set folder added with Zowe Explorer "Add to Workspace" uses the `zowe-ds` scheme and shows as `[QUALIFIER]DATASET.NAME` (for example `[SDEV]HLQ.SRC.COBOL`).
- List members with `listDirectory` and read them with `readFile`.
- Search there may be incomplete: state search coverage in that folder as Unknown. No search hits there never means "not used".
- A folder display name is not evidence of a data set name unless the user confirms it.
- Add a Non-blocking `Required next:` item to download the members into a local folder; make it Blocking when a needed member could not be read. Retrieve wording: Zowe Explorer "Download All Members..." (v3.5.0 and later; untick Generate Directory Structure; set Override File Extension such as `cbl`, `cpy`, `jcl`). Before v3.5.0, open each member and use File > Save As.

## Search coverage

Every answer that relies on a search states coverage in one line: folders searched, Zowe data-set folders listed (coverage Unknown), and that artifacts outside the workspace are not analyzed. See `shared/references/dependency-search.md` for search patterns.

## Earlier analysis

Any earlier analysis of the same subject is Inference at most: read it first, validate each conclusion against current source, and confirm only with new evidence.
