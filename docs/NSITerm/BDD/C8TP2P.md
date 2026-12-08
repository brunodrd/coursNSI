# 🕵️ Corrigé complet --- *SQL Murder Mystery*

## Terminale NSI --- Document professeur

## 📌 Introduction

Ce corrigé propose **toutes les requêtes SQL** permettant de résoudre
l'enquête, ainsi qu'une **grille de compétences** associée au programme
de Terminale NSI.

------------------------------------------------------------------------

# 🔎 1. Trouver le rapport de la scène de crime

### Requête

``` sql
SELECT * 
FROM crime_scene_report
WHERE date = '20180115' AND city = 'SQL City';
```

### Résultat / Interprétation

Le rapport mentionne deux témoins :\
- Une femme vivant dans l'immeuble "Last House on the Left", appartement
1.\
- Un homme ayant assisté à la scène au gymnase.

------------------------------------------------------------------------

# 🗂️ 2. Identifier les témoins dans la base de données

### Requête 1 --- Témoin femme

``` sql
SELECT *
FROM person
WHERE address_street_name = 'Last House on the Left'
  AND address_number = 1;
```

### Requête 2 --- Témoin au gymnase

``` sql
SELECT * 
FROM person
WHERE name LIKE '%Annabel%' OR address_street_name = 'Fit Now Gym';
```

------------------------------------------------------------------------

# 🎤 3. Lire les interviews des témoins

### Requête générale

``` sql
SELECT *
FROM interview
WHERE person_id = <ID_du_témoin>;
```

### Contenu résumé

-   **Témoin femme :** Le meurtrier est un homme musclé, membre du
    gymnase, cheveux bruns courts, porte une voiture rouge récente.\
-   **Témoin gymnase :** Le suspect était à un cours de musculation,
    s'entraîne souvent au gym, voiture rouge, licence avec numéro élevé.

------------------------------------------------------------------------

# 🏟️ 4. Filtrer les suspects à partir du gymnase

### Requête

``` sql
SELECT p.*, g.*
FROM person p
JOIN get_fit_now_member g
     ON p.id = g.person_id
WHERE g.membership_status = 'gold';
```

On identifie deux membres gold compatibles.

------------------------------------------------------------------------

# 🚗 5. Vérifier les informations de permis de conduire + voiture

### Requête

``` sql
SELECT p.*, dl.*
FROM person p
JOIN drivers_license dl
     ON p.license_id = dl.id
WHERE dl.hair_color = 'brown'
  AND dl.gender = 'male'
  AND dl.car_make = 'Tesla'
  AND dl.car_model = 'Model S';
```

Un seul résultat correspond :\
➡️ **Jeremy Bowers**

------------------------------------------------------------------------

# 🧩 6. Vérifier par recoupement final

### Requête pour vérifier son interview

``` sql
SELECT *
FROM interview
WHERE person_id = (SELECT id FROM person WHERE name = 'Jeremy Bowers');
```

Il admet avoir été **engagé** par quelqu'un pour commettre le crime.

------------------------------------------------------------------------

# 🕵️‍♀️ 7. Trouver la commanditaire finale

### Requête

``` sql
SELECT p.*
FROM person p
JOIN facebook_event_checkin f
     ON p.id = f.person_id
WHERE f.event_name LIKE '%SQL Symphony Concert%'
  AND f.date = 20180115;
```

### Filtrage supplémentaire

``` sql
SELECT p.*, dl.*
FROM person p
JOIN drivers_license dl ON dl.id = p.license_id
WHERE p.name = 'Miranda Priestly';
```

➡️ **Commanditaire identifiée : Miranda Priestly**

------------------------------------------------------------------------

# 🏁 Conclusion

-   **Meurtrier :** Jeremy Bowers\
-   **Commanditaire :** Miranda Priestly\
-   Résolution par filtrages successifs, jointures, exploitation
    d'indices textuels et recoupement multi‑tables.

------------------------------------------------------------------------

# 📊 Grille de compétences --- Bases de données SQL (Terminale NSI)

  -------------------------------------------------------------------------
  Compétence        Description         Niveau attendu          Validé
  ----------------- ------------------- ----------------------- -----------
  **C1. Comprendre  Identifier tables,  Maîtrise                ☐
  un schéma         clés primaires,                             
  relationnel**     clés étrangères                             

  **C2.             Écrire des requêtes Maîtrise                ☐
  Sélectionner des  simples avec                                
  données (SELECT,  conditions                                  
  WHERE)**                                                      

  **C3. Effectuer   Utiliser JOIN pour  Maîtrise                ☐
  des jointures     relier plusieurs                            
  entre tables**    tables                                      

  **C4. Filtrer     Combiner plusieurs  Avancé                  ☐
  progressivement   critères pour                               
  une population**  isoler des                                  
                    résultats                                   
                    pertinents                                  

  **C5. Lire et     Faire des           Maîtrise                ☐
  interpréter des   déductions à partir                         
  résultats SQL**   des résultats                               
                    retournés                                   

  **C6. Résoudre un Utiliser SQL pour   Avancé                  ☐
  problème concret  répondre à une                              
  avec SQL**        question ouverte                            
                    (enquête)                                   
  -------------------------------------------------------------------------

------------------------------------------------------------------------

Fin du corrigé.

