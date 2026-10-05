---
description: 'CICS review checklist (transactions, program linkage, COMMAREA and channels, RESP handling, files and queues, syncpoint, maps). Read when an artifact contains EXEC CICS or BMS maps, including converted Markdown.'
applyTo: '**/*.bms,**/*.bms.md,**/cics/**/*.md'
---

# CICS checklist

## Check when present

- Transaction and program: transaction ID if visible, and whether the design is pseudo-conversational (`RETURN TRANSID`, EIBCALEN checks).
- Linkage: `LINK`, `XCTL`, `START`, and `RETURN` targets; for a variable target, record the variable and where it is set.
- Data passing: COMMAREA layout and length, channels and containers, and whether caller and callee layouts match.
- EIB fields used (EIBCALEN, EIBAID, EIBTRNID, EIBRESP).
- Response handling: `RESP`/`RESP2` checks, `HANDLE CONDITION` or `HANDLE ABEND`, and `NOHANDLE`; record which conditions are handled and which are not.
- Resources: files (`READ`, `WRITE`, `REWRITE`, `DELETE`, `STARTBR`), TS and TD queues, and maps (`SEND MAP`, `RECEIVE MAP`) with their mapset.
- Syncpoint and recovery: `SYNCPOINT` and `SYNCPOINT ROLLBACK`, and the effect on DB2 or MQ work in the same task.
- Storage: `GETMAIN`/`FREEMAIN` and addressability of LINKAGE items.
- Change effects to consider: response time, task duration, recoverability, resource contention, and existing callers and linked programs.
- Request when missing: BMS mapsets, programs reached by LINK, XCTL, or START, COMMAREA copybooks, and resource definitions (transaction, file, or queue) if the analysis depends on them.

## Do not claim without evidence

- Do not claim a CICS command succeeded unless its response handling or an execution result is available.
- Do not infer a transaction ID, file definition, or queue attribute from a program name; resource definitions are Unknown unless provided.
- Do not assume pseudo-conversational behavior without the `RETURN TRANSID` and COMMAREA logic in the source.

## Cite as

Use the CICS reference block in [traceability](traceability.instructions.md).
