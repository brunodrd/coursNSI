---
pdf: true
---

# TP : de la logique au calcul

!!! abstract "Objectifs du TP"
    - Construire des circuits à partir d'une expression ou d'un cahier des charges.
    - Découvrir le **ou exclusif** (xor) et les **lois de De Morgan**.
    - Construire un circuit qui **additionne** des nombres.
    - Comprendre l'**évaluation séquentielle** de `and` et `or` en Python.

!!! tip "Le simulateur"
    Les simulateurs de cette page sont aussi accessibles en plein écran sur [logic.modulo-info.ch](https://logic.modulo-info.ch/).  
    Glissez les composants depuis la liste de gauche, reliez-les en tirant un fil d'une sortie vers une entrée. Un fil coloré transporte un 1, un fil noir un 0.  
    ⚠️ Rien n'est sauvegardé : utilisez le bouton **Télécharger** pour conserver un circuit.

## Partie A : l'éclairage de l'escalier

Dans une cage d'escalier, la lampe peut être commandée par deux interrupteurs, l'un en bas (`a`), l'autre en haut (`b`). Au départ, les deux interrupteurs sont à 0 et la lampe est éteinte. **Basculer l'un ou l'autre des interrupteurs change l'état de la lampe.**

1. Dressez la table de vérité de la lampe `L` en fonction de `a` et `b`.
2. Complétez la phrase : « la lampe est allumée si et seulement si … ».
3. Comparez avec la table de `a or b`. Quelle est la différence ? Faites le lien avec le « fromage ou dessert » de la séance précédente.
4. Écrivez une expression de `L` utilisant uniquement `and`, `or` et `not`.  
   *Aide : repérez les lignes où `L` vaut 1 et décrivez chacune d'elles avec un `and`.*
5. Construisez le circuit correspondant et vérifiez qu'il respecte votre table.

<iframe style="width: 100%; height: 450px; border: 0" src="https://logic.modulo-info.ch/?showonly=in,out,and,or,not"></iframe>

!!! note "Définition : le ou exclusif"
    Le **ou exclusif**, noté **xor** ($\oplus$), est vrai si **une seule** des deux entrées est vraie, c'est-à-dire si elles sont **différentes**.

    | a | b | a xor b |
    |:-:|:-:|:-------:|
    | 0 | 0 | 0       |
    | 0 | 1 | 1       |
    | 1 | 0 | 1       |
    | 1 | 1 | 0       |

    `a xor b` est équivalent à `(a and not b) or (not a and b)`.  
    Il existe une porte dédiée : ![ouex](img/ouex.svg)

    En Python, il n'existe pas d'opérateur `xor` comparable à `and`, `or` et `not`.  
    Mais `a xor b` est vrai exactement quand `a` et `b` sont **différents**. Si `a` et `b` valent `True` ou `False`, on peut donc l'obtenir avec la comparaison `a != b` :

    ```python
    a = True
    b = False
    print(a != b)   # True, comme a xor b
    ```

    ⚠️ Cette astuce ne vaut que pour des booléens. Avec d'autres valeurs, `!=` compare simplement les valeurs : `2 != 3` vaut `True` parce que 2 et 3 sont différents, pas parce qu'il s'agirait d'un « ou exclusif ».

## Partie B : les lois de De Morgan

1. Dressez la table de vérité de `not (a or b)`.
2. Construisez le circuit dans le simulateur ci-dessous.
3. **Dans le même simulateur**, construisez à côté le circuit de `(not a) and (not b)`. Comparez les deux lampes pour toutes les combinaisons. Que constatez-vous ?
4. Cherchez de même une expression équivalente à `not (a and b)` qui utilise `or`. Vérifiez par un circuit.

<iframe style="width: 100%; height: 450px; border: 0" src="https://logic.modulo-info.ch/?showonly=in,out,and,or,not"></iframe>

!!! note "Propriété : les lois de De Morgan"
    Deux expressions sont **équivalentes** si elles ont la même table de vérité.

    - `not (a or b)` est équivalent à `(not a) and (not b)`
    - `not (a and b)` est équivalent à `(not a) or (not b)`

    Exemple : « il ne pleut pas et il ne neige pas » veut dire la même chose que « il n'est pas vrai qu'il pleut ou qu'il neige ».

## Partie C : faire calculer les portes logiques

### C.1 Le demi-additionneur

On veut additionner deux nombres `A` et `B` qui ne peuvent valoir que **0 ou 1**.

!!! info "Compter avec seulement deux chiffres"
    En décimal, on dispose de dix chiffres (0 à 9). Quand on calcule 9 + 1, le résultat ne tient pas sur un seul chiffre : on **pose 0 et on retient 1**, ce qui donne 10.

    Si on ne dispose que des chiffres 0 et 1, le même phénomène se produit dès 1 + 1 : on pose 0 et on retient 1. Le résultat s'écrit donc **10** (« un, zéro »), et il vaut bien deux.

Le résultat peut donc nécessiter deux chiffres : le chiffre posé `S` (la somme) et la retenue `R`.

1. Complétez la table d'addition :

    | A | B | A + B (avec des 0 et des 1) | R | S |
    |:-:|:-:|:----------------:|:-:|:-:|
    | 0 | 0 |                  |   |   |
    | 0 | 1 |                  |   |   |
    | 1 | 0 |                  |   |   |
    | 1 | 1 | 10               |   |   |

2. Reconnaissez-vous la table de `S` ? celle de `R` ? Écrivez leurs expressions.
3. Construisez le demi-additionneur (deux entrées, deux sorties) et testez-le.
4. En notation booléenne, on écrit parfois `or` avec le signe +, et alors 1 + 1 = 1. Pourquoi ne peut-on pas utiliser une simple porte `or` pour faire l'addition ?

<iframe style="width: 100%; height: 450px; border: 0" src="https://logic.modulo-info.ch/?showonly=in,out,and,or,not,xor"></iframe>

### C.2 L'additionneur complet

Pour additionner des nombres de plusieurs chiffres, on procède comme pour une addition posée : chaque colonne doit tenir compte de la **retenue** venue de la colonne de droite. On additionne alors **trois** chiffres `A`, `B` et `Rin`, qui valent chacun 0 ou 1.

1. Combien de lignes a la table de vérité ? Dressez-la (sorties `S` et `Rout`).
2. Construisez l'additionneur complet avec **deux demi-additionneurs** et une porte `or`.  
   *Aide : additionnez d'abord `A` et `B`, puis ajoutez `Rin` au résultat. Il y a une retenue finale si l'une des deux additions en a produit une.*
3. Vérifiez votre circuit sur les 8 combinaisons.

<iframe style="width: 100%; height: 500px; border: 0" src="https://logic.modulo-info.ch/?showonly=in,out,and,or,not,xor"></iframe>

### C.3 Bonus : additionner deux nombres de 4 chiffres

Le simulateur propose un composant **additionneur complet** tout fait. Ouvrez le [simulateur complet](https://logic.modulo-info.ch/) dans un nouvel onglet.

1. En chaînant 4 additionneurs complets, construisez un circuit qui additionne deux nombres écrits avec 4 chiffres 0 ou 1. Placez un afficheur décimal en sortie pour lire le résultat.
2. Posez à la main l'addition 0101 + 0011, puis vérifiez avec votre circuit.
3. Faites de même avec 1011 + 0110. Que vaut la dernière retenue ? Que se passe-t-il si l'on ne dispose que de 4 chiffres pour écrire le résultat ?

## Partie D : les booléens en Python

### D.1 Afficher une table de vérité

Le programme suivant affiche la table de vérité de la fonction `f` :

```python
def f(a, b):
    return a and not b      # expression à modifier

print("a b | f")
for a in (False, True):
    for b in (False, True):
        print(int(a), int(b), "|", int(f(a, b)))
```

1. Exécutez-le et vérifiez le résultat à la main.
2. Modifiez `f` pour vérifier vos réponses des parties A et B (xor, lois de De Morgan).
3. Pourquoi ce programme **prouve**-t-il une équivalence, et ne se contente-t-il pas de la vérifier sur quelques exemples ?

### D.2 Année bissextile

Une année est bissextile si elle est divisible par 4 mais pas par 100, ou si elle est divisible par 400.

Écrivez une fonction `est_bissextile(annee)` qui renvoie un booléen, puis vérifiez-la :

```python
assert est_bissextile(2024) == True
assert est_bissextile(1900) == False
assert est_bissextile(2000) == True
assert est_bissextile(2026) == False
```

### D.3 L'ordre compte !

Avant d'exécuter chaque ligne, **prédisez** ce qu'elle va afficher. Puis vérifiez.

```python
x = 0
print(x != 0 and 10 / x > 1)
print(10 / x > 1 and x != 0)
```

```python
mot = "NSI"
i = 3
print(i < len(mot) and mot[i] == "I")
print(mot[i] == "I" and i < len(mot))
```

*Aide : `mot[i]` est le caractère d'indice `i` de la chaîne `mot`, en comptant à partir de 0 (cours [C2C1](../C2/C2C1.md), section 2.4).*

1. Dans chaque cas, pourquoi une ligne fonctionne-t-elle et pas l'autre ?
2. Complétez : « dans `x and y`, Python n'évalue `y` que si … » ; « dans `x or y`, Python n'évalue `y` que si … ».

!!! note "Propriété : évaluation séquentielle"
    Python évalue `and` et `or` **de gauche à droite** et s'arrête dès que le résultat est connu :

    - dans `x and y`, `y` n'est évalué que si `x` est vrai ;
    - dans `x or y`, `y` n'est évalué que si `x` est faux.

    On s'en sert pour **protéger** une opération risquée en plaçant le test en premier : `i < len(mot) and mot[i] == "I"`.

## Défi : la porte mystère à 3 entrées

[Ce circuit](https://logic.modulo-info.ch/?mode=tryout&data=N4KABGBEBukFxgEwBpxQJYDt5gNrEgAcB7AZx1wFYAGZMAFmoF07J0ATHWqaAQwBsuAXzoES5BFW4AOZqw44AjKz6CE1EWDFkKNOosRyMnBCh4DhLNJGIBXAC4VtEvIll1ZLYzgDsQqxCQAOa89gCmLviQ9gCehGE4kAAaAPIASgDMkKziFIruYJ7y2JIZdPR0lF42DjgAbKykABbEAO4AgqQAqpgA1phtJWD2AE62Yf6oga3oIxEUuNwZXrjKDCtmVXS4DWA+TEwgQkA) contient une porte à 3 entrées dont le type est masqué. Retrouvez sa table de vérité, puis décrivez en une phrase quand sa sortie vaut 1.
