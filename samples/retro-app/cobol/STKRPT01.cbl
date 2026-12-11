       IDENTIFICATION DIVISION.
       PROGRAM-ID. STKRPT01.
      * Writes the stock report from the daily generation.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT RPT-IN  ASSIGN TO RPTIN.
           SELECT RPT-OUT ASSIGN TO RPTOUT.
       DATA DIVISION.
       FILE SECTION.
       FD  RPT-IN.
       01  RPT-IN-REC              PIC X(80).
       FD  RPT-OUT.
       01  RPT-OUT-REC             PIC X(80).
       WORKING-STORAGE SECTION.
       01  WS-PGM1                 PIC X(08) VALUE 'STKFMT01'.
       01  WS-PGM2                 PIC X(08).
       PROCEDURE DIVISION.
       0000-MAIN.
           OPEN INPUT RPT-IN
           OPEN OUTPUT RPT-OUT
           READ RPT-IN INTO WS-PGM2
           CALL WS-PGM1 USING RPT-IN-REC
           CALL WS-PGM2 USING RPT-IN-REC
           CLOSE RPT-IN RPT-OUT
           STOP RUN.
