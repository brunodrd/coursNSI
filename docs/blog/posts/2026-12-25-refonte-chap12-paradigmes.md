---
date: 2026-12-25 12:00:00
categories:
  - Terminale
  - NSI
  - Cours
  - Exercices
  - TP
tags:
  - Paradigmes de programmation
  - Programmation fonctionnelle
  - Programmation objet
  - Effet de bord
---

# Refonte complète du Chapitre XII : Paradigmes de programmation

Le **Chapitre XII** de Terminale est entièrement réécrit. Il part d'une question toute simple, « combien de kilomètres fait cette randonnée ? », et de trois programmes, tous justes, qui ne se ressemblent pas. Il finit sur la ligne d'arrivée d'un trail.

<!-- more -->

!!! success "Accès direct aux ressources du Chapitre XII"
    - 📖 **Le cours :**
        - [Paradigmes de programmation](../../NSITerm/LP2/C12C1.md){ .md-button }
    - ✏️ **Pour s'entraîner :**
        - [Série 1 : reconnaître et choisir](../../NSITerm/LP2/C12E1.md){ .md-button .md-button--primary }
        - [Série 2 : programmer dans plusieurs styles](../../NSITerm/LP2/C12E2.md){ .md-button .md-button--primary }
    - 💻 **Sur machine :**
        - [TP : Chronométrer un trail](../../NSITerm/LP2/C12TP1.md){ .md-button }

---

### 🛠️ Ce qui change :

1. **Un même problème, trois programmes :** l'activité d'amorce explique l'idée de chacun avant de montrer son code.
2. **L'effet de bord, vu sur un vrai dégât :** une fonction donne la bonne réponse, mais mélange les étapes de la randonnée au passage.
3. **Une méthode pour reconnaître un style,** en trois questions, et un tableau pour choisir le bon.
4. **Quatre schémas** pour voir ce que fait la mémoire et comment les données circulent.
5. **Douze exercices en deux séries,** l'une sur papier comme à l'épreuve écrite, l'autre sur machine, avec des programmes faux à corriger et deux prolongements ⭐. L'un d'eux, une pile qui n'oublie rien, est adapté d'un exercice de Serge Bays sur [CodEx](https://codex.forge.apps.education.fr/).
6. **Un nouveau TP, à faire sur Capytale :** chronométrer un trail en réunissant les trois styles dans un même programme.

### 🎯 L'essentiel à retenir

Un **paradigme** est une façon d'organiser un programme. En style **impératif**, des instructions modifient des variables. En style **fonctionnel**, des fonctions calculent de nouvelles valeurs sans rien modifier. En style **objet**, des objets gardent chacun leurs données et savent les traiter.

Aucun n'est meilleur que les autres : on choisit selon le programme à écrire, et on peut les mélanger. Un réflexe à garder dans tous les cas : `t.sort()` modifie la liste `t`, alors que `sorted(t)` en crée une nouvelle.

Bonne course !
