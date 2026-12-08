# copybook-analysis - reference: layout rules

Rules for analyzing one copybook or DCLGEN layout.

## Levels

- `01` - record definition. Can appear in Working-Storage, Linkage, File Section (as the FD record), or standalone in a copybook.
- `02`-`49` - subordinate groups and elementary items. Hierarchy is by level number (higher = subordinate).
- `66` - RENAMES. Alias over existing items.
- `77` - standalone item, not part of a hierarchy.
- `88` - condition name. Enumerated values; `IF 88-name` tests the parent field.

## PIC and byte width

- `PIC X(n)` - n bytes, character.
- `PIC 9(n)` - n digits display; byte width equals n (a separate sign adds 1 with `SIGN SEPARATE`).
- `PIC S9(n) COMP` / `BINARY` / `COMP-4` - binary; 2 bytes (n 1-4), 4 bytes (n 5-9), 8 bytes (n 10-18).
- `PIC S9(n) COMP-3` - packed decimal; byte width is `(n+1)/2` rounded up (sign nibble included).
- `V` (implied decimal point) is zero-width: `PIC S9(9)V99 COMP-3` has 11 digits, so 6 bytes.
- `SYNC` / `SYNCHRONIZED` on COMP items can add slack bytes; mark offsets after it `Inference` unless alignment is confirmed.

## Offsets and totals

- Offset of a field = sum of the byte widths of everything before it in the record (start at 1 or 0; state which).
- A group's size = sum of its children; `OCCURS n` multiplies the entry size by n.
- If any size cannot be derived (unresolved nested COPY, `OCCURS DEPENDING ON`, `SYNC`), give the total as `To be confirmed` or as a maximum with a label.

## REDEFINES

```cobol
01 WS-REC.
   05 WS-NAME       PIC X(30).
   05 FILLER        REDEFINES WS-NAME.
      10 WS-FIRST   PIC X(15).
      10 WS-LAST    PIC X(15).
```

- A REDEFINES does not add bytes. Note the overlaid field and each alternative layout.
- Flag an overlay whose size differs from the redefined item; it may signal copies out of sync.
- Note which fields can be accessed by which name.

## OCCURS

```cobol
01 WS-TABLE.
   05 WS-ENTRY  OCCURS 100 TIMES.
      10 WS-KEY    PIC X(10).
      10 WS-VALUE  PIC X(20).
```

- Fixed-length table: 100 entries of 30 bytes = 3000 bytes.
- With `DEPENDING ON WS-COUNT`, length is variable. Note the depending field and the minimum and maximum occurrences.
- With `INDEXED BY idx`, `idx` is an index used by `SEARCH` / `SEARCH ALL`; it takes no bytes in the record.

## 88 condition names

```cobol
05 WS-STATUS         PIC X.
   88 WS-STATUS-OK      VALUE 'A'.
   88 WS-STATUS-INACT   VALUE 'I'.
```

- Record every enumerated value; these are the valid states the layout defines.
- Do not infer business meaning beyond the names and values without evidence.

## DCLGEN

- `EXEC SQL DECLARE <table> TABLE ( ... ) END-EXEC` lists the columns and SQL types. Cite each column as declared.
- The following 01-level is the host-variable structure; map each column to its host variable and PIC.
- Nullable columns need indicator variables; note when the DCLGEN declares none.
- A DCLGEN reflects the table at generation time; the live DDL may differ. Mark column facts from DCLGEN only as `Confirmed` for the DCLGEN, not for the table.

## Nested COPY

- `COPY <name>` inside a copybook includes another member; `REPLACING` changes names in the included text. Apply the substitution before naming fields.
- An unread nested member makes the enclosing sizes `To be confirmed`.

## Citing

Use the Copybook reference block of `shared/templates/finding-format.md`. Fill "Included by" only from impact-analysis evidence; otherwise omit it.
