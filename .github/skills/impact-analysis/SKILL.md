---
name: impact-analysis
description: "Use when the user describes a proposed change or asks who uses or what is affected by an artifact: callers of a program, programs including a copybook, jobs running a program, readers/writers of a dataset, DB2 table or MQ queue. Classifies each artifact direct, indirect or potential and builds the traceability chain. Owns live reverse lookups for one question. Read-only; answers in chat. Do not use to explain one program, copybook or job (use cobol-analysis, copybook-analysis, jcl-analysis), for a hop-by-hop dependency graph or a dependency map of many members (use trace-dependencies) or to write files (use documentation-generation), or for which tests to run and how to prepare their data (use test-planning)."
---

# Skill: impact-analysis

## Purpose

Find who uses an artifact (reverse lookups) and classify each affected artifact `direct`, `indirect`, or `potential` for a proposed change, with a reason and a label; build the traceability chain.
Read-only: answers in chat and writes no files.
Owns live reverse lookups for one question, searched in the workspace; other content skills only follow forward edges, and extracting, storing and inverting edges across many members belongs to `trace-dependencies`. May use a stored reverse index as a candidate list, Inference until checked against source. Does not explain one artifact in depth and does not propose code changes.

## Inputs

Read `shared/references/workspace-inputs.md` for where sources live, how to type a member by content, and how to report search coverage.

## Steps

1. **Interpret the request.** Restate the change (or the "who uses X" question) in one or two sentences. Record ambiguity and risk.
2. **Identify entry artifacts.** Programs, copybooks, jobs, datasets, DB2 tables, or MQ queues named in the request or in documents. Not found in the workspace: name them in `Required next:`.
3. **Run reverse lookups.** Read the "Reverse lookups" section of `shared/references/dependency-search.md` and apply it to each entry artifact: callers, including programs, jobs running a program, readers and writers of a dataset, table, or queue. Record search coverage.
4. **Check usage.** For each user found, search its source for the changed fields, paragraphs, or records. Go one level deep; expand further only when the request needs it.
5. **Classify.** Read `.github/skills/impact-analysis/references/impact-classes.md` and give each artifact exactly one class, a one-line reason, and a label.
6. **Build the chain.** Read `.github/skills/impact-analysis/references/dependency-trace.md`; one row per concern, gaps marked `Unknown`.
7. **Record findings.** Use `shared/templates/finding-format.md` for significant impacts (usually `direct`).
8. **Collect missing items.** Every `potential` artifact and every chain gap raises a `Required next:` entry (`shared/templates/required-next-format.md`).

## Stop and ask points

- The change cannot be interpreted at all: ask one clarifying question.
- Several entry artifacts or chains could match: list them and ask which one.
- Reverse lookups return more users than can be checked in one answer: report the count and ask which subset to check first.

## Output

Answer in chat, in this order:

1. Change summary (one or two sentences) and entry artifacts.
2. Search coverage: what was searched, what could not be searched (`Unknown`).
3. Impact table: artifact, type, class, reason, label (confidence).
4. Traceability chain (short form; rows with gaps marked `Unknown`).
5. Findings (finding format).
6. `Required next:` (minimum format when no files are written).
7. Last line: `Suggested next: <skill> - <reason>`. Typical choices: `cobol-analysis` to review a `direct` program, `jcl-analysis` for an affected job, `documentation-generation` to write `impact.md` and `traceability.md`.

## References

Read on demand:

- `.github/skills/impact-analysis/references/impact-classes.md`: direct, indirect, potential.
- `.github/skills/impact-analysis/references/dependency-trace.md`: traceability chain and gaps.
- `.github/skills/impact-analysis/examples/example-01-change-request.md`: worked example.
- `shared/references/dependency-search.md`: "Reverse lookups" section.
- `shared/references/edge-types.md`: the edge types and statuses its rows carry.
- `shared/references/workspace-inputs.md`
- `shared/references/evidence-rules.md`
- `shared/references/no-fabrication.md`
- `shared/templates/finding-format.md`
- `shared/templates/required-next-format.md`

## Hard constraints

- Read-only: never create, edit, or save files.
- Every artifact in the impact table has one class, a reason, and a label.
- Never invent users, callers, or datasets; the workspace is a partial view, so "no user found" is `Unknown` for the unsearched part, never "none".
- No vague "could be affected": use `potential` with a specific reason and a `Required next:` entry.
- Do not run the next skill; suggest it.
