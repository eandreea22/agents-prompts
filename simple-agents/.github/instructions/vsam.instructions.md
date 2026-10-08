---
description: 'VSAM and indexed file-access review checklist (organization, keys, alternate indexes, access verbs, file status, layout compatibility). Read when an artifact uses ORGANIZATION IS INDEXED or RELATIVE, or contains IDCAMS DEFINE CLUSTER, raw or converted.'
applyTo: '**/*.idcams,**/*.idcams.md,**/vsam/**/*.md,**/*.idcams/*'
---

# VSAM checklist

## Check when present

- Organization and access: KSDS, ESDS, or RRDS (from ORGANIZATION and the definition), ACCESS MODE (sequential, random, dynamic), and the DD or CICS file name it maps to.
- Keys: RECORD KEY, ALTERNATE RECORD KEY (`WITH DUPLICATES`), the alternate index and PATH used, and key position and length.
- Verbs: START, READ (and READ NEXT), WRITE, REWRITE, and DELETE, and the OPEN mode for each.
- File status handling after each verb, especially `00`, `02`, `10` (end of file), `22` (duplicate key), `23` (record not found), and `9x` codes. Record what the program does in each case.
- Layout compatibility: COBOL FD record length and key offsets versus the IDCAMS `DEFINE CLUSTER` (KEYS, RECORDSIZE), if available.
- Performance (CI/CA splits, buffering): report only as a review area with the measurement needed.
- Request when missing: the IDCAMS definition, alternate index and PATH definitions, and other programs that update the same file.

## Do not claim without evidence

- Do not assume the VSAM organization, key structure, or record size unless the definition is in the workspace or the user provides it.
- Do not treat an unchecked file status as a confirmed failure path; record it as a gap in error handling.

## Cite as

Use the VSAM reference block in [traceability](traceability.instructions.md).
