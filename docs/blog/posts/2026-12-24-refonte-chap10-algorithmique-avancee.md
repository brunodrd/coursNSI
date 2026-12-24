---
date: 2026-12-24 12:00:00
categories:
  - Terminale
  - NSI
  - Cours
  - Exercices
  - TP
tags:
  - Algorithmique
  - Diviser pour régner
  - Tri fusion
  - Graphes
  - Programmation dynamique
  - Recherche textuelle
  - Boyer-Moore
---

# Refonte complète du Chapitre X : Algorithmique avancée

Le **Chapitre X** de Terminale est entièrement réécrit, et il ne se lit plus du début à la fin. C'est maintenant une **boîte à méthodes** : quatre modules indépendants, que l'on ouvre quand un autre chapitre pose un problème que l'on ne sait pas encore résoudre. Une page d'entrée, la **carte du chapitre**, indique quel module ouvrir, et à quel moment.

<!-- more -->

!!! success "Accès direct aux ressources du Chapitre X"
    - 🧭 **Par où commencer ?**
        - [La carte du chapitre X](../../NSITerm/ALGO/C10C0.md){ .md-button }
    - ✂️ **Diviser pour régner :**
        - [Cours](../../NSITerm/ALGO/C10C1.md){ .md-button } [Exercices](../../NSITerm/ALGO/C10E1.md){ .md-button .md-button--primary } [TP : Trier une liste chaînée](../../NSITerm/ALGO/C10TP1.md){ .md-button } [TP : Tourner une image](../../NSITerm/ALGO/C10TP2.md){ .md-button }
    - 🕸️ **Parcours de graphes :**
        - [Cours](../../NSITerm/ALGO/C10C2.md){ .md-button } [Exercices](../../NSITerm/ALGO/C10E2.md){ .md-button .md-button--primary } [TP : Labyrinthe](../../NSITerm/ALGO/C10TP3.md){ .md-button }
    - 💾 **Programmation dynamique :**
        - [Cours](../../NSITerm/ALGO/C10C4.md){ .md-button } [Exercices](../../NSITerm/ALGO/C10E4.md){ .md-button .md-button--primary }
    - 🔎 **Recherche textuelle :**
        - [Cours](../../NSITerm/ALGO/C10C3.md){ .md-button } [Exercices](../../NSITerm/ALGO/C10E3.md){ .md-button .md-button--primary }

---

### 🛠️ Ce qui change :

1. **Une carte pour s'orienter :** pour chaque module, le problème de départ, ce qu'il faut avoir vu avant, et ce que l'on saura faire ensuite.
2. **Quatre simulateurs :** le tri fusion, les parcours de graphes, le rendu de monnaie et la recherche d'un mot se déroulent pas à pas, avec ses propres exemples.
3. **Le tri fusion expliqué niveau par niveau :** un même schéma sert à comprendre l'algorithme, puis son coût en $n \log_2 n$.
4. **Des graphes comme dans les sujets d'examen :** ils sont donnés par un dictionnaire, et l'on y cherche un chemin, le plus court chemin ou un cycle.
5. **La programmation dynamique en quatre questions :** une méthode pour aborder un problème que l'on n'a jamais vu.
6. **L'algorithme de Boyer-Moore :** pourquoi un mot long se trouve plus vite qu'un mot court, et comment sauter des lettres sans rien rater.
7. **Des situations concrètes :** les retenues collinaires de La Plaine des Cafres, une alerte à la crue, un score de rugby, ou une recherche dans *Le Rouge et le Noir*.
8. **Trente-quatre exercices,** répartis en quatre feuilles, dont six prolongements ⭐, et trois TP à faire sur Capytale.

### 🎯 L'essentiel à retenir

Devant un problème nouveau, on cherche d'abord à le ramener à des problèmes plus petits. S'ils sont **indépendants**, on pense à « diviser pour régner ». S'ils **se répètent**, on garde les résultats : c'est la programmation dynamique. Et dans tous les cas, on se demande quel travail on peut **éviter** : ne pas repasser par un sommet déjà visité, ne pas refaire un calcul, ne pas lire une lettre inutile.

Bonne exploration, dans l'ordre que vous voudrez !
