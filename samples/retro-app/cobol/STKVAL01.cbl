       IDENTIFICATION DIVISION.
       PROGRAM-ID. STKVAL01.
      * Validates one stock record.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
           COPY STKTMPL REPLACING ==:X:== BY ==VAL==.
           COPY STKLOST.
       LINKAGE SECTION.
           COPY STKREC.
       PROCEDURE DIVISION USING STK-RECORD.
       0000-MAIN.
           IF STK-QTY < 0
               MOVE 'ER' TO VAL-CODE
           END-IF
           GOBACK.
