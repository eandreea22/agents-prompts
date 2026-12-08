# impact-analysis reference: impact classes

Read by `.github/skills/impact-analysis/SKILL.md`. Three impact classes. Every artifact considered gets exactly one, with a reason and an evidence label.

## direct

The artifact must be modified or its behavior changes as a direct consequence of the proposed change.

**Examples:**
- The program whose source carries the business logic that is changing.
- A copybook whose fields are being resized, added, or removed.
- A DB2 table whose column is being added, resized, or dropped.
- A JCL step whose program is being replaced or whose dataset is being renamed.

**Rule:** if the change *touches the artifact itself* (edits its source, redefines its schema, replaces its invocation), it is `direct`.

## indirect

The artifact's behavior may change because a `direct` dependency changed, but the artifact itself does not need source modification.

**Examples:**
- A program that includes a copybook whose layout changed but whose own code does not reference the changed fields. Needs recompile (because the copybook changed), not source change.
- A job that invokes a program whose logic changed but the invocation interface is unchanged. The job's output might differ even though the JCL is identical.
- A downstream dataset consumer that reads a file whose producer changed format non-breakingly.

**Rule:** affected via a dependency, but no source edit required for this artifact. Typically still requires rebuild and retest.

## potential

The artifact may be affected but the agent cannot determine from the available workspace whether it is.

**Examples:**
- A program named as a user of the changed copybook (for example in a document) whose source is not in the workspace; the agent cannot confirm whether it uses the changed fields.
- A downstream job that reads a dataset whose format might change; the job's own JCL is in the workspace but the program it invokes is not.
- A caller that invokes the changed program dynamically with a variable target the agent cannot resolve.

**Rule:** real uncertainty. The agent cannot promote to `direct` or `indirect` without more evidence. Add a `Required next:` entry (often Blocking in a project set, Non-blocking otherwise) to request the missing artifact so the class can be refined later.

## Labels per class

Every impact entry is labeled per the shared evidence rules:
- `Confirmed`: the classification is directly evidenced by sources read.
- `Inference`: the classification is reasoned from evidence; add a 0-100 confidence score.
- `Unknown`: insufficient information to classify. Pair with `To be confirmed`.

## Reason

Every impact entry has a one-line reason:
- `direct — ZZCUST01's STATUS field widened from X to XX; this program MOVEs it to WS-STATUS-OUT at src:118`
- `indirect — includes ZZCUST01; does not reference STATUS field directly; recompile required`
- `potential — not in workspace; may reference the changed STATUS field; retrieve for confirmation`

## Reclassification

When more evidence arrives (missing source downloaded, a prior analysis reused, a user confirmed to reference a specific field), reclassify in the next run and state the old and new class with the reason.

## Reporting

In chat: one table row per artifact (artifact, type, class, reason, label). When the user asks to write `impact.md`, documentation-generation owns the file template.
