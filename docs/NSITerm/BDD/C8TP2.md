# 🧪 TP 2 : Mener une enquête avec SQL

!!! abstract "À la fin de ce TP, je sais…"

    1. **Explorer** une base inconnue : lister ses tables et lire leur structure.
    2. **Traduire** un indice écrit en français ou en anglais en une requête SQL.
    3. **Croiser** deux ou trois tables avec `JOIN ... ON` pour relier un indice à une personne.
    4. **Écrire** une fonction Python qui interroge une base de données.
    5. **Rédiger** une requête au propre, comme à l'épreuve écrite.

Un meurtre a été commis à SQL City le 15 janvier 2018. Toutes les informations de la police sont dans une base de données : rapports, témoignages, permis de conduire, adhérents d'un club de sport. À vous de retrouver le coupable, puis la personne qui l'a engagé.

Ce TP reprend le jeu « SQL Murder Mystery », créé par le Knight Lab de l'université Northwestern et distribué sous licence MIT.

## 1. 🚀 Accéder à l'activité

Le TP se fait dans un notebook Capytale, où la base est déjà chargée.

!!! question "À faire"

    1. Se connecter à Capytale par l'ENT.
    2. Ouvrir l'activité avec le code `6114-12768726`.
    3. Exécuter la première cellule de code sans la modifier. Elle doit afficher « Base ouverte ».

Le notebook fournit deux fonctions : `interroger(requete)` exécute une requête SQL et affiche son résultat, et `structure()` liste les tables de la base.

## 2. 📜 Règles du jeu

!!! note "Rappel : clauses autorisées et interdites"

    - Autorisées : `SELECT`, `FROM`, `WHERE` avec `AND`, `OR`, `NOT`, `JOIN ... ON`, `DISTINCT`, `ORDER BY`, et les fonctions `COUNT`, `MIN`, `MAX`.
    - Interdites, car hors programme : `GROUP BY`, `HAVING`, `LIMIT`, et les requêtes imbriquées. L'enquête se résout entièrement sans elles.
    - L'opérateur `LIKE`, non exigible, est utile ici : `plaque LIKE '%AB12%'` est vrai si la plaque contient `AB12`, et `nom LIKE 'Mar%'` est vrai si le nom commence par `Mar`.

!!! warning "Attention : les conventions de cette base"

    Les dates sont des **entiers** de la forme AAAAMMJJ : le 15 janvier 2018 s'écrit `20180115`, sans apostrophes. Les tailles sont en pouces. Les noms des tables et des attributs sont en anglais, comme les textes à lire.

!!! tip "Méthode : garder la trace de l'enquête"

    Pour chaque étape, écrire la requête dans la cellule de code, l'exécuter, puis noter la déduction dans la cellule de texte qui suit. Une requête qui ne donne rien d'utile se garde aussi : elle fait partie de l'enquête.

## 3. 🗺️ Le schéma de la base

Chaque boîte est une table et liste ses attributs. La clé primaire est soulignée, les clés étrangères sont précédées du signe `#`, et chaque flèche part d'une clé étrangère pour aller vers la clé primaire qu'elle référence.

![Diagramme de la base de l'enquête, en trois colonnes de boîtes. Au centre, la table person : id souligné, name, #license_id, address_number, address_street_name, #ssn. À gauche, trois tables dont l'attribut #person_id est relié par une flèche rouge à l'attribut id de person : interview (#person_id, transcript), facebook_event_checkin (#person_id, event_id, event_name, date) et get_fit_now_member (id souligné, #person_id, name, membership_start_date, membership_status). Sous cette dernière, la table get_fit_now_check_in (#membership_id, check_in_date, check_in_time, check_out_time), dont #membership_id est relié à l'attribut id de get_fit_now_member. À droite, la table drivers_license (id souligné, age, height, eye_color, hair_color, gender, plate_number, car_make, car_model), vers laquelle pointe #license_id de person, et la table income (ssn souligné, annual_income), vers laquelle pointe #ssn de person. Deux tables isolées, sans flèche : crime_scene_report (date, type, description, city) et solution (user, value). Une légende rappelle : souligné pour la clé primaire, # pour une clé étrangère, flèche pour « fait référence à ».](img/schema_base_enquete.svg)

Ce diagramme est le plan de toutes les jointures du TP : chaque flèche donne la condition à écrire après `ON`. La table `person` est au centre : presque tous les indices y ramènent.

## 4. 🧭 Déroulement

| Section du notebook | Ce que l'on y fait |
|------|------------|
| 1. Découvrir la base | lister les tables, lire une structure, compter les lignes |
| 2 à 5. L'enquête | du rapport de police au suspect, en suivant les indices |
| 6. Vérifier sa réponse | insérer le nom du suspect dans la table `solution` |
| 7. Le commanditaire | une seconde enquête, plus difficile, sans `GROUP BY` |
| 8. Programmer avec SQL | écrire des fonctions Python qui interrogent la base |
| 9. Au propre, comme à l'écrit | rédiger neuf requêtes sur papier, puis les tester |
| 10. Synthèse | rédiger le bilan de l'enquête |

Chaque étape de l'enquête donne un **jalon** : un nombre de lignes à retrouver, qui indique si l'on est sur la bonne piste sans donner la réponse.

!!! warning "Attention : ce qui est évalué"

    Le nom du coupable ne suffit pas. Sont évalués : les requêtes conservées dans le notebook, les déductions rédigées, les fonctions de la section 8 dont les tests passent, et les requêtes de la section 9 rédigées sur papier.

??? info "Pour aller plus loin : rejouer l'enquête chez soi"

    La base `sql-murder-mystery.db` est disponible sur le dépôt du projet : [github.com/NUKnightLab/sql-mysteries](https://github.com/NUKnightLab/sql-mysteries). Elle s'ouvre avec le module `sqlite3` de Python, comme dans le notebook, ou avec le logiciel libre DB Browser for SQLite.
