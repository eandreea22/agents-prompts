---
description: 'JCL and PROC review checklist (steps, DD statements, dataset lifecycle, GDGs, condition codes, restart and recovery). Read when analyzing JCL jobs or cataloged procedures, raw or converted.'
applyTo: '**/*.jcl,**/*.proc,**/*.prc,**/*.jcl.md,**/*.proc.md,**/*.prc.md,**/jcl/**/*.md,**/proclib/**/*.md,**/*.jcl/*,**/*.cntl/*,**/*.proclib/*'
---

# JCL and PROC checklist

## Check when present

- Job: JOB card parameters that affect execution (CLASS, REGION, COND, RESTART), and JCLLIB or JOBLIB/STEPLIB libraries.
- Steps: for each step, the program (`EXEC PGM=`) or procedure (`EXEC <proc>`), PARM, and step order.
- PROCs: the procedure members used, symbolic parameters and their overrides, and which values stay unresolved.
- DD statements: DD name to program file mapping (SELECT/ASSIGN), DSN, DISP (status, normal, abnormal), and SYSIN or control cards.
- Datasets: which step creates, reads, updates, or deletes each one; temporary datasets (`&&`) and their passing between steps.
- GDGs: relative generations (`(0)`, `(+1)`, `(-1)`) and which step creates or consumes each generation.
- Allocation: SPACE, DCB, and record format and length, and whether they match the program's FD layout.
- Condition handling: COND parameters, IF/THEN/ELSE/ENDIF, return codes each step can set, and how they propagate to later steps.
- Utilities: SORT, IDCAMS, IEBGENER, IEFBR14, and DB2 run programs (for example `IKJEFT01` with `DSN RUN`); record the control statements, since they define the real behavior.
- Step dependencies: data passed between steps and steps that must not run twice.
- Restart and recovery, for each restart point: input and output dataset state, DB2 work already committed, side effects of earlier steps, temporary dataset availability, GDG generation state, and the risk of duplicate or partial processing.
- Request when missing: PROC members, SYSIN or control-card members, the programs executed, IDCAMS definitions, and the scheduler or predecessor and successor jobs.

## Do not claim without evidence

- Do not claim a job is restartable only because a RESTART parameter or a restart step exists; restartability needs the state checks above.
- Do not resolve a symbolic parameter unless its value is visible in the JCL, the PROC, or an override; otherwise cite the symbolic and mark the name `Unknown - To be confirmed`.
- Do not assume dataset existence, contents, or GDG generation counts from the JCL alone.
- Do not state job scheduling, frequency, or dependencies on other jobs unless scheduler information is provided.

## Cite as

Use the JCL reference block in [traceability](traceability.instructions.md).
