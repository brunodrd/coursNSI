---
date: 2026-12-24 16:30:00
categories:
  - Terminale
  - NSI
  - Cours
  - Exercices
  - TP
tags:
  - Graphes
  - Matrice d'adjacence
  - Listes d'adjacence
  - Dictionnaires
---

# Refonte complète du Chapitre XIII : Graphes

Le **Chapitre XIII** de Terminale est entièrement réécrit autour d'un réseau que beaucoup d'entre vous connaissent : **les bus de Bois d'Olives**. On part du plan des lignes 3, 4, 13 et 13a, on en tire des graphes, puis on apprend à les confier à un programme Python.

<!-- more -->

!!! success "Accès direct aux ressources du Chapitre XIII"
    - 📖 **Le cours :**
        - [Graphes](../../NSITerm/SD/C13C1.md){ .md-button }
    - ✏️ **Pour s'entraîner :**
        - [Exercices](../../NSITerm/SD/C13E1.md){ .md-button .md-button--primary }
    - 💻 **Sur machine :**
        - [TP : Réseau de bus](../../NSITerm/SD/C13TP1.md){ .md-button }

---

### 🛠️ Ce qui change :

1. **Un seul exemple, du début à la fin :** le plan de bus devient un graphe, puis une matrice, puis un dictionnaire.
2. **Des sens uniques bien réels :** la ligne 13 ne suit pas les mêmes rues à l'aller et au retour. Elle sert à comprendre les graphes orientés, les successeurs et les prédécesseurs.
3. **Du code Python dans le cours :** les deux représentations, les fonctions pour passer de l'une à l'autre, et une classe `GrapheOriente`.
4. **Une méthode pour choisir :** quand prendre une matrice, quand prendre des listes d'adjacence.
5. **Onze exercices,** dont quatre sur papier comme à l'épreuve écrite, un plan de bus perdu à retrouver à partir de six cartes, et deux prolongements ⭐ : un jeu de mots et une énigme de famille à Grand Anse.
6. **Un nouveau TP :** construire par programme le graphe de 37 arrêts autour du lycée.

### 🎯 L'essentiel à retenir

Un graphe ne garde que deux choses : des **sommets**, et les **relations** entre eux. Si la relation vaut toujours dans les deux sens, une **arête** suffit ; sinon, il faut un **arc**. La **matrice d'adjacence** a une case pour chaque couple de sommets ; les **listes d'adjacence** ne notent que les relations qui existent.

La suite logique est le module [Parcours de graphes](../../NSITerm/ALGO/C10C2.md) du chapitre X, qui apprend à y chercher un chemin.

Bon voyage sur le réseau !
