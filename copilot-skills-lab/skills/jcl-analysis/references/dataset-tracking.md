# jcl-analysis — skill reference: dataset tracking

Rules for tracking datasets across steps, DISP semantics, and GDG lifecycle.

## DISP tuple

`DISP=(status, normal-end, abnormal-end)` — three positional values.

### Status (position 1)

- **NEW** — dataset is being created in this step. Must have SPACE unless referring back to a prior step's temporary dataset.
- **OLD** — dataset exists; this step gets exclusive access.
- **SHR** — dataset exists; shared read access.
- **MOD** — dataset exists; append or create-if-missing.

### Normal end (position 2) and abnormal end (position 3)

- **KEEP** — dataset remains uncataloged.
- **CATLG** — dataset remains, cataloged.
- **DELETE** — dataset is deleted.
- **PASS** — dataset is passed to a subsequent step (only valid at normal end).
- **UNCATLG** — remove the catalog entry.

Common patterns:
- `DISP=(NEW,CATLG,DELETE)` — create new, catalog on success, delete on abend.
- `DISP=(SHR,KEEP,KEEP)` — share, don't change.
- `DISP=(MOD,CATLG,CATLG)` — append; keep on either outcome.
- `DISP=(OLD,PASS,DELETE)` — temporary dataset passed to next step.

## GDG lifecycle

- **Base** — the GDG definition (`DEFINE GDG`); limits generations and defines rolling behavior.
- **(+1)** — next new generation. Only valid with `DISP=NEW`.
- **(0)** — current generation.
- **(-1)**, **(-2)**, … — prior generations.

### GDG rules

- A job writing `(+1)` and then reading `(+1)` within the same job reads the same new generation (not a different one). Reads of other generations use their own offsets.
- Multiple steps writing `(+1)` in sequence create multiple new generations within the job's commit.
- GDG limit reached → oldest is uncataloged (and optionally deleted depending on base definition).

## Dataset reuse across steps

- `DISP=(…,PASS)` passes a dataset to subsequent steps using DD name `//DDNAME DD DSN=*.STEPNAME.DDNAME`.
- Backward reference: `//DDNAME DD DSN=*.STEPNAME.DDNAME,DISP=(OLD,PASS)` reuses a prior-step DD by its temporary name.

## Dataset discovery

For each DSN in the job:
- Record the HLQ (first qualifier). Common conventions: `HLQ.PROD.*`, `HLQ.TEST.*`, `HLQ.DEV.*`.
- Note whether the dataset is referenced by multiple jobs (cross-job dependency). Partial workspace — state the limitation.

## Common defects

- **Missing DISP** — defaults are version-dependent and usually not what you want.
- **DISP=OLD on a shared read** — unintended lock.
- **DISP=SHR on a write** — allowed in some cases; usually a bug.
- **GDG `(+1)` without catalog setup** — the first run fails.
- **GDG `(0)` read in a step that writes `(+1)`** — may or may not read the just-written generation depending on when the catalog is updated.

## Cite as

Use the JCL reference block from `jcl-rules.md`.

See also:
- `jcl-rules.md`
- `condition-handling.md`
- `../../../shared/references/evidence-rules.md`
