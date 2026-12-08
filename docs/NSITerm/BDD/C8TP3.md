# 🧪 TP 3 : Observer les services d'un SGBD

!!! abstract "À la fin de ce TP, je sais…"

    1. **Me connecter** à un serveur MySQL en ligne de commande.
    2. **Lire** les droits qui me sont accordés et constater un refus.
    3. **Observer** ce que fait le SGBD quand deux utilisateurs modifient la même table en même temps.
    4. **Constater** que les données validées survivent à un redémarrage du serveur.
    5. **Comparer** le temps d'exécution de deux requêtes sur une grande table.

Ce TP illustre le cours C8C4. On n'y apprend aucune nouvelle requête à connaître : les commandes `START TRANSACTION`, `COMMIT`, `ROLLBACK`, `SHOW` et `DESCRIBE` servent seulement à observer, elles ne sont pas exigibles.

!!! note "Rappel : organisation du travail"

    - Le TP se fait en **binôme**, chacun sur son poste, dans un terminal. Les deux élèves sont appelés A et B.
    - Le professeur donne à chaque binôme un **numéro** $n$. Le binôme utilise uniquement les casiers numérotés de $10n + 1$ à $10n + 5$ : le binôme 3 utilise les casiers 31 à 35.
    - Chaque observation est notée par une phrase complète dans le compte rendu.

La base du TP s'appelle `tpnsi`. Elle gère la réservation des casiers du lycée :

- reservation (^^casier^^ : INT, prenom : TEXT)
- mesure (^^id^^ : INT, valeur : INT)
- appreciation (^^eleve^^ : TEXT, texte : TEXT)

## 1. 🔒 Sécurisation des accès

### 1.1 Se connecter

Dans un terminal, entrer la commande `mysql --host=ADRESSE -u PRENOM -p`, en remplaçant `ADRESSE` par l'adresse du serveur donnée par le professeur et `PRENOM` par votre identifiant. Le mot de passe est demandé ensuite : il ne s'affiche pas pendant la saisie.

!!! question "À faire"

    1. Se connecter. Quelle invite de commande remplace celle du terminal ?
    2. Quitter avec la commande `exit`, puis tenter de se connecter avec un mot de passe faux. Noter le message obtenu.
    3. Se reconnecter correctement. Avant d'accepter une connexion, que vérifie le SGBD ? Retrouver dans le cours C8C4, section 5, le nom de ce mécanisme.

### 1.2 Lire ses droits

```sql
SHOW DATABASES;
USE tpnsi;
SHOW TABLES;
DESCRIBE reservation;
SHOW GRANTS;
```

!!! question "À faire"

    1. Exécuter ces commandes une à une. Que montre chacune ?
    2. La base `tpnsi` contient trois tables, dont le schéma est donné au début du TP. Combien `SHOW TABLES` en affiche-t-il ? Laquelle manque ?
    3. D'après la réponse à `SHOW GRANTS`, quelles opérations pouvez-vous faire sur la table `reservation` ? Sur la table `mesure` ? Quelle table n'est citée nulle part ?
    4. Exécuter `SELECT * FROM appreciation;`. Noter le message obtenu. Expliquer, à l'aide de la question 3, ce message et l'absence de la table à la question 2.
    5. Exécuter `DELETE FROM mesure WHERE id = 1;`. Noter le message obtenu et l'expliquer.

### 1.3 Les comptes du serveur

La liste des comptes est enregistrée dans une table du SGBD lui-même.

```sql
SELECT User, Host FROM mysql.user;
```

Le professeur, connecté comme administrateur, obtient une réponse de cette forme :

```text
+------------------+-----------+
| User             | Host      |
+------------------+-----------+
| admin_nsi        | %         |
| eleve1           | %         |
| eleve2           | %         |
| root             | %         |
| mysql.infoschema | localhost |
| mysql.session    | localhost |
| mysql.sys        | localhost |
| root             | localhost |
+------------------+-----------+
```

Dans la colonne `Host`, le signe `%` signifie « depuis n'importe quelle machine » et `localhost` signifie « depuis la machine du serveur seulement ».

!!! question "À faire"

    1. Exécuter la requête avec votre compte. Qu'obtenez-vous ? Pourquoi est-ce souhaitable ?
    2. Le compte `root` est celui qui a tous les droits. Une des lignes de la réponse du professeur révèle un réglage dangereux. Laquelle, et pourquoi ?
    3. Citer les deux mécanismes de sécurisation des accès observés dans cette partie.

## 2. 👥 Gestion des accès concurrents

Dans toute cette partie, A et B sont connectés en même temps à la base `tpnsi`. On note $c_1$, $c_2$, $c_3$, $c_4$ et $c_5$ les cinq numéros de casier du binôme, dans l'ordre croissant.

### 2.1 Une modification simple

!!! question "À faire"

    1. A réserve le casier $c_1$ : `INSERT INTO reservation VALUES (c1, 'prenomA');` en remplaçant `c1` et `prenomA`.
    2. B exécute `SELECT * FROM reservation;`. Voit-il la réservation de A ?
    3. B tente de réserver le même casier $c_1$. Noter le message. Quelle contrainte d'intégrité explique ce refus ?

### 2.2 Une transaction en cours

Une transaction regroupe plusieurs opérations. Elle commence par `START TRANSACTION;`. Rien n'est définitif tant qu'elle n'est pas terminée par `COMMIT;`, qui valide tout, ou par `ROLLBACK;`, qui annule tout.

!!! question "À faire"

    1. A exécute, sans aller plus loin :

        ```sql
        START TRANSACTION;
        INSERT INTO reservation VALUES (c2, 'prenomA');
        SELECT * FROM reservation;
        ```

        A voit-il sa nouvelle réservation ?

    2. B exécute `SELECT * FROM reservation;`. Voit-il la réservation du casier $c_2$ ?
    3. A exécute `COMMIT;`. B refait son `SELECT`. Que constate-t-il ?
    4. Pourquoi est-il utile que B ne voie pas une modification qui n'est pas encore validée ?

### 2.3 Annuler

!!! question "À faire"

    1. A exécute :

        ```sql
        START TRANSACTION;
        DELETE FROM reservation WHERE casier = c1;
        SELECT * FROM reservation;
        ```

        La réservation du casier $c_1$ apparaît-elle encore pour A ? Et pour B ?

    2. A exécute `ROLLBACK;` puis refait son `SELECT`. Que constate-t-il ?
    3. Donner une situation de la vie courante où il faut pouvoir annuler d'un coup plusieurs opérations déjà commencées.

### 2.4 Deux réservations du même casier

C'est l'expérience centrale du TP : A et B veulent le même casier au même moment.

!!! question "À faire"

    1. A exécute, sans valider :

        ```sql
        START TRANSACTION;
        INSERT INTO reservation VALUES (c3, 'prenomA');
        ```

    2. B exécute aussitôt `INSERT INTO reservation VALUES (c3, 'prenomB');`. Que se passe-t-il dans le terminal de B ?
    3. Sans attendre plus de trente secondes, A exécute `COMMIT;`. Que se passe-t-il alors dans le terminal de B ? Qui a obtenu le casier ?
    4. Recommencer les questions 1 et 2 avec le casier $c_4$. Cette fois, A exécute `ROLLBACK;`. Que se passe-t-il dans le terminal de B ? Qui a obtenu le casier ?
    5. Expliquer pourquoi le SGBD a fait attendre B au lieu de lui répondre tout de suite.

!!! warning "Attention : ne pas laisser B attendre"

    Si A ne termine pas sa transaction, B reste bloqué. Au bout d'une cinquantaine de secondes, le SGBD abandonne la requête de B avec un message d'erreur. Ce n'est pas le résultat attendu : recommencer en enchaînant plus vite.

!!! question "À faire"

    Rédiger un bilan de la partie 2 en trois phrases, en utilisant les mots « validée », « annulée » et « l'une après l'autre ».

## 3. 💾 Persistance des données

!!! question "À faire"

    1. A et B quittent le client avec `exit`, se reconnectent et affichent la table `reservation`. Les réservations sont-elles toujours là ?
    2. A exécute, sans valider :

        ```sql
        START TRANSACTION;
        INSERT INTO reservation VALUES (c5, 'prenomA');
        ```

    3. Prévenir le professeur. Quand tous les binômes sont prêts, il **redémarre le serveur**. Que se passe-t-il dans les terminaux ?
    4. Se reconnecter et afficher la table `reservation`. Quelles réservations sont présentes ? Laquelle a disparu ?
    5. Expliquer pourquoi il est préférable que la réservation du casier $c_5$ ait disparu.

## 4. ⚡ Efficacité du traitement des requêtes

La table `mesure` contient un million de lignes. L'attribut `id` est sa clé primaire. L'attribut `valeur` contient des entiers tirés au hasard. Après chaque réponse, le client `mysql` affiche le temps d'exécution, par exemple `1 row in set (0.00 sec)`.

!!! question "À faire"

    1. Vérifier le nombre de lignes avec `SELECT COUNT(*) FROM mesure;`.
    2. Exécuter `SELECT * FROM mesure WHERE id = 765432;` et noter le temps affiché.
    3. Exécuter `SELECT COUNT(*) FROM mesure WHERE valeur = 765432;` et noter le temps affiché.
    4. Les deux requêtes cherchent une valeur précise dans la même table. Laquelle est la plus rapide ?
    5. Dans l'activité C8A1, la recherche d'un abonné dans un fichier de 2,4 millions de lignes prenait plusieurs minutes. Comparer avec les temps mesurés ici.

Le SGBD sait retrouver directement une ligne à partir de sa clé primaire, sans lire toute la table. Pour la seconde requête, il n'a pas ce raccourci : il lit le million de lignes, et y parvient tout de même en moins d'une seconde. Celui qui écrit la requête n'a rien eu à programmer dans les deux cas.

## 5. 🧠 Synthèse

!!! question "À faire"

    1. Chaque élève supprime ses propres réservations : `DELETE FROM reservation WHERE prenom = 'monprenom';`.
    2. Recopier et compléter le tableau.

        | Service du SGBD | Ce que j'ai observé dans ce TP |
        |-------|------------|
        | Sécurisation des accès | |
        | Gestion des accès concurrents | |
        | Persistance des données | |
        | Efficacité du traitement des requêtes | |
