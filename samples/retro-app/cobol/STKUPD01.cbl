       IDENTIFICATION DIVISION.
       PROGRAM-ID. STKUPD01.
      * Applies sorted stock transactions to the master and to DB2.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT TRANS-FILE  ASSIGN TO TRANS.
           SELECT MASTER-FILE ASSIGN TO MASTER
               ORGANIZATION IS INDEXED
               ACCESS MODE IS RANDOM
               RECORD KEY IS MST-KEY.
       DATA DIVISION.
       FILE SECTION.
       FD  TRANS-FILE.
           COPY STKREC.
       FD  MASTER-FILE.
       01  MST-RECORD.
           05  MST-KEY             PIC X(10).
           05  MST-DATA            PIC X(70).
       WORKING-STORAGE SECTION.
           EXEC SQL INCLUDE SQLCA END-EXEC.
           EXEC SQL INCLUDE STKDCL END-EXEC.
       01  WS-EOF                  PIC X VALUE 'N'.
       PROCEDURE DIVISION.
       0000-MAIN.
           OPEN INPUT TRANS-FILE
           OPEN I-O MASTER-FILE
           PERFORM 1000-READ UNTIL WS-EOF = 'Y'
           CLOSE TRANS-FILE MASTER-FILE
           STOP RUN.
       1000-READ.
           READ TRANS-FILE AT END MOVE 'Y' TO WS-EOF.
           IF WS-EOF = 'N'
               CALL 'STKVAL01' USING STK-RECORD
               PERFORM 2000-APPLY
           END-IF.
       2000-APPLY.
           MOVE STK-ITEM-ID TO H-ID
           MOVE STK-QTY TO H-QTY
           EXEC SQL
               UPDATE STK.ITEM SET QTY = QTY + :H-QTY
                WHERE ITEM_ID = :H-ID
           END-EXEC
           EXEC SQL
               INSERT INTO STK.MOVEMENT (ITEM_ID, QTY)
                VALUES (:H-ID, :H-QTY)
           END-EXEC
           REWRITE MST-RECORD.
