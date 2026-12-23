# 🧪 Projet de fin d'année – Puissance 4

!!! abstract "Programme"
    | Contenus | Capacités attendues | Commentaires |
    |---|---|---|
    | Tableau indexé, tableau donné en compréhension | Utiliser des tableaux de tableaux pour représenter des matrices : notation `a[i][j]`. Itérer sur les éléments d'un tableau. | Seuls les tableaux dont les éléments sont du même type sont présentés. Aucune connaissance des tranches (*slices*) n'est exigible. L'aspect dynamique des tableaux de Python n'est pas évoqué. |
    | Spécification | Prototyper une fonction. Décrire les préconditions sur les arguments. Décrire des postconditions sur les résultats. | Des assertions peuvent être utilisées pour garantir des préconditions ou des postconditions. |
    | Mise au point de programmes | Utiliser des jeux de tests. | L'importance de la qualité et du nombre des tests est mise en évidence. Le succès d'un jeu de tests ne garantit pas la correction d'un programme. |

    Extrait du programme de première (rubriques « Représentation des données : types construits » et « Langages et programmation »). Ce projet relève aussi de la démarche de projet, conduite « par des groupes de deux à quatre élèves » avec « des points d'étape ». Le programme cite parmi les exemples « un programme de jeu de stratégie ».

!!! abstract "À la fin de ce projet, je sais…"
    1. **Représenter** une grille de jeu par un tableau de tableaux.
    2. **Écrire** des fonctions qui respectent une spécification, et les **tester** avec des assertions.
    3. **Parcourir** une grille en ligne, en colonne et en diagonale, sans sortir de ses limites.
    4. **Répartir** le travail dans un groupe et **assembler** les fonctions de chacun.
    5. **Présenter** un programme à l'oral et **justifier** ses choix.

| | |
|---|---|
| **Groupes** | de 2 à 4 élèves |
| **Durée indicative** | 10 h en classe, sur trois semaines environ, avec 3 points d'étape |
| **Prérequis** | tableaux de tableaux (cours [C5C3](../C5/C5C3.md)) ; fonctions et tests (cours [C2C2](../C2/C2C2.md)) ; expressions booléennes (cours [C4C1](../C4/C4C1.md)) |
| **À rendre** | le programme `puissance4.py`, avec ses tests, et le journal de bord du groupe |

## 1. 📜 Les règles du jeu

[Puissance 4](https://fr.wikipedia.org/wiki/Puissance_4) est un jeu de stratégie à deux joueurs, commercialisé pour la première fois en 1974 par la société Milton Bradley. Le but est d'aligner quatre jetons de sa couleur sur une grille verticale de 6 lignes et 7 colonnes.

1. Chaque joueur dispose de 21 jetons d'une couleur : rouge pour l'un, jaune pour l'autre. Les rouges commencent.
2. Chacun à son tour, les joueurs choisissent une colonne et y glissent un jeton. Le jeton tombe jusqu'à la case libre la plus basse de cette colonne.
3. On ne peut pas jouer dans une colonne pleine.
4. Le premier joueur qui aligne au moins quatre jetons de sa couleur, à la suite, **gagne**. L'alignement peut être horizontal, vertical ou diagonal.
5. Si la grille est pleine et que personne n'a gagné, la partie est **nulle**.

## 2. 📚 La grille en Python

Le jeu se déroule dans la console. On représente la grille par un tableau de 6 lignes, dont chaque ligne est un tableau de 7 entiers. Le codage choisi est le suivant : `0` pour une case vide, `1` pour un jeton rouge, `2` pour un jeton jaune.

Voici une partie en cours, après 14 coups. Les indices de ligne et de colonne sont ceux du tableau Python : la ligne d'indice 0 est **en haut**, la ligne d'indice 5 est **en bas**.

![Grille de Puissance 4 de 6 lignes et 7 colonnes. Les indices de colonne, de 0 à 6, sont écrits au-dessus, et les indices de ligne, de 0 à 5, à gauche, de haut en bas. Les lignes 0 et 1 sont vides. Ligne 2 : un jeton jaune en colonne 2. Ligne 3 : rouge en colonne 2, jaune en colonne 3, rouge en colonne 4. Ligne 4 : jaune en colonne 1, rouge en colonnes 2 et 3, jaune en colonne 4. Ligne 5 : rouge en colonne 0, jaune en colonnes 1, 2 et 3, rouge en colonnes 4 et 5. Les autres cases sont vides. Une légende rappelle le codage : 0 pour une case vide, 1 pour un jeton rouge, 2 pour un jeton jaune.](img/puissance4_grille.svg)

Cette grille s'écrit en Python :

```python
exemple = [[0, 0, 0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0, 0, 0],
           [0, 0, 2, 0, 0, 0, 0],
           [0, 0, 1, 2, 1, 0, 0],
           [0, 2, 1, 1, 2, 0, 0],
           [1, 2, 2, 2, 1, 1, 0]]
```

La case de la ligne `i` et de la colonne `j` s'écrit `exemple[i][j]`. Par exemple, `exemple[3][2]` vaut 1 : c'est un jeton rouge.

!!! question "À faire : lire la grille"
    1. Que valent `exemple[2][2]`, `exemple[5][6]` et `exemple[4][1]` ?
    2. Le joueur rouge joue dans la colonne 1. Dans quelle case tombe le jeton ? Écrire l'instruction qui modifie le tableau.
    3. Le joueur jaune a trois jetons alignés en diagonale. Donner leurs indices. Que remarque-t-on sur ces indices ?

??? success "Réponse"
    1. `2` (jaune), `0` (case vide), `2` (jaune).
    2. Les cases des lignes 5 et 4 sont prises : le jeton tombe à la ligne 3. On écrit `exemple[3][1] = 1`.
    3. Les cases `[2][2]`, `[3][3]` et `[4][4]`. D'une case à la suivante, l'indice de ligne et l'indice de colonne augmentent tous les deux de 1.

!!! warning "Attention : « plus bas » veut dire « indice plus grand »"
    Les lignes sont numérotées de haut en bas. Quand un jeton tombe, l'indice de sa ligne **augmente**. La case la plus basse de la colonne `j` est `grille[5][j]`.

## 3. 🧩 Le découpage en fonctions

C'est un projet important : on le découpe en fonctions, réparties en trois étapes. Dans toutes les fonctions, `tab` désigne la grille et `joueur` vaut 1 (rouge) ou 2 (jaune).

| Fonction | Rôle | Étape |
|---|---|---|
| `grille_init()` | renvoie une grille vide | 1 |
| `affiche_grille(tab)` | affiche la grille dans la console | 1 |
| `colonne_libre(tab, colonne)` | indique si on peut jouer dans la colonne | 1 |
| `place_jeton(tab, colonne, joueur)` | fait tomber un jeton dans la colonne | 1 |
| `tour_joueur(tab, joueur)` | demande une colonne au joueur et y place son jeton | 2 |
| `jouer(tab)` | fait jouer les deux joueurs, chacun son tour | 2, puis 3 |
| `horizontale(tab, joueur)` | cherche quatre jetons alignés sur une ligne | 3 |
| `verticale(tab, joueur)` | cherche quatre jetons alignés sur une colonne | 3 |
| `diagonale(tab, joueur)` | cherche quatre jetons alignés sur une diagonale | 3 |
| `gagne(tab, joueur)` | indique si le joueur a gagné | 3 |
| `egalite(tab)` | indique si la partie est nulle | 3 |

## 4. 👥 S'organiser dans le groupe

Les fonctions d'une même étape peuvent être écrites en même temps par des élèves différents, car leur spécification est fixée à l'avance. Chaque fonction a un **auteur**, qui l'écrit et la teste, et un **relecteur**, qui vérifie le code et ajoute un test.

Le groupe tient un **journal de bord**, de quelques lignes par séance : ce qui a été fait et par qui, les difficultés rencontrées, le travail prévu pour la séance suivante.

!!! tip "Méthode : assembler sans tout casser"
    1. Chacun recopie dans son fichier la spécification et les assertions de sa fonction, puis écrit le code.
    2. On ajoute la fonction au fichier commun `puissance4.py` seulement si toutes ses assertions réussissent.
    3. Après chaque ajout, on exécute le fichier commun en entier.

## 5. 🔢 Étape 1 : la grille (3 h)

### 5.1 La fonction `grille_init`

```python
def grille_init():
    """Renvoie une grille vide : un tableau de 6 lignes et 7 colonnes,
    rempli de zéros."""
    ...
```

```python
g = grille_init()
assert len(g) == 6
for ligne in g:
    assert ligne == [0, 0, 0, 0, 0, 0, 0]
g[5][3] = 1
assert g[4][3] == 0, "les lignes ne sont pas indépendantes"
```

??? tip "Coup de pouce : la dernière assertion échoue"
    Si on modifie une ligne et que toutes les autres changent, c'est que la grille contient six fois la **même** ligne. Revoir la construction d'une matrice de taille donnée (cours C5C3, section 3.1).

### 5.2 La fonction `affiche_grille`

```python
def affiche_grille(tab):
    """Affiche la grille dans la console, avec les numéros de colonne.
    Ne modifie pas la grille et ne renvoie rien.

    tab : grille de 6 lignes et 7 colonnes
    """
    ...
```

L'affichage est libre, mais il doit être **lisible** : on distingue au premier coup d'œil les cases vides, les jetons rouges et les jetons jaunes, et on lit les numéros de colonne. Voici un exemple possible pour la grille de la section 2 :

```text
 0 1 2 3 4 5 6
 . . . . . . .
 . . . . . . .
 . . J . . . .
 . . R J R . .
 . J R R J . .
 R J J J R R .
```

Une assertion ne peut pas dire si l'affichage est clair : on le vérifie à l'œil. En revanche, elle peut vérifier que la grille n'a pas été modifiée.

```python
g = grille_init()
g[5][3] = 1
affiche_grille(g)
assert g[5] == [0, 0, 0, 1, 0, 0, 0]
assert g[4] == [0, 0, 0, 0, 0, 0, 0]
```

??? tip "Coup de pouce 1 : l'idée"
    On affiche la grille ligne par ligne. Pour chaque ligne du tableau, on construit une chaîne, vide au départ, à laquelle on ajoute un symbole par case. On l'affiche quand la ligne est terminée.

??? tip "Coup de pouce 2 : choisir le symbole"
    Les valeurs 0, 1 et 2 peuvent servir d'indices. Avec `symboles = ".RJ"`, l'expression `symboles[1]` vaut `"R"`.

### 5.3 La fonction `colonne_libre`

```python
def colonne_libre(tab, colonne):
    """Renvoie True si on peut encore mettre un jeton dans la colonne,
    et False si elle est pleine.

    tab : grille de 6 lignes et 7 colonnes
    colonne : entier compris entre 0 et 6
    """
    ...
```

```python
g = grille_init()
assert colonne_libre(g, 0) == True
for i in range(1, 6):
    g[i][0] = 1
assert colonne_libre(g, 0) == True      # il reste une place, en haut
g[0][0] = 2
assert colonne_libre(g, 0) == False
assert colonne_libre(g, 1) == True      # les autres colonnes sont vides
```

??? tip "Coup de pouce : une seule case à regarder"
    Les jetons s'empilent depuis le bas. La colonne est donc pleine quand sa case la plus **haute** est occupée.

### 5.4 La fonction `place_jeton`

```python
def place_jeton(tab, colonne, joueur):
    """Fait tomber un jeton du joueur dans la colonne : la case libre
    la plus basse prend la valeur joueur.
    Modifie la grille et ne renvoie rien.

    tab : grille de 6 lignes et 7 colonnes
    colonne : entier compris entre 0 et 6 ; cette colonne n'est pas pleine
    joueur : 1 ou 2
    """
    assert colonne_libre(tab, colonne), "colonne pleine"
    ...
```

```python
g = grille_init()
place_jeton(g, 3, 1)
assert g[5][3] == 1
place_jeton(g, 3, 2)
assert g[4][3] == 2     # le deuxième jeton se pose sur le premier
assert g[5][3] == 1     # le premier n'a pas bougé
place_jeton(g, 6, 1)
assert g[5][6] == 1
```

??? tip "Coup de pouce 1 : l'idée"
    On part de la case du bas, à la ligne 5. **Tant que** la case est occupée, on remonte d'une ligne. Quand on s'arrête, la case est libre.

??? tip "Coup de pouce 2 : le code à compléter"
    ```python
    i = 5
    while tab[i][colonne] != ...:
        i = ...
    tab[i][colonne] = ...
    ```

    La précondition garantit que la boucle s'arrête avant de sortir de la grille : il existe au moins une case libre dans la colonne.

!!! question "Point d'étape 1 : la grille"
    Le groupe présente au professeur :

    - les quatre fonctions, qui passent toutes les assertions ;
    - la grille de la section 2, affichée dans la console ;
    - le journal de bord et la répartition des fonctions des étapes suivantes.

## 6. 🎮 Étape 2 : jouer à deux (3 h)

À la fin de cette étape, deux joueurs peuvent remplir la grille chacun leur tour. Le programme ne sait pas encore reconnaître un gagnant.

### 6.1 La fonction `tour_joueur`

```python
def tour_joueur(tab, joueur):
    """Demande au joueur une colonne, jusqu'à obtenir une colonne
    qui existe et qui n'est pas pleine, puis y place son jeton.
    Modifie la grille et ne renvoie rien.

    tab : grille qui a au moins une colonne libre
    joueur : 1 ou 2
    """
    ...
```

Le résultat dépend de ce que tape le joueur. On vérifie donc ce qui doit être vrai **dans tous les cas** : un jeton de plus, et un seul. La fonction suivante, fournie, compte les jetons d'un joueur.

```python
def nb_jetons(tab, joueur):
    """Renvoie le nombre de jetons du joueur dans la grille.

    tab : grille de 6 lignes et 7 colonnes
    joueur : 1 ou 2
    """
    total = 0
    for ligne in tab:
        for case in ligne:
            if case == joueur:
                total = total + 1
    return total
```

```python
g = grille_init()
for i in range(6):
    place_jeton(g, 0, 2)        # la colonne 0 est pleine
tour_joueur(g, 1)
assert nb_jetons(g, 1) == 1
assert nb_jetons(g, 2) == 6
```

Au clavier, on essaie dans l'ordre : une réponse vide, `bonjour`, `9`, `0` (colonne pleine), puis `3`. Seule la dernière réponse doit être acceptée.

??? tip "Coup de pouce 1 : l'idée"
    On ne sait pas combien de fois il faudra poser la question : c'est une boucle `while`. On contrôle la réponse **avant** de la convertir en entier, car `int("bonjour")` arrête le programme.

??? tip "Coup de pouce 2 : la condition"
    Une réponse correcte est une chaîne d'un seul caractère, compris dans `"0123456"`. L'ordre des conditions compte : si la première suffit à refuser la réponse, Python n'évalue pas les suivantes (TP C4TP1, partie D.3).

??? tip "Coup de pouce 3 : le code à compléter"
    ```python
    reponse = input("Colonne (de 0 à 6) : ")
    while (len(reponse) != 1 or reponse not in ...
           or not colonne_libre(tab, int(reponse))):
        print("Colonne inexistante ou pleine.")
        reponse = ...
    place_jeton(tab, ..., joueur)
    ```

### 6.2 La fonction `jouer`, première version

```python
def jouer(tab):
    """Fait jouer les deux joueurs chacun leur tour, en commençant
    par le joueur 1, jusqu'à ce que la grille soit pleine.
    Modifie la grille et ne renvoie rien.

    tab : grille à laquelle il manque un nombre pair de jetons
    """
    ...
```

Avant chaque tour, la fonction affiche la grille et indique à qui c'est de jouer. Remplir 42 cases à la main serait très long : on teste avec une grille presque pleine, dont il ne reste que deux places.

```python
g = [[0, 0, 2, 2, 1, 1, 2],
     [2, 2, 1, 1, 2, 2, 1],
     [1, 1, 2, 2, 1, 1, 2],
     [2, 2, 1, 1, 2, 2, 1],
     [1, 1, 2, 2, 1, 1, 2],
     [2, 2, 1, 1, 2, 2, 1]]
jouer(g)                        # taper 0, puis 1
assert g[0] == [1, 2, 2, 2, 1, 1, 2]
```

Une fois les essais réussis, on supprime du programme ceux de `tour_joueur` et de `jouer`, qui posent des questions, et on garde toutes les autres assertions.

??? tip "Coup de pouce 1 : quand s'arrêter ?"
    La grille est pleine quand elle contient 42 jetons. On peut utiliser `nb_jetons`, ou bien regarder la ligne du haut.

??? tip "Coup de pouce 2 : changer de joueur"
    Il faut passer de 1 à 2, et de 2 à 1. Une conditionnelle convient. On peut aussi remarquer que `3 - joueur` donne toujours l'autre joueur.

!!! question "Point d'étape 2 : une partie à deux, sans gagnant"
    Le groupe présente au professeur :

    - quelques coups d'une partie jouée par deux élèves du groupe ;
    - ce qui se passe quand un joueur tape une réponse incorrecte ou choisit une colonne pleine ;
    - la boucle de `jouer` : pourquoi s'arrête-t-elle toujours ?

    On décide aussi, avec le professeur, si le groupe continue avec le projet complet ou avec une version adaptée.

## 7. 🏆 Étape 3 : reconnaître la victoire (4 h)

Il reste à savoir si un joueur a gagné. On cherche séparément les alignements horizontaux, verticaux et diagonaux, puis on réunit les résultats.

L'idée est la même dans les trois cas : pour chaque case de **départ** possible, on regarde cette case et les trois suivantes. Toute la difficulté est de bien choisir les cases de départ, pour ne pas sortir de la grille.

### 7.1 La fonction `horizontale`

```python
def horizontale(tab, joueur):
    """Renvoie True si le joueur a au moins quatre jetons à la suite
    sur une même ligne, et False sinon.

    tab : grille de 6 lignes et 7 colonnes
    joueur : 1 ou 2
    """
    ...
```

```python
g = grille_init()
assert horizontale(g, 1) == False
for j in range(3, 7):
    g[5][j] = 1                 # quatre jetons, contre le bord droit
assert horizontale(g, 1) == True
assert horizontale(g, 2) == False

g = grille_init()
g[2] = [2, 2, 2, 0, 2, 2, 2]    # six jetons, mais pas quatre à la suite
assert horizontale(g, 2) == False
```

??? tip "Coup de pouce 1 : les cases de départ"
    L'alignement occupe les colonnes `j`, `j + 1`, `j + 2` et `j + 3`. La dernière doit exister : `j + 3` vaut au plus 6. Quelles sont les valeurs possibles de `j` ?

??? tip "Coup de pouce 2 : le code à compléter"
    ```python
    for i in range(6):
        for j in range(...):
            if (tab[i][j] == joueur and tab[i][j + 1] == joueur
                    and ... and ...):
                return True
    return False
    ```

    Attention à l'indentation de `return False` : on ne peut répondre non qu'après avoir examiné **toutes** les cases de départ.

### 7.2 La fonction `verticale`

```python
def verticale(tab, joueur):
    """Renvoie True si le joueur a au moins quatre jetons à la suite
    dans une même colonne, et False sinon.

    tab : grille de 6 lignes et 7 colonnes
    joueur : 1 ou 2
    """
    ...
```

```python
g = grille_init()
assert verticale(g, 2) == False
for i in range(2, 6):
    g[i][6] = 2                 # quatre jetons empilés, en bas à droite
assert verticale(g, 2) == True
assert verticale(g, 1) == False

g = grille_init()
for i in range(3, 6):
    g[i][0] = 1                 # trois jetons seulement
assert verticale(g, 1) == False
```

??? tip "Coup de pouce : adapter la fonction précédente"
    Cette fois, la colonne `j` ne change pas, et les lignes sont `i`, `i + 1`, `i + 2` et `i + 3`. Il y a 6 lignes : quelle est la plus grande valeur possible de `i` ?

### 7.3 La fonction `diagonale`

```python
def diagonale(tab, joueur):
    """Renvoie True si le joueur a au moins quatre jetons à la suite
    sur une diagonale, montante ou descendante, et False sinon.

    tab : grille de 6 lignes et 7 colonnes
    joueur : 1 ou 2
    """
    ...
```

Il y a deux sortes de diagonales, et les tests vérifient les deux, jusque dans les coins de la grille.

```python
g = grille_init()
assert diagonale(g, 1) == False
for k in range(4):
    g[2 + k][3 + k] = 1         # descendante, jusqu'au coin en bas à droite
assert diagonale(g, 1) == True
assert diagonale(g, 2) == False

g = grille_init()
for k in range(4):
    g[5 - k][k] = 2             # montante, depuis le coin en bas à gauche
assert diagonale(g, 2) == True
assert diagonale(g, 1) == False

g = grille_init()
for k in range(3):
    g[k][k] = 1                 # trois jetons seulement
assert diagonale(g, 1) == False
```

??? tip "Coup de pouce 1 : dessiner avant de coder"
    Sur une feuille quadrillée de 6 lignes et 7 colonnes, tracer une diagonale descendante de quatre cases, puis une montante. Noter les indices de chaque case. Comment changent `i` et `j` d'une case à la suivante ?

??? tip "Coup de pouce 2 : les quatre cases"
    À partir de la case de départ `tab[i][j]`, on lit de gauche à droite. Dans les deux cas, `j` augmente de 1 à chaque case.

    - Diagonale **descendante** : `i` augmente aussi de 1. Les cases sont `tab[i + k][j + k]`, pour `k` allant de 0 à 3.
    - Diagonale **montante** : `i` diminue de 1. Les cases sont `tab[i - k][j + k]`, pour `k` allant de 0 à 3.

??? tip "Coup de pouce 3 : les cases de départ"
    La quatrième case doit rester dans la grille.

    | Diagonale | Quatrième case | Lignes de départ `i` | Colonnes de départ `j` |
    |---|---|---|---|
    | descendante | `tab[i + 3][j + 3]` | 0, 1, 2 | 0, 1, 2, 3 |
    | montante | `tab[i - 3][j + 3]` | 3, 4, 5 | 0, 1, 2, 3 |

??? tip "Coup de pouce 4 : le code à compléter"
    ```python
    for i in range(3):                  # diagonales descendantes
        for j in range(4):
            if (tab[i][j] == joueur and tab[i + 1][j + 1] == joueur
                    and ... and ...):
                return True
    for i in range(3, 6):               # diagonales montantes
        for j in range(...):
            if ...:
                return True
    return False
    ```

### 7.4 La fonction `gagne`

```python
def gagne(tab, joueur):
    """Renvoie True si le joueur a aligné au moins quatre jetons,
    dans n'importe quelle direction, et False sinon.

    tab : grille de 6 lignes et 7 colonnes
    joueur : 1 ou 2
    """
    ...
```

```python
g = grille_init()
assert gagne(g, 1) == False
for j in range(4):
    g[5][j] = 1                 # alignement horizontal
assert gagne(g, 1) == True
assert gagne(g, 2) == False

g = grille_init()
for i in range(4):
    g[i][2] = 2                 # alignement vertical
assert gagne(g, 2) == True

g = grille_init()
for k in range(4):
    g[k][k] = 1                 # alignement diagonal
assert gagne(g, 1) == True
```

??? tip "Coup de pouce : une seule ligne"
    Le joueur a gagné si l'une **ou** l'autre des trois fonctions précédentes renvoie `True`. On peut renvoyer directement cette expression booléenne.

### 7.5 La fonction `egalite`

```python
def egalite(tab):
    """Renvoie True si la partie est nulle, c'est-à-dire si la grille
    est pleine et qu'aucun joueur n'a gagné, et False sinon.

    tab : grille de 6 lignes et 7 colonnes
    """
    ...
```

```python
assert egalite(grille_init()) == False

nulle = [[1, 1, 2, 2, 1, 1, 2],
         [2, 2, 1, 1, 2, 2, 1],
         [1, 1, 2, 2, 1, 1, 2],
         [2, 2, 1, 1, 2, 2, 1],
         [1, 1, 2, 2, 1, 1, 2],
         [2, 2, 1, 1, 2, 2, 1]]
assert egalite(nulle) == True

nulle[0][0] = 0                 # il reste une place
assert egalite(nulle) == False

g = [[1, 1, 1, 1, 2, 1, 2],     # grille pleine, mais le joueur 1 a gagné
     [2, 2, 1, 1, 2, 2, 1],
     [1, 1, 2, 2, 1, 1, 2],
     [2, 2, 1, 1, 2, 2, 1],
     [1, 1, 2, 2, 1, 1, 2],
     [2, 2, 1, 1, 2, 2, 1]]
assert egalite(g) == False
```

??? tip "Coup de pouce : deux conditions"
    La grille est pleine si aucune colonne n'est libre, ou si elle contient 42 jetons. Il faut **aussi** que ni le joueur 1 ni le joueur 2 n'ait gagné. Le dernier test vérifie ce cas.

### 7.6 La fonction `jouer`, version finale

On complète la fonction `jouer` : après chaque tour, elle vérifie si le joueur a gagné, ou si la partie est nulle. Dans les deux cas, elle affiche la grille et le résultat, et la partie s'arrête. Il faut aussi mettre à jour sa spécification.

On vérifie qu'à la fin d'une partie, l'une des trois situations prévues par les règles est atteinte :

```python
g = grille_init()
jouer(g)
assert gagne(g, 1) or gagne(g, 2) or egalite(g)
```

On joue au moins ces deux parties :

| Colonnes jouées, dans l'ordre | Résultat attendu |
|---|---|
| 0, 1, 0, 1, 0, 1, 0 | le joueur 1 gagne au septième coup (vertical) |
| 0, 1, 1, 2, 3, 2, 2, 3, 3, 6, 3 | le joueur 1 gagne au onzième coup (diagonale) |

??? tip "Coup de pouce : la condition de la boucle"
    Une variable booléenne `fini`, qui vaut `False` au départ, simplifie la boucle : `while not fini:`. Elle passe à `True` quand le joueur qui vient de jouer a gagné, ou quand la partie est nulle. Sinon, on change de joueur.

### 7.7 ⭐ Pour aller plus loin

Ces prolongements sont réservés aux groupes qui ont terminé. Chacun demande de nouvelles fonctions, avec leur spécification et leurs tests.

- Demander le prénom des joueurs, et proposer une revanche à la fin de la partie.
- Jouer contre l'ordinateur, qui choisit une colonne libre au hasard.
- Améliorer l'ordinateur : s'il peut gagner tout de suite, il joue ce coup ; s'il peut empêcher l'adversaire de gagner, il bloque la colonne.

!!! question "Point d'étape 3 : la version finale"
    Le groupe présente son projet en 10 minutes :

    - une partie jouée jusqu'à la victoire ;
    - la fonction `diagonale`, expliquée au tableau ;
    - une difficulté rencontrée, et la façon dont elle a été résolue ;
    - une question individuelle à chaque élève sur le code.

## 8. 🎯 Évaluation

| Critère | Ce qui est attendu | Points |
|---|---|---|
| Étape 1 : la grille | les quatre fonctions passent les tests, l'affichage est lisible | 4 |
| Étape 2 : jouer à deux | les tours alternent, les réponses incorrectes sont refusées | 3 |
| Étape 3 : la victoire | les alignements sont reconnus dans toutes les directions, la partie s'arrête | 5 |
| Lisibilité et tests | spécifications, noms clairs, un test ajouté par le relecteur pour chaque fonction | 2 |
| Travail de groupe | journal de bord tenu, points d'étape préparés, tâches réparties | 2 |
| Oral individuel | chaque élève explique une fonction choisie par le professeur | 2 |
| Maîtrise de la langue | messages affichés, commentaires, journal de bord, présentation orale | 2 |
| **Total** | | **20** |

L'oral est noté pour chaque élève ; les autres critères sont communs au groupe. Un groupe qui s'arrête à l'étape 2 avec un travail soigné peut obtenir une note correcte. Les prolongements ne sont pas nécessaires pour obtenir 20.

## 9. 🧠 Synthèse

!!! abstract "À retenir"
    - Une grille se représente par un tableau de tableaux : `tab[i][j]` désigne la case de la ligne `i` et de la colonne `j`.
    - Pour chercher un alignement, on choisit des cases de départ qui garantissent que l'on ne sort pas de la grille.
    - Une spécification fixée à l'avance permet à plusieurs élèves d'écrire des fonctions en même temps, puis de les assembler.
    - Le succès des tests ne prouve pas que le programme est correct : on choisit des cas limites, comme les bords et les coins.
