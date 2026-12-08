# VSAM checklist

Shared checklist for VSAM and indexed file access. Read when the content contains `ORGANIZATION IS INDEXED` or `RELATIVE`, `ACCESS MODE IS DYNAMIC`, `RECORD KEY`, `IDCAMS`, or `DEFINE CLUSTER`, raw or converted.

## Check when present

- **Organization and access:** KSDS, ESDS, or RRDS (from ORGANIZATION and the definition), ACCESS MODE (sequential, random, dynamic), and the DD or CICS file name it maps to.
- **Keys:** RECORD KEY, ALTERNATE RECORD KEY (`WITH DUPLICATES`), the alternate index and PATH used, and key position and length.
- **Verbs:** START, READ (and READ NEXT), WRITE, REWRITE, DELETE, and the OPEN mode for each.
- **File status** after each verb, especially `00`, `02`, `10` (end of file), `22` (duplicate key), `23` (record not found), and `9x`. Record what the program does in each case.
- **Layout compatibility:** COBOL FD record length and key offsets versus the IDCAMS `DEFINE CLUSTER` (KEYS, RECORDSIZE), if available.
- **IDCAMS control cards** (JCL `SYSIN`): DEFINE, DELETE, REPRO, PRINT, VERIFY; record the cluster, the action, and how the step's condition code is handled.
- **Performance** (CI/CA splits, buffering): report only as a review area with the measurement needed.
- **Request when missing:** the IDCAMS definition, alternate index and PATH definitions, and other programs that update the same file.

## Do not claim without evidence

- Do not assume the VSAM organization, key structure, or record size unless the definition is in the workspace or the user provides it.
- Do not treat an unchecked file status as a confirmed failure path; record it as a gap in error handling.
- `IDCAMS` is system-supplied: never request it; trace its control cards instead.

## Cite as

Use the VSAM reference block in `shared/templates/finding-format.md`.
