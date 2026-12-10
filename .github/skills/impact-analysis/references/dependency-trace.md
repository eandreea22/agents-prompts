# impact-analysis reference: traceability chain

Read by `.github/skills/impact-analysis/SKILL.md` to build the chain. Finding who uses an artifact is in the "Reverse lookups" section of `shared/references/dependency-search.md`, and the edge types and statuses are in `shared/references/edge-types.md`; this file covers only the chain built from those results.

## Chain structure

```text
Requirement -> Documents -> Programs -> Copybooks -> DB2 / VSAM / datasets -> CICS / MQ interfaces -> JCL / PROC -> Tasks
```

- Each column is a kind of artifact.
- A row is one end-to-end trace of a single concern (for example "widen CUST-STATUS to 2 bytes").
- Columns that do not apply get `-`. Columns not yet determined get `Unknown`.

## Table

| Req | Document | Program | Copybook | Data (DB2/VSAM/dataset) | Interface (CICS/MQ) | JCL/PROC | Task | Label (confidence) | Evidence / gap |
|---|---|---|---|---|---|---|---|---|---|
| REQ-01 | CR-2026-089 section 2 | ZZBILL01 | ZZCUST01 | CUSTOMER.STATUS | - | Unknown | - | Confirmed | ZZCUST01 line 12; ZZBILL01 line 118 |

## Rules

- A link exists only when evidence exists.
- A link that cannot be confirmed is `Inference` with a score, or `Unknown`. Never `Confirmed` without a citation.
- Every gap (a link without evidence, or an artifact referenced but not in the workspace) raises a `Required next:` entry.
- Cite each column with the matching reference block from `shared/templates/finding-format.md`.

## Partial chains

A partial chain still has value. Mark unknown columns `Unknown` and list the missing links in `Required next:`.

## Splitting and combining rows

- **One row per concern.** If one artifact carries two concerns, use two rows.
- **One row per leaf.** A rule that reaches several programs or jobs gets one row per program or job.
- **Grouping.** When many rows share the same Req and Document, state the shared part once in prose and list the branches; only when the table becomes unreadable.

## Size

- In chat, show at most about 10 rows and state how many more exist.
- When documentation-generation writes the chain and it exceeds about 10 rows, it goes to `traceability.md` with a one-line pointer in `analysis-index.md`.
- In a project set the chain is append-only: earlier rows stay, new rows are added.

## Hard constraints

- Never fabricate a link.
- Never fill a column from a naming pattern alone; a similar name is at most `Inference` with a score.
