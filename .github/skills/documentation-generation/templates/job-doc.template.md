# Template: per-job documentation

Rendered by `documentation-generation` at `jobs/<JOB>.md` under the output root, from `jcl-analysis` evidence. One job per file.

Label every statement; write `Unknown - To be confirmed` for anything not visible in the source. Use the reference blocks from `shared/templates/finding-format.md`.

```markdown
# <JOB>

## Purpose
<One paragraph. What the job does end-to-end.>

## Role in the analyzed scope
<Why this job is relevant to the current analysis.>

## Job-level parameters
<REGION, TIME, NOTIFY, TYPRUN, etc. From the JOB card.>

## Steps
| # | Step | Program / PROC | PARM | Condition | Purpose |
|---|---|---|---|---|---|
| 1 | <step> | <PGM= or PROC; for IKJEFT01 the RUN PROGRAM target> | <PARM or -> | <COND / IF> | <purpose> |

## DD statements per step
### <STEP>
| DD | DSN | DISP | Purpose |
|---|---|---|---|

## Dependencies
| From | Edge | To | Evidence | Status | Label |
|---|---|---|---|---|---|
| <JOB.STEP> | <EXEC PGM / EXEC PROC / RUN PROGRAM / INCLUDE / DSN read / DSN write> | <target> | src:<n> | <Resolved / Unresolved / System / Dynamic-unknown> | <Confirmed / Inference (0-100) / Unknown> |

## Datasets
<One row per unique DSN referenced by the job, with DISP and GDG lifecycle.>

## Condition handling
<Control flow between steps; abend handling.>

## Restart implications
<Which steps are rerunnable; which need a special restart procedure.>

## Observations and risks
<Significant findings in the five-field format.>

## Missing dependencies
<PROCs, programs, INCLUDE members or control cards not in the workspace.
 Mirror in Required next.>

## Evidence
<Reference blocks for the JCL source.>

## Confidence
<Label + score + justification.>

## Review areas
<Items the agent could not establish from the current workspace.>
```

## Rules

- One job per file. A PROC documented on its own uses `jobs/<PROC>.proc.md`, created only if the PROC was read in full and the task calls for it.
- `## Dependencies`: one row per edge; statuses per `shared/references/dependency-search.md`. `Resolved` = target found in the workspace; `Unresolved` = named but not found (also in Required next); `System` = IBM or vendor utility; `Dynamic-unknown` = target not determinable from source.
- Register in `analysis-index.md` under Files.
- Write paths as backticked text relative to the output root; no Markdown links.

See also:
- `.github/skills/jcl-analysis/references/jcl-rules.md`
- `.github/skills/jcl-analysis/references/dataset-tracking.md`
- `.github/skills/jcl-analysis/references/condition-handling.md`
- `shared/references/dependency-search.md`
- `shared/templates/finding-format.md`
