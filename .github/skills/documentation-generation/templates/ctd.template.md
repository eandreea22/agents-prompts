# Template: CTD (technical design document)

Rendered by `documentation-generation` at `ctd.md` under the output root, when the index records `Set type: ctd`. Additional and conditional: written only for a CTD request, never part of the mandatory set.

The CTD renders evidence the read-only skills already established; it never produces new findings. Per-section evidence rules, the short-entry-vs-depth rules and the heading-language exception are in `.github/skills/documentation-generation/references/ctd-rules.md`.

Section headings follow the task language (heading sets below). Everything machine-read stays English: field keys, table headers, labels, status terms, `Required next:`, `To be confirmed`, `Not validated in the current environment.`, ID prefixes, `src:` / `md:` prefixes and `YYYY-MM-DD`.

Label every statement. Write `Unknown - To be confirmed` for a needed value that is not visible, and add the matching `Required next:` item. Omit any section with no evidence; never write an empty or "N/A" section.

## Shape (English headings)

```markdown
# CTD: <title>

- Language: en | fr
- Mode: full | partial (<reason>)
- Overall confidence: <label> (<0-100>) - <justification>
- Last updated: YYYY-MM-DD

## Summary

### Objective
<One short paragraph: what the development must achieve. Cited or labelled.>

### General description of the development
<What is built or changed, end to end, in clear language. Label each statement.>

## Design

### Scope and rules
<In scope and out of scope, one short paragraph each.>

| # | Rule | Type | Source | Label |
|---|---|---|---|---|
| 1 | <rule as cited> | business | <artifact> src:<n> | Confirmed |
| 2 | <rule as cited> | technical | <document> md:<n> | Inference (70) |
| 3 | <rule named with no source> | business | Unknown | Unknown - To be confirmed |

### Input and output files

#### <FILE or DD name>
- Direction: input | output | input/output
- Purpose: <one line>
- Role in the development: <one line>
- Record layout: `copybooks/<MEMBER>.md` | Unknown - To be confirmed
- Evidence: <JCL/program> src:<n>
- Label: Confirmed | Inference (<0-100>) | Unknown (not analyzed)

### Programs

#### <MEMBER>
- Purpose: <one line>
- Main responsibilities: <one or two lines>
- Changed by this development: <what changes> | No change
- Detail: `programs/<MEMBER>.md` <only when that page exists>
- Evidence: src:<n>
- Label: Confirmed | Inference (<0-100>) | Unknown (not analyzed)

### Copybooks

#### <MEMBER>
- Purpose: <one line>
- Used by: <programs, each with src:<n>>
- Changed by this development: <what changes> | No change
- Detail: `copybooks/<MEMBER>.md` <only when that page exists>
- Label: Confirmed | Inference (<0-100>) | Unknown (not analyzed)

### Jobs (JCL)

#### <JOB>
- Role: <one line>
- Position in the processing flow: <after <JOB/step>, before <JOB/step>>
- Changed by this development: <what changes> | No change
- Detail: `jobs/<JOB>.md` <only when that page exists>
- Evidence: src:<n>
- Label: Confirmed | Inference (<0-100>) | Unknown (not analyzed)

## Data

### Data structures and relevant elements
<Per record or table, only the elements this development touches: name, type,
 meaning, layout reference. Cite each.>

### SQL queries

#### <cursor or statement name>
- Purpose: <why the query exists>
- Logic: <what it selects, updates or deletes, and on which criteria, in words>
- Objects: <tables, views>
- Used by: <MEMBER> / <paragraph> src:<n>
- Label: Confirmed | Inference (<0-100>) | Unknown

### Data used by programs and jobs
| Artifact | Reads | Writes | Evidence | Label |
|---|---|---|---|---|
| <MEMBER> | <file / table> | <file / table> | src:<n> | Confirmed |

### Input and output data
<What enters the development and what leaves it, in reading order.>

### Transformations and dependencies
| # | Source element | Target element | Rule applied | Evidence | Label |
|---|---|---|---|---|---|
| 1 | <field / column> | <field / column> | <transformation in words> | src:<n> | Confirmed |

<Write this section so the data flow is followable without reading the code.>

## Open points
<Only when items with `Status: Open` exist. Mirrored from the open register
 (`06_open_questions.md`, or the index `## Required next` for a single-artifact
 set) in the format of `shared/templates/required-next-format.md`, Blocking
 first. Resolved items are never listed here; they live in
 `resolved-questions.md`. Omit the whole section when nothing is open.>

## Tests

### Approach
<The testing approach. Summarised from `tests/test-plan.md` when it exists;
 otherwise only as reported or evidenced.>

### Tests performed or planned
<Planned: the scenario counts and covered dependencies of `tests/test-plan.md`,
 citing it, `tests/test-cases.md` and `tests/test-data.md` for the detail.
 Performed: only results the user reported or evidence present in the workspace.
 With neither, the whole section is: `Not validated in the current environment.`
 plus a `Required next:` item asking for the test approach and results.>

## Reference documents
| Document | Type | Version marker | Used for | Label |
|---|---|---|---|---|
| <name> | document / specification / DDL / other | <marker> | <which section it supports> | Confirmed |

<One row per entry in the Sources provenance table that the CTD actually used.
 Rules: `.github/skills/documentation-generation/references/provenance.md`.>
```

Example values are synthetic and illustrate shape only.

## Heading sets

The left column is the fixed section order. Use one column throughout a document; never mix.

| # | English | French |
|---|---|---|
| 1 | Summary | Synthèse |
| 1.1 | Objective | Objectif |
| 1.2 | General description of the development | Description générale du développement |
| 2 | Design | Conception |
| 2.1 | Scope and rules | Périmètre et règles |
| 2.2 | Input and output files | Fichiers en entrée et en sortie |
| 2.3 | Programs | Programmes |
| 2.4 | Copybooks | Copybooks |
| 2.5 | Jobs (JCL) | Jobs (JCL) |
| 3 | Data | Données |
| 3.1 | Data structures and relevant elements | Structures et éléments de données |
| 3.2 | SQL queries | Requêtes SQL |
| 3.3 | Data used by programs and jobs | Données utilisées par les programmes et les jobs |
| 3.4 | Input and output data | Données en entrée et en sortie |
| 3.5 | Transformations and dependencies | Transformations et dépendances |
| 4 | Open points | Points ouverts |
| 5 | Tests | Tests |
| 6 | Reference documents | Documents de référence |

Artifact names (`<MEMBER>`, `<JOB>`, file and DD names) are never translated.

## Short entry

Every program, copybook, job and file in scope gets a short entry: 2 to 5 lines - what it is, its role in this development, what changes, and a label. Depth is produced only for an artifact the user names; rules in `ctd-rules.md`.

## Rules

- One `ctd.md` per output root. Register it in `analysis-index.md` under Files; the index records `Set type: ctd`.
- Sections keep the order above. Omit `## Open points` when nothing is open; omit any other section that has no evidence.
- Never invent a rule, query, dataset, return code or test result. An unsourced rule is `Unknown - To be confirmed`.
- Write paths as backticked text relative to the output root; no Markdown links.

See also:
- `.github/skills/documentation-generation/references/ctd-rules.md`
- `.github/skills/documentation-generation/references/output-structure.md`
- `.github/skills/documentation-generation/references/provenance.md`
- `shared/references/language.md`
- `shared/templates/required-next-format.md`
