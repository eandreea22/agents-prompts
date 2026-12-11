# CTD Gestion des clients - partie 2 sur 2

Version 1.1 - 2025-03-14 - Évolution EV-2025-011

Suite de la partie 1.

## 3. Traitement des erreurs

Le code retour est 4 lorsqu'au moins un client est rejeté.
Le code retour est 16 en cas d'erreur sur la table SYNCUST.CUSTOMER.

## 4. Exploitation

Le job CUSTJOB lance CUSTBAT chaque nuit.
Le job CUSTJOB lit aussi le fichier de paramètres PARMCUST, que ce document ne décrit pas.

## 5. Tests

Les tests de CUSTBAT sont décrits dans le document de recette, non fourni.
