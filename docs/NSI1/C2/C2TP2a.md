---
pdf: true
---

# 🧪 TP ASCII Art (séance 1) – Dessiner des carrés

!!! abstract "Programme"
    | Contenus | Capacités attendues | Commentaires |
    |---|---|---|
    | Constructions élémentaires | Mettre en évidence un corpus de constructions élémentaires. | Séquences, affectation, conditionnelles, boucles bornées, boucles non bornées, appels de fonction. |
    | Mise au point de programmes | Utiliser des jeux de tests. | L'importance de la qualité et du nombre des tests est mise en évidence. |

!!! abstract "À la fin de ce TP, je sais…"
    1. **Construire** une chaîne de caractères ligne par ligne avec une boucle.
    2. **Utiliser** une fonction dont je lis seulement la spécification.
    3. **Décomposer** un dessin en lignes produites par des fonctions plus simples.

**Durée** : 1 h 30. **Prérequis** : cours [C2C1](C2C1.md) et cours [C2C2](C2C2.md), sections 1 à 4.

L'*ASCII Art* consiste à dessiner avec les caractères du clavier. On commence par des carrés. Ce TP est un **entraînement** : la méthode de la partie 4 servira pour le TP noté de la séance 2, où l'on dessine un sapin. Dans tout le TP, les fonctions **renvoient** une chaîne de caractères ; c'est `print` qui l'affiche ensuite.

## 0. 🔎 Activité d'amorce

| Écriture | Effet | Exemple | Valeur |
|---|---|---|---|
| `+` | met deux chaînes bout à bout (**concaténation**) | `"ab" + "cd"` | `"abcd"` |
| `*` | répète une chaîne | `"ab" * 3` | `"ababab"` |
| `"\n"` | passe à la ligne | `"ab\ncd"` | `ab` et `cd` sur deux lignes |

!!! question "À faire"
    1. Sans machine, écrire ce qu'affiche ce programme. Vérifier ensuite.

        ```python
        ligne = "<>" * 3 + "\n" + "-" * 6
        print(ligne)
        ```

    2. Compléter ce programme pour qu'il affiche 4 lignes formées chacune de 5 étoiles.

        ```python
        dessin = ""
        for i in range(...):
            dessin = dessin + ... + "\n"
        print(dessin)
        ```

## 1. 🧱 Trois fonctions fournies

Pour que le dessin ait l'air carré, on sépare les `X` par un espace. Chaque case du dessin occupe donc **deux caractères** : `"X "` si elle est pleine, `"  "` (deux espaces) si elle est vide.

Voici la spécification de trois fonctions, déjà écrites dans les éditeurs de ce TP.

| Fonction | Précondition | Valeur renvoyée : une ligne de `n` cases… |
|---|---|---|
| `ligne_pleine(n)` | `n >= 1` | toutes pleines |
| `ligne_creuse(n)` | `n >= 2` | pleines aux deux extrémités, vides ailleurs |
| `ligne_bord_droit(n)` | `n >= 1` | vides, sauf la dernière |

```pycon
>>> print(ligne_pleine(5))
X X X X X 
>>> print(ligne_creuse(5))
X       X 
>>> print(ligne_bord_droit(5))
        X 
```

!!! question "À faire"
    1. Combien de caractères la chaîne `ligne_pleine(5)` contient-elle ? Vérifier avec la fonction `len`.
    2. Pourquoi `ligne_creuse` a-t-elle pour précondition `n >= 2`, et non `n >= 1` ?

## 2. 🔲 Le carré

`carre(7)` renvoie ce dessin :

```text
X X X X X X X
X           X
X           X
X           X
X           X
X           X
X X X X X X X
```

!!! question "À faire"
    1. Quelle fonction donne la première ligne ? la dernière ? les autres ?
    2. Pour un carré de côté `c`, combien y a-t-il de lignes **entre** la première et la dernière ?
    3. Compléter la fonction `carre`, puis la valider.

{{ IDE('NSI1C2/carre', MAX=10) }}

## 3. ➕ Le carré et sa croix

`carre_croix(7)` renvoie ce dessin. Le côté `c` doit être impair.

```text
X X X X X X X
X     X     X
X     X     X
X X X X X X X
X     X     X
X     X     X
X X X X X X X
```

!!! question "À faire"
    1. Pourquoi le côté doit-il être impair ?
    2. La deuxième ligne est formée de `ligne_creuse(4)` suivie de `ligne_bord_droit(3)`. Pour un côté `c` quelconque, 4 devient `(c + 1) // 2`. Que devient 3 ?
    3. Compléter la fonction `carre_croix`, puis la valider. Que teste la condition du `if` ?

{{ IDE('NSI1C2/carre_croix', MAX=10) }}

## 4. 📐 Le carré et sa diagonale

`diagonale_gauche(9)` renvoie le dessin représenté par cette grille. On numérote les lignes à partir de 0.

![Grille du dessin diagonale_gauche(9) : 9 lignes de 9 cases. Les lignes 0 et 8 sont blanches et remplies de X. Dans les lignes 1, 2, 3 et 7, les cases bleues, à gauche, commencent et finissent par un X ; les cases orange, à droite, sont vides sauf la dernière, qui contient un X. La ligne 1 a 2 cases bleues et 7 cases orange, la ligne 7 a 8 cases bleues et 1 case orange. Entre des pointillés, une ligne notée i est formée d'une bande bleue et d'une bande orange, marquées chacune d'un point d'interrogation. Légende : bleu, cases de ligne_creuse ; orange, cases de ligne_bord_droit.](img/grille_diagonale_ligne_i.svg)

Chaque case de la grille représente **deux caractères** : `"X "` ou deux espaces. Les cases qui contiennent un `X` comptent aussi.

!!! question "À faire"
    1. Recopier et compléter le tableau, en comptant les cases de la grille. Pour la ligne `i`, trouver le calcul.

        | Ligne | Cases bleues (`ligne_creuse`) | Cases orange (`ligne_bord_droit`) | Total |
        |---|---|---|---|
        | 1 | 2 | 7 | 9 |
        | 2 | | | |
        | 3 | | | |
        | `i` | `i + ...` | `8 - ...` | 9 |

    2. Vérifier les deux calculs avec la ligne `i = 7`.
    3. Pour un carré de côté `c`, le total n'est plus 9 mais `c`. Le nombre de cases bleues change-t-il ? Compléter le nombre de cases orange : `c - ... - i`.
    4. Compléter la fonction `diagonale_gauche`, puis la valider. Pourquoi la boucle ne traite-t-elle ni la ligne 0, ni la dernière ?

{{ IDE('NSI1C2/diagonale_gauche', MAX=10) }}

!!! tip "Méthode : trouver la formule de la ligne `i`"
    1. Dessiner un cas précis sur une grille et compter les cases des premières lignes.
    2. Chercher ce qui change quand `i` augmente de 1, puis écrire le calcul pour la ligne `i`.
    3. Vérifier le calcul avec la dernière ligne.
    4. Remplacer la taille choisie par la variable : ici, `c` à la place de 9.

## 5. 🧠 Synthèse

!!! question "À faire"
    Répondre par une phrase à chaque question.

    1. Pourquoi a-t-on écrit trois fonctions pour les lignes, au lieu de recopier leur code dans chaque dessin ?
    2. Quelles constructions élémentaires a-t-on utilisées dans `carre_croix` ?

## ⭐ Prolongement : autres figures

Écrire les fonctions qui renvoient les figures suivantes, en réutilisant les trois fonctions fournies.

=== "diagonale_droite(7)"

    ```text
    X X X X X X X
    X         X X
    X       X   X
    X     X     X
    X   X       X
    X X         X
    X X X X X X X
    ```

=== "triangle(7)"

    ```text
          X
        X   X
      X       X
    X X X X X X X
    ```

Pour `triangle`, le paramètre est le nombre de cases de la base ; il doit être impair.
