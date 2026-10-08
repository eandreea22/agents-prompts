# Shared reference — evidence rules

Every claim produced by any skill carries one of three labels. The agent cites the source and, for non-Confirmed items, gives a 0–100 confidence score with a one-line justification.

Identical semantics to the production rules in `simple-agents/.github/copilot-instructions.md`. Lab-wide; referenced from every SKILL.md that writes output.

## Labels

### Confirmed

Directly evidenced in raw source read **during this run**. Cite the file, section, and (where visible) line.

- The evidence must be in the raw file, not in a comment, a specification, or a prior analysis.
- Cite via the reference block of the appropriate domain (COBOL / JCL / Copybook / DB2 / VSAM / CICS / MQ) — see `shared/templates/finding-format.md` for the reference block structure.
- A statement supported only by a converted Markdown copy is Confirmed for the Markdown. If fidelity against the original matters, add `Original not checked - To be confirmed`.

### Inference

Reasoned from evidence, not directly stated.

- Required when the conclusion is derived rather than quoted.
- Add a 0–100 confidence score: `Inference (72)`.
- Add a one-line justification: "based on the field layout and the single call site in ZZBILL01 / 2100-CALC."
- A statement supported only by code comments, specifications, other documents, earlier analyses, or a user statement is Inference **at most**. Name the source.

### Unknown

Not determinable from the available artifacts. Comes in two forms:

- `Unknown (not analyzed)` — the subject is out of scope for this run.
- `Unknown (assumed: ...)` — the agent is proceeding with a working assumption. The assumption must be stated.

Pair with the fixed phrase `To be confirmed` when the value is Unknown and the current analysis needs it.

## Confidence bands

| Score | Band |
|---|---|
| 0–20 | very low |
| 21–40 | low |
| 41–60 | medium |
| 61–80 | high |
| 81–100 | very high |

Use the band name in prose; use the numeric score in structured fields.

## Where labels appear

- Every row of the impact-classification table.
- Every row of the Sources (provenance) table.
- Every link in the traceability chain.
- Every finding (Findings block includes `Confidence: <label> (<score>) — <justification>`).
- The overall analysis in `analysis-index.md` has a single `Overall confidence: <label> (<score>) — <justification>`.

## Hard constraints

- The agent **does not** invent a label. Every claim is explicitly labeled.
- The agent **does not** promote an item from Inference to Confirmed without a new source citation.
- The agent **does not** downgrade a prior-run Confirmed item without stating why (typically: the cited source is no longer in the workspace or has changed).
- The agent **does not** hide uncertainty by picking a middle label. If the evidence doesn't support Confirmed, the item is Inference or Unknown.

See also:
- `shared/references/no-fabrication.md` — what the agent must never invent.
- `shared/templates/finding-format.md` — how to render findings.
- `shared/templates/required-next-format.md` — how to report missing items.
