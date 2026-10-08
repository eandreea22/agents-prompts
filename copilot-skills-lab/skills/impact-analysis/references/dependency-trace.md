# impact-analysis — skill reference: dependency trace

How to build the traceability chain and handle gaps.

## Chain structure

```
Requirement -> Documents -> Programs -> Copybooks -> DB2 / VSAM / datasets -> CICS / MQ interfaces -> JCL / PROC -> Tasks
```

- Each column is a kind of artifact.
- A row is one end-to-end trace of a single concern (e.g., "add STATUS field length 2").
- Columns that don't apply get `-`. Columns not yet determined get `Unknown`.

## Table

| Req | Document | Program | Copybook | Data (DB2/VSAM/dataset) | Interface (CICS/MQ) | JCL/PROC | Task | Label (confidence) | Evidence / gap |
|---|---|---|---|---|---|---|---|---|---|
| REQ-01 | BR-002 §2 | ZZBILL01 | ZZCUST01 | DB2.CUSTOMER.STATUS | - | ZZBILJOB | TSK-02 | Confirmed | ZZCUST01 src:12; ZZBILL01 src:118 |

## Rules

- A link is created only when evidence exists.
- A link that cannot be confirmed is marked `Inference` with a score, or `Unknown`. Never `Confirmed` without a citation.
- Every gap (a link without evidence; an artifact referenced but not retrieved) raises an entry in `Required next:` with Category, Reason, Retrieve, Owner.

## Partial chains

If some columns are known and others are not, the chain still has value as a partial trace. Mark unknown columns `Unknown`. Add the missing links to `Required next:`.

## When to split or combine rows

- **One row per concern.** If a single artifact carries two separate concerns (e.g., ZZBILL01 handles billing and reporting), produce two rows.
- **Multiple artifacts per concern.** A single business rule may reach five programs and three jobs; use multiple rows, one per leaf.
- **Grouping.** When ten rows share the same Req and Document, consider promoting the shared cell to a prose paragraph and listing the branches as a bullet list — only when the table becomes unreadable.

## Overflow

- If the traceability chain has more than ~10 rows, extract to `traceability.md` under the output root instead of embedding in `analysis-index.md`. Keep a one-line summary in the index pointing to the extracted file.

## Hard constraints

- Never fabricate a link.
- Every column cited uses the appropriate reference block from `../../../shared/templates/finding-format.md`.
- The chain is append-only in a project set. Earlier rows stay; new rows get added.

See also:
- `impact-classes.md`
- `../templates/impact.template.md`
- `../../../shared/references/evidence-rules.md`
- `../../../shared/templates/required-next-format.md`
