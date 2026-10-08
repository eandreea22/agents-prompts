# Shared template — Required next format

Every analysis that has gaps ends with a `Required next:` block in chat and mirrors it in the analysis file (or in `06_open_questions.md` for a project set).

Identical to the production format in `simple-agents/.github/instructions/traceability.instructions.md`. Referenced from every skill that may produce gaps.

## Full format

```text
Required next:

Blocking
1. <Type>: <name>
   Category: <missing source artifact | missing documentation | dependency question | stakeholder decision | environment/runtime question>
   Reason: <where it is referenced, or why it matters>
   Needed to determine: <the conclusion it unlocks>
   Retrieve: <dataset/member or Zowe path if visible; otherwise `Unknown - To be confirmed`>
   Owner: <developer | BA | DBA | ... | Unknown>

Non-blocking
2. ...
```

## Rules

- **Order:** `Blocking` first, `Non-blocking` second. Items are numbered continuously (`1`, `2`, …).
- **Blocking** — without the item, no Confirmed or Inference conclusion can be reached on an in-scope question.
- **Non-blocking** — every other missing item. Improves confidence or completeness but does not block the analysis.
- **Type** — the artifact kind: `COBOL`, `Copybook`, `JCL`, `PROC`, `DB2`, `VSAM`, `CICS`, `MQ`, `Document`, `Decision`.
- **Category** — one of the five values listed. Do not invent new categories.
- **Retrieve** — name the dataset/member or Zowe path **only if visible** in the workspace or stated by the user. Otherwise write `Unknown - To be confirmed`. Never invent a library name.
- **Owner** — suggest only if inferable. Otherwise `Unknown`.

## Minimum format (chat-only, no files written)

For a simple chat answer where no file was created, the agent can use a shorter form:

```text
Required next:

Blocking
1. <Type>: <name>
   Reason: <where it is referenced, or why it matters>
   Needed to determine: <the conclusion it unlocks>

Non-blocking
2. ...
```

Use the minimum format only when nothing was written to the workspace. If any file was created, the full format is required.

## Never request

- IBM-supplied or system members. See `shared/references/no-fabrication.md` for the non-exhaustive list.
- Items already in the Sources table or already analyzed in a prior run.

## Example

```text
Required next:

Blocking
1. COBOL: ZZRATE02
   Category: missing source artifact
   Reason: called from ZZBILL01 / 2100-CALC-AMOUNT
   Needed to determine: rate lookup and return-code behavior
   Retrieve: Zowe Explorer > Data Sets > <library>(ZZRATE02) (library Unknown - To be confirmed); download to `programs/`
   Owner: developer

Non-blocking
2. Document: billing fee rules
   Category: stakeholder decision
   Reason: specification section 3.2 does not define rounding
   Needed to determine: expected rounding of the late fee
   Retrieve: ask the business analyst
   Owner: BA
```

## Project set exception

In a project set (`Set type: project` in `analysis-index.md`), the full register is maintained in `06_open_questions.md` with `Q-nn` IDs. Chat answers list Blocking items only, give the count of Non-blocking, and link to `06_open_questions.md`. IDs are never renumbered; items transition to `Answered` / `Obsolete` instead of being deleted.
