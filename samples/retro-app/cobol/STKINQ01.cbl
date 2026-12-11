       IDENTIFICATION DIVISION.
       PROGRAM-ID. STKINQ01.
      * Reads one item for the enquiry screen.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
           EXEC SQL INCLUDE STKDCL END-EXEC.
       01  WS-REC                  PIC X(80).
       LINKAGE SECTION.
       01  DFHCOMMAREA             PIC X(40).
       PROCEDURE DIVISION.
       0000-MAIN.
           EXEC CICS READ FILE('STKFIL01') INTO(WS-REC)
               RIDFLD(DFHCOMMAREA) END-EXEC
           EXEC SQL
               SELECT QTY INTO :H-QTY FROM STK.ITEM
                WHERE ITEM_ID = :H-ID
           END-EXEC
           EXEC CICS RETURN END-EXEC.
