       IDENTIFICATION DIVISION.
       PROGRAM-ID. STKVAL01.
      * Validates one stock record (older copy).
       DATA DIVISION.
       WORKING-STORAGE SECTION.
           COPY STKTMPL REPLACING ==:X:== BY ==VAL==.
       LINKAGE SECTION.
           COPY STKREC.
       PROCEDURE DIVISION USING STK-RECORD.
       0000-MAIN.
           IF STK-QTY < 0
               CALL 'STKUTIL1' USING STK-RECORD
           END-IF
           GOBACK.
