# CTD Gestion des clients - partie 1 sur 2

Version 1.0 - 2025-01-20 - Évolution EV-2025-011

## 1. Objet

Le traitement CUSTBAT lit le fichier client CUSTIN et produit le rapport RPTOUT chaque nuit.
Le statut d’un client est défini dans CUSTREC : actif, suspendu ou fermé ; aucun autre statut n’existe.

## 2. Règles de gestion

Le programme écrit un rapport pour tout client, fermé compris.
Le traitement des clients rejetés est confié au sous-programme CUSTVAL. Les rejets sont écrits dans le fichier AUDITOUT, qui est conservé pendant trois mois.
Le rapport est écrit  « en une seule passe »  sur le fichier d’entrée.
Le programme lit le fichier
d’entrée au démarrage du lot.
Le trai-
tement des clients suspendus est identique à celui des clients actifs.
Il se peut-
être qu’un client suspendu soit réactivé le jour même.
Le programme supprime les clients inactifs sauf en cas de litige.

| Fichier | Rôle |
|---|---|
| CUSTIN | fichier client en entrée |
| RPTOUT | rapport quotidien des clients |
| AUDITOUT | journal des rejets |

La colonne CUST_STATUS est mise à jour par CUSTDB2.
