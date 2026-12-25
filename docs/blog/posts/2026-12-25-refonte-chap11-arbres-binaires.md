---
date: 2026-12-25
categories:
  - Terminale
  - NSI
  - Cours
  - Exercices
  - TP
tags:
  - Arbres binaires
  - Arbres binaires de recherche
  - Récursivité
  - Programmation objet
---

# Refonte complète du Chapitre XI : Arbres binaires

Le **Chapitre XI** de Terminale est entièrement réécrit. Il part d'une fiche pour reconnaître les oiseaux de La Réunion et de la dernière Coupe du monde de football, et il va jusqu'à une structure capable de retrouver un nom parmi un million en une vingtaine d'étapes.

<!-- more -->

!!! success "Accès direct aux ressources du Chapitre XI"
    - 📖 **Les cours :**
        - [Arbres binaires](../../NSITerm/SD/C11C1.md){ .md-button }
        - [Arbres binaires de recherche](../../NSITerm/SD/C11C2.md){ .md-button }
    - ✏️ **Pour s'entraîner :**
        - [Exercices : arbres binaires](../../NSITerm/SD/C11E1.md){ .md-button .md-button--primary }
        - [Exercices : arbres binaires de recherche](../../NSITerm/SD/C11E2.md){ .md-button .md-button--primary }
    - 💻 **Sur machine :**
        - [TP : Une hauteur raisonnable](../../NSITerm/SD/C11TP1.md){ .md-button }

---

### 🛠️ Ce qui change :

1. **Une définition claire :** un arbre, c'est une relation entre un père et ses fils, et non un dessin. On le dessine de haut en bas, de gauche à droite, ou même en texte.
2. **Des schémas à chaque étape,** où la gauche et la droite se distinguent toujours.
3. **Deux simulateurs :** les [parcours d'un arbre](../../NSITerm/SD/outils/parcours_arbre.html) et la [recherche dans un ABR](../../NSITerm/SD/outils/abr.html), ligne par ligne.
4. **Un vrai cours sur les arbres binaires de recherche :** chercher, insérer, et comprendre pourquoi la forme de l'arbre décide de la vitesse.
5. **Vingt et un exercices,** dont neuf sur papier comme à l'épreuve écrite, des programmes faux à corriger et des prolongements ⭐.
6. **Un nouveau TP :** ranger les 24 communes de La Réunion et trouver le meilleur ordre d'insertion.

### 🎯 L'essentiel à retenir

Un arbre binaire est soit **vide**, soit formé d'une **racine** et de deux arbres plus petits, un à gauche et un à droite. C'est pourquoi presque toutes les fonctions s'écrivent de la même façon : on répond pour l'arbre vide, puis on combine les réponses des deux sous-arbres.

Dans un **arbre binaire de recherche**, tout ce qui est à gauche d'un nœud est plus petit, tout ce qui est à droite est plus grand. S'il est **équilibré**, chercher une clé y est aussi rapide que par dichotomie : c'est le lien avec le module [Diviser pour régner](../../NSITerm/ALGO/C10C1.md) du chapitre X.

Bonne grimpe !
