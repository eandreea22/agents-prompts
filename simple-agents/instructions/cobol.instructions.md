---
description: 'COBOL program and copybook review checklist (data definitions, control flow, file status, return codes, abend risks). Read when analyzing COBOL source or copybooks, raw or converted.'
applyTo: '**/*.cbl,**/*.cob,**/*.cobol,**/*.cpy,**/*.copy,**/*.cbl.md,**/*.cob.md,**/*.cobol.md,**/*.cpy.md,**/*.copy.md,**/cobol/**/*.md,**/copybook*/**/*.md,**/*.cobol/*,**/*.copy/*,**/*.copylib/*'
---

# COBOL and copybook checklist

## Check when present

- Identification: `PROGRAM-ID`, the program's role (batch, online, called subprogram), and its entry points (`PROCEDURE DIVISION USING`, `ENTRY`).
- Data definitions: WORKING-STORAGE and LINKAGE SECTION items that the analyzed logic uses, with PIC, USAGE (DISPLAY, COMP, COMP-3), and sign.
- Copybooks: every `COPY` member (with `REPLACING`), where it is included, and whether it is present in the workspace.
- REDEFINES, OCCURS (including `DEPENDING ON`), indexes and subscripts, and reference modification: record the bounds and what drives them.
- Initialization: `VALUE` clauses, `INITIALIZE`, and fields used before they are set on the analyzed path.
- Numeric handling: validation before arithmetic, signed and packed-decimal moves, truncation on `MOVE` or `COMPUTE`, and `ON SIZE ERROR`.
- Control flow: main paragraph sequence, PERFORM ranges, GO TO targets, loop exit conditions, and the paths that end the program (`GOBACK`, `STOP RUN`).
- Files: SELECT/ASSIGN names (they map to JCL DD names), FD record layouts, OPEN modes, FILE STATUS checks after each I/O, and end-of-file handling.
- Calls: static and dynamic `CALL` targets (for a variable, record the variable and where it is set), `USING` parameters, and how the return code or status is checked.
- Data propagation: fields passed to called programs, written to files or tables, or returned to the caller, and whether caller and callee layouts match.
- Error handling: what is set or displayed on error, `RETURN-CODE` values, and abend or ABEND-routine calls.
- Abend and data risks to look for: S0C7 (invalid numeric data), S0C4 (addressing, bad subscripts), file status errors, truncation, uninitialized fields, wrong REDEFINES interpretation, record-layout mismatches, sign errors, infinite loops, and wrong end-of-file processing.
- Performance (batch window, repeated I/O or calculations, table search): report only as a review area with the measurement needed to validate it.
- Embedded `EXEC SQL`, `EXEC CICS`, or MQ calls: also read [db2](db2.instructions.md), [cics](cics.instructions.md), or [mq](mq.instructions.md).
- Request when missing: copybook members, called programs, the caller and its parameter layout, and the JCL that runs a batch program.

## Do not claim without evidence

- Do not report an abend risk as Confirmed unless the execution path and the data conditions that trigger it are both evidenced; otherwise label it Inference with the missing condition.
- Do not infer a copybook layout, field size, or 88-level value from its name or usage; an unseen copybook is Unknown (not analyzed).
- Do not resolve a dynamic `CALL` target unless the value assigned to the variable is visible.
- Do not assume caller and callee layouts match unless both definitions have been read.
- Do not state that a performance change will improve run time without measurements.

## Cite as

Use the COBOL and Copybook reference blocks in [traceability](traceability.instructions.md).
