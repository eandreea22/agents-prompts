---
name: trace-dependencies
description: "Use when the user wants the full dependency graph of one artifact, hop by hop (what a job, program or copybook ultimately uses), or a dependency map of many members at once: the type, a one to three line brief and the forward edges of each member of a library or application, or the reverse index and job-to-job links built from stored edges. Read-only; answers in chat with rows the writer renders. Do not use to explain one program, copybook or job in depth (use cobol-analysis, copybook-analysis, jcl-analysis), to classify the impact of a change or answer a live 'who uses X' question (use impact-analysis), to write files (use documentation-generation), or to organise documents (use knowledge-consolidation)."
---

# Skill: trace-dependencies

## Purpose

Own extracting, storing and inverting dependency edges. Two modes: **interactive** (the transitive forward graph of one artifact, answered in chat) and **batch** (for N members, the confirmed type, a brief and the forward edge rows in a fixed shape, plus building the reverse index from stored rows).
Read-only: answers in chat and writes no files. The retro set is written by `documentation-generation`.

## Inputs

- Follow `shared/references/workspace-inputs.md` (raw source first, type by content, search coverage).
- Interactive: one artifact named by the user and a depth (default 3 hops).
- Batch: a list of members, or a batch file name from the retro `progress.md`, and the stored `inventory.md` rows. Never read a member that is not in the list.

## Steps

1. **Pick the mode.** One artifact and a hop count: interactive. A member list, an inventory pass or "build the reverse index": batch. Unclear: ask.
2. Read `shared/references/edge-types.md` for the edge types, statuses and row shape.
3. **Interactive.** Read the artifact in full, extract its forward edges, then follow each Resolved member edge one hop at a time up to the depth asked. Stop a branch at Unresolved, System or Dynamic-unknown. Cite the file and `src:<n>` for each edge. Do not read a dependency in full only to list it.
4. **Batch.** Read `.github/skills/trace-dependencies/references/batch-extraction.md`, and `.github/skills/trace-dependencies/references/jcl-symbolics-utilities.md` for any JCL or PROC member. Read each member once and return one block per member in the batch row shape. Read it by its own line numbers.
5. **Reverse index and links.** When asked to invert stored edges, read `.github/skills/trace-dependencies/references/graph-assembly.md`. Invert from the stored rows only; do not search the workspace per member.
6. Mark each edge `Confirmed` only when the statement was read; derived edges are `Inference`.
7. Name every missing member as a `Required next:` item; do not request System members.

## Stop and ask points

- The artifact is not in the workspace, or several members match: list them and ask.
- A batch member is of an unknown type: report it as `Unknown - To be confirmed` and ask; do not guess.
- A batch would exceed the size limits of `batch-extraction.md`: return what fits and say what is left.

## Output

Answer in chat, in this order:

1. Mode, subject, depth or batch id, and the search coverage.
2. Interactive: the hop-by-hop graph as a table, then counts per status. Batch: one block per member with type, brief and edge rows, then counts.
3. Unresolved, Dynamic-unknown and conflicting-copy items, each once.
4. `Required next:` per `shared/templates/required-next-format.md`, Blocking first.
5. Last line: `Suggested next: <skill> - <reason>`; for a batch, `documentation-generation - write the batch files`.

## References

Read on demand:

- `.github/skills/trace-dependencies/references/batch-extraction.md` - batch rows, sizes, duplicates, batch-only edges.
- `.github/skills/trace-dependencies/references/jcl-symbolics-utilities.md` - DD rows, symbolics, GDG, utilities, PROC expansion.
- `.github/skills/trace-dependencies/references/graph-assembly.md` - reverse index, job-to-job links, flows, documents.
- `.github/skills/trace-dependencies/examples/example-01-batch.md` - worked batch block.
- `shared/references/edge-types.md`, `shared/references/dependency-search.md`
- `shared/references/evidence-rules.md`, `shared/references/no-fabrication.md`, `shared/references/workspace-inputs.md`
- `shared/templates/required-next-format.md`

## Hard constraints

- Read-only: never create, edit or save files.
- Never resolve a dynamic target, symbolic or variable name without a visible value; write `Unknown - To be confirmed`.
- Never invent a member, a dataset, an edge or a line. Every edge cites the line it was read at.
- Batch mode never emits JCL rule proposal blocks, and never applies company JCL rules: on hundreds of members they would flood the answer.
- A document creates no inventory row and no edge; `DOC-MENTIONS` is derived and always Inference.
- Do not run the next skill; suggest it.
