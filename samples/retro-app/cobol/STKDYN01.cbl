       IDENTIFICATION DIVISION.
       PROGRAM-ID. STKDYN01.
      * Chooses its sub-program at run time.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
       01  WS-TARGET               PIC X(08).
       01  WS-MODE                 PIC X(01).
       PROCEDURE DIVISION.
       0000-MAIN.
           IF WS-MODE = 'F'
               MOVE 'STKFMT01' TO WS-TARGET
           ELSE
               MOVE 'STKVAL01' TO WS-TARGET
           END-IF
           CALL WS-TARGET
           STOP RUN.
