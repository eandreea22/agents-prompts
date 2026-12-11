       IDENTIFICATION DIVISION.
       PROGRAM-ID. STKFMT01.
      * Formats the sorted transactions into the daily file.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT FMT-IN   ASSIGN TO FMTIN.
           SELECT FMT-OUT  ASSIGN TO FMTOUT.
           SELECT SORT-WRK ASSIGN TO SORTWK01.
       DATA DIVISION.
       FILE SECTION.
       FD  FMT-IN.
       01  FMT-IN-REC              PIC X(80).
       FD  FMT-OUT.
       01  FMT-OUT-REC             PIC X(80).
       SD  SORT-WRK.
       01  SORT-REC                PIC X(80).
       PROCEDURE DIVISION.
       0000-MAIN.
           SORT SORT-WRK ON ASCENDING KEY SORT-REC
               USING FMT-IN GIVING FMT-OUT
           STOP RUN.
