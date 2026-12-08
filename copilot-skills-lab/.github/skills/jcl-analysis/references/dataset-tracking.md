# jcl-analysis reference: dataset tracking

Read by `.github/skills/jcl-analysis/SKILL.md` when mapping DD statements to datasets.

## DISP

`DISP=(status,normal-end,abnormal-end)`. Omitted DISP means `(NEW,DELETE,DELETE)`.

### Status

- **NEW**: created in this step; needs SPACE on DASD.
- **OLD**: exists; exclusive use.
- **SHR**: exists; shared use (normally read).
- **MOD**: append if it exists, else create.

### Normal end and abnormal end

- **KEEP**: keep the dataset; catalog status unchanged.
- **CATLG**: keep and catalog.
- **DELETE**: delete (and uncatalog).
- **PASS**: pass to a later step in the job (normal end only).
- **UNCATLG**: keep but remove the catalog entry.
- If the normal-end value is omitted, NEW defaults to DELETE and existing datasets to KEEP. If the abnormal-end value is omitted, it takes the normal-end value (PASS becomes DELETE for NEW, KEEP otherwise).

Common patterns:

- `DISP=(NEW,CATLG,DELETE)`: create, catalog on success, delete on abend.
- `DISP=SHR`: read a cataloged dataset.
- `DISP=(MOD,CATLG,CATLG)`: append; keep on either outcome.
- `DISP=(NEW,PASS)` with `DSN=&&TEMP`: temporary dataset for later steps.

## Read or write

Classify each DD as read, write, or read/write:

- `NEW` or `MOD`: write.
- `OLD`: read or write; `Unknown` until the program's OPEN mode (INPUT, OUTPUT, I-O, EXTEND) is known.
- `SHR`: normally read; a write under SHR is a finding.
- For a utility, use its known DDs (SORTIN read, SORTOUT write; SYSUT1 read, SYSUT2 write; IDCAMS from INFILE/OUTFILE).

## GDG generations

- **(+1)**: new generation; used with `DISP=(NEW,CATLG,...)`.
- **(0)**: current generation; **(-1)**, **(-2)**: older generations.
- Relative numbers are fixed for the whole job: `(+1)` read in a later step of the same job is the generation this job created, and `(0)` still refers to the generation that was current when the job started.
- Two `(+1)` and `(+2)` references in one job create two new generations.
- The GDG base (`DEFINE GDG`, usually IDCAMS) sets the LIMIT; when it is reached the oldest generation rolls off (SCRATCH or NOSCRATCH).

## Backward references and temporaries

- `DSN=*.STEPNAME.DDNAME` reuses the dataset of an earlier DD.
- `DSN=&&name` is a temporary dataset, deleted at job end unless passed and kept.

## Restart

- A step that writes `(+1)` with `CATLG` is not safely re-runnable without a cleanup step or a restart from an earlier step.
- `DISP=MOD` steps append again on re-run.
- An IEFBR14 step with `DISP=(MOD,DELETE,DELETE)` before a create step makes the create step re-runnable.

## Cross-job datasets

Other jobs that read or write a dataset are not visible from one job. Mark them `Unknown` and suggest impact-analysis.

## Common defects

- `DISP=OLD` on a dataset that only needs read: unnecessary exclusive lock.
- Write under `DISP=SHR`.
- GDG `(+1)` without a GDG base: allocation failure on first run.
- A step reads `(0)` expecting the generation written earlier in the same job (it needs `(+1)`).
- `DISP=(NEW,CATLG,CATLG)`: keeps partial output after an abend.

## Cite as

Use the JCL reference block in `.github/skills/jcl-analysis/references/jcl-rules.md`.
