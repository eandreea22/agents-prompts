# documentation-generation - reference: CTD rules

Per-section evidence and label rules for `ctd.md`, the technical design document written when the index records `Set type: ctd`. Shape: `.github/skills/documentation-generation/templates/ctd.template.md`. Applies only after the Step 0 write guard in `.github/skills/documentation-generation/SKILL.md` has passed.

The CTD produces no new findings. Content comes from the read-only skills (`cobol-analysis`, `copybook-analysis`, `jcl-analysis`, `impact-analysis`, `test-planning`); the writer renders what they established, as it does for every other set type.

## General requirements

- Clear for technical and non-technical readers. Explain purpose and business logic, not only what the code does.
- Enough technical detail for a developer to implement the change.
- No unnecessary length or repetition; consistent and navigable.
- Never invent. Information that is not available is named explicitly, per `shared/references/no-fabrication.md`.
- Every section renders only from labelled evidence. A section with no evidence is omitted - never an empty or "N/A" section.
- A needed value that is not visible is `To be confirmed` plus a `Required next:` row, per `shared/templates/required-next-format.md`.
- Narrative prose follows the task language recorded as `Language:`; see `shared/references/language.md`.

## Heading language - narrow exception

**CTD section headings follow the task language.** This is the single exception to "section headings stay English", and it is scoped to `ctd.md` only.

Why it is safe here: the CTD is a deliverable for colleagues, not a working file. Nothing in this repository and nothing in a later run anchors to, greps or matches on its headings, and the house structure the document must match names its sections in French.

Still English inside a French CTD, without exception: the labels (`Confirmed`, `Inference`, `Unknown`) and their bands, `Required next:`, `Suggested next:`, `To be confirmed`, `Not validated in the current environment.`, the status terms (`Implemented`, `Reviewed`, `Compiled`, `Tested`, `Production validated`), the impact classes, `Set type:`, `Mode:`, `Phase:`, `Language:`, `Writes files:`, ID prefixes (`REQ-`, `Q-`, `TSK-`, `ANO-`), the `YYYY-MM-DD` date format, table headers, field names and keys, reference-block keys, the `src:` and `md:` citation prefixes, and file and folder names. Translating any of these breaks detection and cross-run comparison.

This exception grants nothing beyond CTD headings. Every other output file keeps English headings.

## Per-section rules

### 1. Summary

- Objective: one short paragraph, from the request and from cited sources. A stated objective with no source is `Inference` with a score.
- General description: what is built or changed, end to end. Each statement labelled.

### 2. Design

- **Scope and rules.** Rules are only ever cited, never derived from what the code "seems to do" - `shared/references/no-fabrication.md` bars inventing business rules. Each row names its source (artifact plus `src:<n>`, document plus `md:<n>`, or an explicit user statement, which is `Inference` until confirmed). A rule with no cited source is `Unknown - To be confirmed` plus a `Required next:` item. Out of scope is stated as plainly as in scope.
- **Input and output files.** One short entry per file in scope: name, direction, purpose, role in the development, record-layout reference if known, label. Name `copybooks/<MEMBER>.md` when that page exists; otherwise `Unknown - To be confirmed`.
- **Programs.** One short entry per program used or modified: purpose, main responsibilities, what this development changes in it, label. `No change` is a valid value and is said explicitly.
- **Copybooks.** One short entry per copybook used or modified: purpose, what uses it, what changes. `Used by` is rendered only from `impact-analysis` evidence; without it the field is `Unknown - To be confirmed`.
- **Jobs (JCL).** One short entry per job involved: role, where it sits in the processing flow, what changes, label. Flow position is Confirmed only where the sequence was read; an assumed order is `Inference` with a score.

### 3. Data

Renders data structures and relevant elements, SQL queries with their purpose and logic, data used by programs and jobs, input and output data, and relevant transformations and dependencies.

- Written so the data flow is followable without reading the code.
- Every statement cited or labelled. A transformation row with no visible rule is `Unknown - To be confirmed`.
- A query whose object name lives in a variable cites the variable and records the resolved name as `Unknown - To be confirmed`, per `.github/skills/documentation-generation/references/provenance.md`.
- Layout detail is not duplicated here: cite `copybooks/<MEMBER>.md` and keep only the elements this development touches.

### 4. Open points

- Included only when items with `Status: Open` exist. Drawn from the open register: `06_open_questions.md` in a project set, otherwise the index `## Required next` section.
- Rendered in the format of `shared/templates/required-next-format.md`, Blocking before Non-blocking.
- Resolved and Obsolete items are never listed: they live in `resolved-questions.md`.
- Omit the whole section when nothing is open. That is the normal state of a final CTD; open points belong to drafts.

### 5. Tests

- **When `tests/test-plan.md` exists under the output root, this section summarises it.** Approach: the components to test and why, in a few lines. Tests planned: the scenario count by type (positive, negative) and by condition (normal, boundary, exceptional), the dependencies the scenarios cover, and what the plan puts out of scope. Then cite the detail instead of repeating it: `tests/test-plan.md`, `tests/test-cases.md`, `tests/test-data.md`, and `tests/io-validation.md` when it exists. Backticked paths, no Markdown links.
- A plan is a plan. Summarising it never states or implies that a test was prepared, run, passed or failed, and the empty `Actual result` and `Status` fields of `tests/test-cases.md` are never carried into the CTD as values.
- **Results** render only as the user reported them, or as test evidence present in the workspace, whether or not a plan exists.
- **With no plan and no reported results**, the section is `Not validated in the current environment.` plus a `Required next:` item asking for the test approach and results.
- Never state a result that was not reported. `Implemented`, `Reviewed`, `Compiled`, `Tested` and `Production validated` keep their distinct meanings and are never substituted for one another.
- The plan itself is derived by `test-planning`, not here: the CTD renders what that skill established, as it does for every other section.

### 6. Reference documents

- One row per entry in the Sources provenance table that the CTD actually used: name, type, version marker, which section it supports, label.
- A document that was referenced but not read is listed with `Unknown` and a `Required next:` item if it matters.
- Table rules: `.github/skills/documentation-generation/references/provenance.md`.

## Short entry by default

- A short entry is 2 to 5 lines: what the artifact is, its role in this development, what changes, and a label. Enough to orient a reader.
- Every program, copybook, job and file in scope gets one. A full subsection is produced only on an explicit request for depth on a named artifact.
- An artifact that was only referenced, never read in full, gets a short entry marked `Unknown (not analyzed)` for everything not established, plus a `Required next:` item if it matters. The "analyzed in depth" rules in `.github/skills/documentation-generation/references/output-structure.md` still decide whether a per-artifact page exists.

## Depth on request

- Trigger: the user explicitly asks for depth on a named artifact ("in depth", "detailed", "full analysis of X").
- Response: either expand that one subsection, or point to the existing per-artifact page (`programs/<MEMBER>.md`, `copybooks/<MEMBER>.md`, `jobs/<JOB>.md`) when one exists.
- Depth is per artifact, never for the whole document at once. An unnamed request for "more detail everywhere" is answered by asking which artifacts.
- Expanding a subsection needs evidence. If the artifact was not read in full, re-run the matching read-only skill first; never fill depth from inference.

## Plain language on request

- The CTD is written in clear language throughout. An extended explanation for non-technical readers is added only when the user asks.
- On request: add one short plain-language paragraph to the requested section, or to Summary and Data when the request is general.
- Do not add it unasked. The standing rule in `.github/copilot-instructions.md` not to explain standard mainframe concepts "unless asked" already covers this; nothing there needs to change.

See also:
- `.github/skills/documentation-generation/templates/ctd.template.md`
- `.github/skills/documentation-generation/references/output-structure.md`
- `.github/skills/documentation-generation/references/provenance.md`
- `shared/references/evidence-rules.md`
- `shared/references/no-fabrication.md`
- `shared/references/language.md`
- `shared/templates/required-next-format.md`
