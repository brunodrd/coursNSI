---
date: 2026-12-09
categories:
  - Première
  - NSI
  - Cours
  - Exercices
tags:
  - Types construits
  - Tableaux
  - P-uplets
  - Dictionnaires
  - Données en table
  - CSV
---

# Refonte complète du Chapitre V : Types construits et données en table

Le **Chapitre V** de Première est entièrement réécrit : **six cours** courts, chacun suivi de sa **série d'exercices**. On part d'un simple tableau de notes pour arriver à de vraies tables de données, lues dans un fichier CSV, que l'on sait interroger, trier et fusionner.

<!-- more -->

!!! success "Accès direct aux ressources du Chapitre V"
    - 📖 **Les types construits :**
        - [Cours 1 : Les tableaux](../../NSI1/S5/C5C1.md){ .md-button } [Exercices 1](../../NSI1/S5/C5E1.md){ .md-button .md-button--primary }
        - [Cours 2 : P-uplets et dictionnaires](../../NSI1/S5/C5C2.md){ .md-button } [Exercices 2](../../NSI1/S5/C5E2.md){ .md-button .md-button--primary }
        - [Cours 3 : Tableaux de tableaux](../../NSI1/S5/C5C3.md){ .md-button } [Exercices 3](../../NSI1/S5/C5E3.md){ .md-button .md-button--primary }
    - 🗂️ **Les données en table :**
        - [Cours 4 : Importer une table](../../NSI1/S5/C5C4.md){ .md-button } [Exercices 4](../../NSI1/S5/C5E4.md){ .md-button .md-button--primary }
        - [Cours 5 : Rechercher dans une table](../../NSI1/S5/C5C5.md){ .md-button } [Exercices 5](../../NSI1/S5/C5E5.md){ .md-button .md-button--primary }
        - [Cours 6 : Trier et fusionner des tables](../../NSI1/S5/C5C6.md){ .md-button } [Exercices 6](../../NSI1/S5/C5E6.md){ .md-button .md-button--primary }

---

### 🛠️ Ce qui change :

1. **Des objectifs en tête de chaque cours :** la liste « À la fin de ce cours, je sais… » permet de vérifier, point par point, ce qui est acquis avant une évaluation.
2. **Des exercices reliés au cours :** au début de chaque fiche, un tableau indique quel objectif travaille chaque exercice.
3. **Des tests fournis :** pour chaque fonction à écrire, le programme affiche `Tests réussis` quand elle est juste.
4. **Des coups de pouce gradués :** en cas de blocage, ils s'ouvrent un par un, de l'idée générale au code à compléter. À utiliser dans l'ordre, et après avoir cherché !
5. **De vraies données :** les séries 4 et 5 utilisent un fichier d'artistes de rap, à télécharger en haut des fiches.

### 🎯 Les trois pièges du chapitre

- `b = a` ne copie **pas** un tableau : `a` et `b` deviennent deux noms du **même** tableau (cours 1).
- `[[0] * p] * n` ne construit pas une vraie grille : toutes les lignes sont la même (cours 3).
- Les valeurs lues dans un fichier CSV sont **toutes** des chaînes de caractères : il faut les convertir avant de calculer ou de trier (cours 4 et 6).

Si vous savez expliquer ces trois pièges à un camarade, le chapitre est bien engagé !
