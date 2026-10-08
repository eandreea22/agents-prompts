# copybook-analysis — skill reference: layout rules

Rules for analyzing copybook layouts.

## Levels

- `01` — record definition. Can appear in `WORKING-STORAGE SECTION`, `LINKAGE SECTION`, `FILE SECTION` (as the record for an FD), or standalone in a copybook.
- `02`–`49` — subordinate groups and elementary items. Hierarchy is by level number (higher = subordinate).
- `66` — RENAMES. Alias over existing items.
- `77` — standalone, not part of a hierarchy. Must be in Working-Storage.
- `88` — condition name. Enumerated values; evaluated as `IF 88-name` tests the parent field.

## PIC and byte width

- `PIC X(n)` — n bytes, character.
- `PIC 9(n)` — n digits display; byte width equals n.
- `PIC S9(n) COMP` — binary; byte widths typically 2 (n≤4), 4 (5≤n≤9), 8 (10≤n≤18).
- `PIC S9(n) COMP-3` — packed decimal; byte width is `(n+1)/2` rounded up (sign nibble included).
- `PIC S9(n)V99 COMP-3` — packed with implied decimal; `V` is zero-width.
- `COMP` alignment matters on some platforms. Mismatched COMP boundaries cause runtime issues.

## REDEFINES

```cobol
01 WS-REC.
   05 WS-NAME       PIC X(30).
   05 FILLER        REDEFINES WS-NAME.
      10 WS-FIRST   PIC X(15).
      10 WS-LAST    PIC X(15).
```

- Overlay sizes must be equal. If they differ, the compiler rejects — but the agent should still flag mismatches in copies that may be out of sync.
- REDEFINES on OCCURS or RENAMES is restricted — note the restriction if present.
- Note which fields can be accessed by which name.

## OCCURS

```cobol
01 WS-TABLE.
   05 WS-ENTRY  OCCURS 100 TIMES.
      10 WS-KEY    PIC X(10).
      10 WS-VALUE  PIC X(20).
```

- Fixed-length table. 100 entries, each 30 bytes.
- With `DEPENDING ON WS-COUNT`, length is variable. The depending field must be set before use. **Flag if the depending field is not validated.**
- With `INDEXED BY idx`, `idx` is an internal index pointer. Common in SEARCH / SEARCH ALL.

## 88 condition names

```cobol
05 WS-STATUS         PIC X.
   88 WS-STATUS-OK      VALUE 'A'.
   88 WS-STATUS-INACT   VALUE 'I'.
   88 WS-STATUS-SUSP    VALUE 'S'.
```

- Record the enumerated values. These are the valid states.
- Programs test `IF WS-STATUS-OK`.
- A copybook change that adds a new 88 value is a feature; dropping one is a breaking change.

## Impact of a copybook change

- Any change to an 01-level layout affects every program using the copybook.
- Changes to field size, type, or position are **breaking**: dependents must be recompiled.
- Adding a new field at the end of a record is generally safe at the COBOL level but may still break downstream file consumers.
- A copybook that redefines or occurs changes storage interpretation — every dependent needs review.

## Cite as

Use the Copybook reference block:

```text
Copybook: <name>
Included by: <program> / <division or section> (COPY statement)
Field: <field and PIC>
Evidence: "<quoted statement>"
```

See also:
- `../SKILL.md`
- `dependent-tracking.md`
- `../../../shared/references/evidence-rules.md`
