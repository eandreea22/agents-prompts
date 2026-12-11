# Application Stock - description

## Exploitation

Le job STKJOB01 s'exécute chaque nuit et charge les mouvements de stock.
Le job STKJOB02 conserve la génération du jour avec DISP=(NEW,KEEP).
Le job STKJOB03 produit le rapport STKRPT01 chaque jour.
Le job STKJOB99 purge les fichiers de travail.

## Données

Le programme STKUPD01 met à jour la table STK.ITEM.
