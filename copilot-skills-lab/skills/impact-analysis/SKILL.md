---
name: impact-analysis
description: Classify artifacts as direct, indirect, or potential impact for a proposed change; build the traceability chain; assess the regression radius. Cross-cutting skill called by cobol-analysis, jcl-analysis, and the /impact-analysis prompt.
triggers: a change-request description, a proposed source modification, a question of the form "what else is affected if …"
---

# Skill: impact-analysis

## Purpose

Given a proposed change (described by the user or produced by another skill), classify every affected artifact as `direct`, `indirect`, or `potential` impact, with a reason and an evidence label. Build the end-to-end traceability chain (Requirement → Documents → Programs → Copybooks → Data → Interfaces → JCL/PROC → Tasks). Identify gaps where evidence is missing.

Does not analyze programs or JCL in depth — that is the domain of `cobol-analysis` and `jcl-analysis`. Does not propose code changes — that is the subject of implementation planning in a project set, which is a separate concern.

## Trigger conditions

Activate when any of these is true:
- The prompt names this skill as entry (`/impact-analysis`).
- The user's request includes a change description and asks for an impact assessment.
- A parent skill (cobol-analysis after documenting a program; copybook-analysis after documenting a copybook change) requests impact classification before writing output.

## Execution steps

1. **Interpret the change.** Restate the business or technical objective in one or two sentences. Record ambiguity, inconsistency, and risk.
2. **Identify entry artifacts.** The programs, jobs, copybooks, or datasets named in the request or in prior analysis.
3. **Load `references/impact-classes.md`** for classification rules.
4. **Load `references/dependency-trace.md`** for the chain structure and gap handling.
5. **Discover dependencies one level deep.** For each entry artifact, list direct dependencies (called programs, included copybooks, invoked PROCs, accessed data stores, invoked interfaces). Do not expand transitively unless the current task warrants it.
6. **Classify each artifact.** Apply the rules in `references/impact-classes.md`. Record reason and label.
7. **Build the traceability chain.** One row per link. Mark gaps as Unknown. Load `references/dependency-trace.md` for the template.
8. **Record findings.** Significant impacts (particularly `direct`) deserve the five-field finding format.
9. **Collect missing items** for `Required next:`. Classify Blocking (prevents a Confirmed or Inference conclusion) or Non-blocking.
10. **Return the classification + chain to the parent skill** (or to `documentation-generation` if this is the terminal skill).

## Human checkpoints

- If the change description is ambiguous and cannot be interpreted at all, ask one clarifying question.
- If multiple candidate traceability chains could apply, list them and ask the user to disambiguate.

## References

- `references/impact-classes.md` — definitions of direct / indirect / potential and the rules for assigning each.
- `references/dependency-trace.md` — the chain structure, gap handling, and when to add Required next entries.
- `../../shared/references/evidence-rules.md`
- `../../shared/references/no-fabrication.md`
- `../../shared/templates/finding-format.md`
- `../../shared/templates/required-next-format.md`

## Templates

- `templates/impact.template.md` — the impact-classification table structure. Also usable as a stand-alone `impact.md` when the index section would exceed ~80 lines.

## Examples

- `examples/example-01-change-request.md`

## Hard constraints

- Every artifact in the impact table is labeled.
- No invented dependents; the workspace is a partial view.
- No speculative "could be affected if …" without a specific scenario; use the `potential` class with a reason instead.
- When evidence is insufficient to classify, use `Inference` with a confidence score and justification.
