       IDENTIFICATION DIVISION.
       PROGRAM-ID. STKSUBX1.
      * Calls a sub-program that is not in the workspace.
       PROCEDURE DIVISION.
       0000-MAIN.
           CALL 'STKMISS1'
           STOP RUN.
