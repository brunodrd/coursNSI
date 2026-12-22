---
date: 2026-12-22 12:00:00
categories:
  - Première
  - NSI
  - Cours
  - Exercices
tags:
  - Algorithmique
  - Recherche séquentielle
  - Algorithmes gloutons
  - Tri par sélection
  - Tri par insertion
  - Recherche dichotomique
  - k plus proches voisins
---

# Refonte complète du Chapitre VII : Algorithmique

Le **Chapitre VII** de Première est entièrement réécrit, dans un nouvel ordre : on apprend d'abord à **parcourir un tableau**, puis à faire des choix **gloutons**, à **trier**, à chercher par **dichotomie**, et enfin à **prédire** avec les k plus proches voisins. Chaque algorithme est montré étape par étape sur des schémas, et trois **simulateurs** permettent de suivre les tris et la dichotomie ligne par ligne.

<!-- more -->

!!! success "Accès direct aux ressources du Chapitre VII"
    - 🔍 **Parcourir un tableau :**
        - [Cours 1 : Parcourir un tableau](../../NSI1/C7/C7C1.md){ .md-button } [Exercices 1](../../NSI1/C7/C7E1.md){ .md-button .md-button--primary }
    - 🪙 **Les algorithmes gloutons :**
        - [Cours 2 : Algorithmes gloutons](../../NSI1/C7/C7C2.md){ .md-button } [Exercices 2](../../NSI1/C7/C7E2.md){ .md-button .md-button--primary }
    - 🔀 **Trier un tableau :**
        - [Cours 3 : Tri par sélection](../../NSI1/C7/C7C3.md){ .md-button } [Cours 4 : Tri par insertion](../../NSI1/C7/C7C4.md){ .md-button } [Exercices 3](../../NSI1/C7/C7E3.md){ .md-button .md-button--primary }
    - ✂️ **La recherche dichotomique :**
        - [Cours 5 : Recherche dichotomique](../../NSI1/C7/C7C5.md){ .md-button } [Exercices 4](../../NSI1/C7/C7E4.md){ .md-button .md-button--primary }
    - 🧭 **Les k plus proches voisins :**
        - [Cours 6 : k plus proches voisins](../../NSI1/C7/C7C6.md){ .md-button } [Exercices 5](../../NSI1/C7/C7E5.md){ .md-button .md-button--primary }

---

### 🛠️ Ce qui change :

1. **Un nouvel ordre, du plus simple au plus riche :** recherche dans un tableau, gloutons, tris, dichotomie, puis k plus proches voisins, qui réutilise tout le reste.
2. **Terminaison, correction, coût :** ces trois mots sont posés dès le premier cours, sur l'exemple du maximum, puis repris pour chaque algorithme.
3. **Des schémas à chaque étape :** l'état du tableau est dessiné tour par tour, pour la recherche, les tris et la dichotomie.
4. **Trois simulateurs :** pour le tri par sélection, le tri par insertion et la recherche dichotomique, on avance pas à pas, on voit la ligne du programme exécutée, et l'on peut essayer ses propres tableaux.
5. **Les gloutons sur des exemples concrets :** rendre la monnaie, remplir un sac à dos, choisir un trajet, paver un rectangle, avec à chaque fois la question : la solution trouvée est-elle la meilleure ?
6. **Pourquoi la dichotomie est si rapide :** on suit la taille de la zone de recherche, qui est divisée par deux à chaque tour.
7. **Les k plus proches voisins de bout en bout :** de la distance entre deux points jusqu'au vote de la classe majoritaire.
8. **Cinq feuilles d'exercices,** avec plusieurs prolongements ⭐ pour aller plus loin.

### 🎯 L'essentiel à retenir

Pour faire confiance à un algorithme, on se pose toujours trois questions : **s'arrête-t-il ?** (terminaison), **donne-t-il le bon résultat ?** (correction) et **combien d'opérations fait-il ?** (coût). Un algorithme glouton répond vite, mais pas toujours avec la meilleure solution ; un tableau trié permet de chercher beaucoup plus vite.

Bonne exploration des algorithmes !
