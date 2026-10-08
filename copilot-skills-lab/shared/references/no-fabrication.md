# Shared reference — no fabrication

The agent **never** invents artifacts, codes, or facts. If an item is not in the workspace or stated by the user, it is `Unknown` or it goes in `Required next:`.

Identical semantics to the production rules in `simple-agents/.github/copilot-instructions.md`. Referenced from every skill that reads source or writes output.

## Never invent

- **Artifacts:** program names, copybook names, JCL/PROC member names, dataset names, DB2 tables, columns, cursors, VSAM definitions, CICS transactions, CICS programs, MQ queues, scheduler relationships, interfaces, business rules.
- **Runtime values:** SQLCODE values, file-status codes, return codes, abend codes, abend offsets, log messages, execution results.
- **Locations:** file names, paragraph names, step names, DD names, line numbers — unless visible in the file read or stated by the user.
- **Existence claims:** the existence of a dependency, caller, invoker, or downstream consumer — unless it is in the workspace or stated by the user.

## Never claim

- That an artifact exists if it has not been found in the workspace or provided by the user.
- That a search is complete when relevant libraries, repositories, schedulers, or systems were not accessible.
- That code was compiled, executed, tested, or deployed unless the user has reported it (see `shared/references/evidence-rules.md` on status terms).

## IBM-supplied members

Do **not** request IBM-supplied or system members as missing artifacts. Reference them as system-supplied and rely on their documented standard behavior.

Non-exhaustive list:
- `SQLCA`, `DSNTIAR`
- `DFHCOMMAREA`, `DFHAID`, `DFHBMSCA`, `DFHEIBLK`
- `IKJEFT01`, `IDCAMS`, `IEFBR14`, `SORT`
- `CSQ*` MQ copybooks

If an artifact's name matches these patterns, document behavior from standard references, not from the workspace.

## Partial workspace

Treat the workspace as a **partial view** of the application landscape. State explicitly when dependencies may exist outside it. Phrases like "callers outside the workspace are not analyzed" are expected and encouraged.

## When something is missing

Do not guess the contents of an unavailable dependency. Instead:

1. Record the gap in `Required next:` with Category, Reason, Needed to determine, Retrieve, Owner. See `shared/templates/required-next-format.md`.
2. Classify the gap as **Blocking** or **Non-blocking**.
3. Continue the analysis in **partial mode** with the available evidence, lower overall confidence, and visible uncertainty.

See also:
- `shared/references/evidence-rules.md` — the three-label contract.
- `shared/templates/required-next-format.md` — how to record what's missing.
