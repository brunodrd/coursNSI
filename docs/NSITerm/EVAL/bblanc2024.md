Exercice 1
=========

# Question 1

Si on utilisait un arbre binaire, chaque valeur constiturait un noeud de l'arbre. Or, en examinant les chemins, on se rendrait compte que certains noeuds auraient plusieurs parents (par exemple le **8** en gras). Ceci n'est pas permis dans un arbre binaire ! [Voir ici](https://en.wikipedia.org/wiki/Tree_(data_structure)).

!!! success "Par conséquent ..."
    On n'utilisera pas de structure d'abre binaire pour ce problème.

# Question 2


```python
def parcours_recherche_max(pyramide, i=0, j=0, valeur_chemin=0):
    if i == len(pyramide):
        return valeur_chemin
    else:
        valeur_chemin += pyramide[i][j]
        v1 = parcours_recherche_max(pyramide, i+1, j, valeur_chemin)
        v2 = parcours_recherche_max(pyramide, i+1, j+1, valeur_chemin)
        return max(v1, v2)
```

On effectue une recherche de la valeur maximale d'un chemin dans une pyramide de nombres, de manière **récursive**.  

* Le cas de base correspond à une recherche dans une pyramide de hauteur 1 c'est-à-dire sur la dernière ligne de la pyramide.
* Si on n'y est pas (_sur la dernière ligne_), on effectue une recherche récursive dans une pyramide contenant le sommet courant et située à gauche (_en réalité juste en dessous_) et dans une autre située à droite. On gardera la valeur maximale parmi les résultats de ces deux recherches.

# Question 3

À chaque appel récursif, on utilise la **même liste** pour stocker le chemin (instruction `chemin.append(j)`). Il faudrait éviter d'utiliser `append` et passer une **nouvelle liste** lors des appels récursifs.


```python
def parcours_recherche_max_chemin(pyramide, i=0, j=0, chemin=None, valeur_chemin=0):
    if chemin is None:
        chemin = [0]
    if i == len(pyramide):
        return valeur_chemin, chemin
    else:
        valeur_chemin += pyramide[i][j]
        chemin.append(j) # /!\ Problème ici !!!!!
        v1 = parcours_recherche_max_chemin(pyramide, i+1, j, chemin, valeur_chemin)
        v2 = parcours_recherche_max_chemin(pyramide, i+1, j+1, chemin, valeur_chemin)
        return max(v1, v2)
```


```python
pyramide = [[5],
[8, 2],
[7, 4, 9],
[1, 6, 3, 5],
[3, 4, 7, 8, 2],
[8, 5, 2, 1, 9, 4]]
print(parcours_recherche_max_chemin(pyramide))
```

    (38, [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 2, 1, 1, 1, 2, 2, 2, 3, 1, 1, 1, 1, 2, 2, 2, 3, 2, 2, 2, 3, 3, 3, 4, 1, 1, 1, 1, 1, 2, 2, 2, 3, 2, 2, 2, 3, 3, 3, 4, 2, 2, 2, 2, 3, 3, 3, 4, 3, 3, 3, 4, 4, 4, 5])


!!! bug "Erreur"
    La ligne 3 de l'énoncé distribué est fausse et est corrigée ci-dessous.


```python
def parcours_recherche_max_chemin(pyramide, i=0, j=0, chemin=None, valeur_chemin=0):
    if chemin is None:
        chemin = []
    if i == len(pyramide):
        return valeur_chemin, chemin
    else:
        valeur_chemin += pyramide[i][j]
        chemin_courant = [noeud for noeud in chemin]
        chemin_courant.append(j)
        v1 = parcours_recherche_max_chemin(pyramide, i+1, j, chemin_courant, valeur_chemin)
        v2 = parcours_recherche_max_chemin(pyramide, i+1, j+1, chemin_courant, valeur_chemin)
        return max(v1, v2)
```


```python
print(parcours_recherche_max_chemin(pyramide))
```

    (38, [0, 1, 2, 3, 3, 4])


# Question 4

À chaque *niveau* et **pour chaque noeud**, on aura deux appels récursifs, avec pour conséquence beaucoup de calculs redondants. La complexité est exponentielle. Ainsi, pour une pyramide ayant 64 niveaux, on aurait de l'ordre de $2^{64}$ appels récursifs. C'est juste ... pas possible !!!

# Question 5

La nouvelle pyramide demandée est: 

<figure markdown="span">
  ![Image title](img/q5.png){ width="200" }
  <figcaption>Nouvelle pyramide</figcaption>
</figure>

# Question 6


```python
def pyramide_zeros(n):
    return [[0]*i for i in range(1, n+1)]
```


```python
for ligne in pyramide_zeros(4):
    print(ligne)
```

    [0]
    [0, 0]
    [0, 0, 0]
    [0, 0, 0, 0]


# Question 7

Commençons par préciser l'approche récursive rencontrée au début du problème:

* si on a une pyramide à un seul niveau (dernière ligne), la solution est simple: la valeur maximale du chemin jusqu'à un noeud est la valeur de ce noeud;
* sinon pour chaque noeud d'un niveau, la valeur maximale du chemin est obtenue **en ajoutant la valeur du noeud avec le maximum des valeurs maximales des chemins des deux pyramides situées au dessous à gauche et à droite**;

On a vu que le coût d'une application naïve de cette solution récursive, est prohibitif. Utilisons la programmation dynamique, avec une approche _bottom up_ itérative pour résoudre ce problème.

!!! success "Solution"
    `npyramide[i][j] = pyramide[i][j]` pour tout $j$ avec $i = n-1$ (dernière ligne)
    
    `npyramide[i][j] = pyramide[i][j] + max(npyramide[i+1][j], npyramide[i+1][j+1])` pour tout $i < n-1$ et pour tout $j < i+1$

# Question 8


```python
def construction_pyramide_dynamique(pyramide):
    n = len(pyramide)
    npyramide = pyramide_zeros(n)
    # initialisation de la dernière ligne
    for j in range(n):
        npyramide[n-1][j] = pyramide[n-1][j]
    # On remonte jusqu'à la 1re ligne
    for i in range(n-2, -1, -1):
        for j in range(i+1):
            npyramide[i][j] = pyramide[i][j] + max(npyramide[i+1][j], npyramide[i+1][j+1])
    return npyramide
```


```python
for ligne in construction_pyramide_dynamique(pyramide):
    print(ligne)
```

    [38]
    [32, 33]
    [22, 24, 31]
    [12, 15, 20, 22]
    [11, 9, 9, 17, 11]
    [8, 5, 2, 1, 9, 4]


# Question 9

On parcourt la nouvelle pyramide de haut en bas en choisissant à chaque changement de ligne la case
accessible avec le nombre maximal. On récupère ainsi les valeurs de l’indice de colonne $j$ à chaque
étape du parcours et on peut accéder aux valeurs correspondantes dans la pyramide initiale.


```python
# Non demandé

def chemin_max(pyramide):
    npyramide = construction_pyramide_dynamique(pyramide)
    chemin = [pyramide[0][0]]
    j = 0
    for i in range(1, len(pyramide)):
        if npyramide[i][j] < npyramide[i][j+1]:
            j += 1 # la valeur maximale est à droite
        chemin.append(pyramide[i][j])
    return chemin
```


```python
print(chemin_max(pyramide))
```

    [5, 2, 9, 5, 8, 9]


Exercice 2
=========

## Question 1


```python
def recherche_txt(texte, motif):
    for i in range(len(texte) + 1 - len(motif)):
        j = 0
        while j < len(motif) and texte[i+j] == motif[j]:
            j += 1
        if j == len(motif):
            return i
    return -1
```


```python
recherche_txt("abracadabra", "bra")
```




    1



## Question 2

!!! warning "Dénomination algorithme"
    Attention, à la question 2 il fallait lire *[..] l'algorithme de Boyer-Moore* **Horspool**.
    
L’algorithme de Boyer-Moore Horspool effectue la recherche en commençant par la fin du motif.  

Si le motif fait 10 lettres par exemple, il compare la dernière lettre du motif avec la dixième lettre du texte. 

Si elles coïncident, il va comparer les lettres précédentes, mais si la dixième lettre du texte n’apparait pas dans le motif, alors l’algorithme va sauter les 10 premières lettres. 

Ainsi, avec une comparaison, on a avancé de 10 lettres. La recherche naïve aurait demander 10 comparaisons pour avancer de 10 lettres.

## Question 3

On peut parcourir le texte en commençant par la fin. Il suffit de changer les paramètres de l'objet
`range`:


```python
def recherche_txt(texte, motif):
    for i in range(len(texte) - len(motif), -1, -1):
        j = 0
        while j < len(motif) and texte[i+j] == motif[j]:
            j += 1
        if j == len(motif):
            return i
    return -1
```

---

# Exercice 3

## Question 1

<figure markdown="span">
  ![Image title](img/graph1.svg){ width="480" }
  <figcaption>Graphe pondéré G1</figcaption>
</figure>


## Question 2

Le chemin le plus court entre `A` et `D` est: `A - E - D` avec une distance de 10 km.

## Question 3

$$
\begin{pmatrix}
   0 & 4 & 0 & 0 & 4 & 0 & 0 \\
   4 & 0 & 0 & 0 & 0 & 7 & 5 \\
   0 & 0 & 0 & 4 & 8 & 0 & 0 \\
   0 & 0 & 4 & 0 & 6 & 8 & 0 \\
   4 & 0 & 8 & 6 & 0 & 0 & 0 \\
   0 & 7 & 0 & 8 & 0 & 0 & 3 \\
   0 & 5 & 0 & 0 & 3 & 0 & 0 \\
\end{pmatrix}
$$

## Question 4

Le graphe G2 peut être implémenté avec le dictionnaire suivant:


```python
d = {
    'A':['B', 'C', 'H'],
    'B':['A', 'I'],
    'C':['A', 'D', 'E'],
    'D':['C', 'E'],
    'E':['C', 'D', 'G'],
    'F':['G', 'I'],
    'G':['E', 'F', 'H'],
    'H':['A', 'G', 'I'],
    'I':['B', 'F', 'H']
}
```

## Question 5

Un parcours en largeur à partir de `A` du graphe G2 est:

`A` | `B - C - H` | `D - E - G - I` | `F`

## Données de l'énoncé

Programme p1 développé par CarteMap:

```python
tab_itineraires=[]
def cherche_itineraires(G, start, end, chaine=[]):
    chaine = chaine + [start]
    if start == end:
        return chaine
    for u in G[start]:
        if u not in chaine:
            nchemin = cherche_itineraires(G, u, end, chaine)
            if len(nchemin) != 0:
                tab_itineraires.append(nchemin)
    return []

def itineraires_court(G,dep,arr):
    cherche_itineraires(G, dep, arr)
    tab_court = ...
    mini = float('inf')
    for v in tab_itineraires:
        if len(v) <= ... :
            mini = ...
    for v in tab_itineraires:
        if len(v) == mini:
            tab_court.append(...)
    return tab_court
```

On donne par ailleurs:

```
itineraires_court(G2, 'A', 'F')
>>> [['A', 'B', 'I', 'F'], ['A', 'H', 'G', 'F'], ['A', 'H', 'I', 'F']]
```

## Question 6

La fonction `cherche_itineraires` est une fonction récursive car elle s'appelle elle même à la ligne 8.

## Question 7

La fonction `cherche_itineraires` permet de trouver **tous** les chemins allant de `start` à `end`. 

## Question 8

Le code complet de `itineraires_court` est présenté ci-dessous:


```python
tab_itineraires=[]
def cherche_itineraires(G, start, end, chaine=[]):
    chaine = chaine + [start]
    if start == end:
        return chaine
    for u in G[start]:
        if u not in chaine:
            nchemin = cherche_itineraires(G, u, end, chaine)
            if len(nchemin) != 0:
                tab_itineraires.append(nchemin)
    return []
def itineraires_court(G,dep,arr):
    cherche_itineraires(G, dep, arr)
    tab_court = [] # Code complété
    mini = float('inf')
    for v in tab_itineraires:
        if len(v) <= mini : # Code complété
            mini = len(v) # Code complété
    for v in tab_itineraires:
        if len(v) == mini:
            tab_court.append(v) # Code complété
    return tab_court
```

## Quelques tests

### 1re série de tests

Exécution de p1


```python
itineraires_court(d, 'A', 'E')
```




    [['A', 'C', 'E']]




```python
itineraires_court(d, 'A', 'F')
```




    [['A', 'C', 'E']]



### 2ème série de tests

Exécution de p1


```python
itineraires_court(d, 'A', 'E')
```




    [['A', 'C', 'E']]



Exécution de p1


```python
itineraires_court(d, 'A', 'F')
```




    [['A', 'B', 'I', 'F'], ['A', 'H', 'G', 'F'], ['A', 'H', 'I', 'F']]



## Question 9

On peut, sans prétention, affirmer que les ingénieurs responsables de ce code, ont un niveau très faible &#128540; Cependant, cette réponse n'est certainement pas celle attendue.  

Dans la première série de tests, le résultat est faux. Le problème vient de l'utilisation de la variable `tab_itinéraires`.

!!! warning "Rappels"
    L'utilisation de variables globales est *généralement* une **très très mauvaise idée**. Par ailleurs, même si le problème n'est pas soulevé ici: il **faut proscrire l'utilisation de paramètres optionnels mutables** (`chaine=[]` dans `cherche_itineraires`).
    
Dans la 1re série de tests, après l'exécution de `itineraires_court`, la liste `tab_itineraires` contient un chemin à trois villes. Or, **cette liste non réinitialisée est réutilisée dans le test suivant**.

Le problème semble absent dans la 2ème série de tests car entre les 2 appels à `itineraires_court` la liste `tab_itineraires` a été remise à liste vide.

---

## Question 10

[Voir Cours 4, chapitre XVIII](https://brunodrd.github.io/nsiboisdo/NSITerm/BDD/C8C4.html).

Parmi les raisons, on peut citer:

* la sécurisation des accès;
* la persistance des données notamment en cas de panne;
* la gestion des accès concurrents;
* l'efficacité de traitements des requêtes.

## Question 11

<div>
    ville(<u>(id, int)</u>, (nom, varchar(20)), (num_dep, char(2)), (nombre_hab, int), (superficie, float))
</div>

## Question 12

L'attribut `id_ville` fait référence à une clé primaire présente dans la table `ville`: __c'est une clé étrangère__.

## Question 13

Résultat de requête

```sql
SELECT nom
FROM ville
WHERE num_dep = 74 AND superficie > 70;

Chamonix
```

## Question 14

```sql
SELECT nom
FROM sport
WHERE type = "piscine";
```

## Question 15

```sql
UPDATE sport
SET note = 7
WHERE nom = "Ballon perdus";
```

## Question 16


```sql
INSERT INTO ville
VALUES (8, "Toulouse", "31", 471941, 118);
```

## Question 17

```sql
SELECT sport.nom
FROM sport
JOIN ville ON ville.id = sport.id_ville
WHERE ville.nom = "Annecy";
```

!!! tip "Préfixe"
    On peut lever toute ambiguité sur l'origine d'un attribut en le préfixant du nom de la table.
