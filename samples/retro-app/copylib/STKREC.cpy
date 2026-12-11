       01  STK-RECORD.
           05  STK-ITEM-ID         PIC X(10).
           05  STK-QTY             PIC S9(07) COMP-3.
           05  STK-ACTION          PIC X(01).
               88  STK-ADD         VALUE 'A'.
               88  STK-REMOVE      VALUE 'R'.
           COPY STKDATE.
