---
pdf: true
---

# 📖 Cours Dictionnaires

!!! abstract "Les objectifs du cours"
    
    - **Dictionnaires, index et clé** : *distinguer la recherche d'une valeur dans une liste et dans un dictionnaire* ; *choisir une structure de données adaptée à la situation à modéliser*.
    - **Structures de données, interface et implémentation** : *spécifier une structure de données par son interface* ; *distinguer interface et implémentation* ; *écrire plusieurs implémentations d'une même structure de données*.

    Prérequis : les `dict` Python (classe de première), le cours sur les listes chaînées (C6C1), la programmation objet (chapitre V).

---

## 0. 🔎 Chercher : combien ça coûte ?

On compare trois recherches d'un élément **absent** (le pire cas), pour des tailles `n` qui doublent.

```python
from time import perf_counter


def duree_recherche(x, collection):
    """Renvoie la durée de 200 tests « x in collection »."""
    debut = perf_counter()
    for _ in range(200):
        trouve = x in collection
    return perf_counter() - debut


absent = -1                             # ni clé, ni valeur
for n in [10_000, 20_000, 40_000]:
    T = []                              # tableau : 0, 1, ..., n-1
    D = {}                              # dictionnaire : i -> i
    for i in range(n):
        T.append(i)
        D[i] = i
    print(n,
          duree_recherche(absent, T),           # valeur dans un tableau
          duree_recherche(absent, D),           # clé dans un dictionnaire
          duree_recherche(absent, D.values()))  # valeur dans un dictionnaire
```

!!! question "À faire"
    1. Exécuter le programme et relever les durées, en secondes. Python peut afficher une très petite durée en notation scientifique : `9e-06` signifie $9 \times 10^{-6}$ s.
    2. Quand `n` double, par combien est multipliée chacune des trois durées ?
    3. `absent in D` et `absent in D.values()` portent sur le **même** dictionnaire. Pourquoi leurs durées sont-elles si différentes, à votre avis ?

??? success "Ce qu'il faut en retenir"
    - Chercher une valeur dans un tableau impose de le parcourir : la durée **double** quand `n` double. Le coût est en $\mathcal{O}(n)$.
    - Chercher une **clé** dans un dictionnaire prend un temps qui **ne dépend presque pas** de `n` : on dit que le coût est constant **en moyenne**, en $\mathcal{O}(1)$.
    - Chercher une **valeur** dans un dictionnaire impose, comme pour le tableau, de tout parcourir : $\mathcal{O}(n)$.

    👉 Un dictionnaire n'est rapide que pour retrouver une valeur **à partir de sa clé**. Ce cours explique pourquoi.

---

## 1. 📚 Le type abstrait Dictionnaire

### 1.1 Définition

!!! note "Définition"
    Un **dictionnaire** (ou **tableau associatif**) est un ensemble de couples **(clé, valeur)** dans lequel **chaque clé apparaît au plus une fois**. On accède à une valeur par sa clé.

Le dictionnaire généralise le tableau. Dans un tableau, on accède à une valeur par son **indice**, un entier entre $0$ et $n-1$ imposé par la position de la case. Dans un dictionnaire, on accède à une valeur par une **clé** qu'on choisit librement : une chaîne, un nombre, un couple…

![À gauche, un tableau (list Python) de quatre cases numérotées 0 à 3 contenant 12, 11, 13.1 et 10.5 : notes[3] vaut 10.5. À droite, un dictionnaire (dict Python) associant les clés 'Durand', 'Chen', 'Ahmed' et 'Dupond' aux valeurs 12, 11, 13.1 et 10.5 : notes['Dupond'] vaut 10.5. Les indices sont les entiers 0 à n − 1 ; les clés sont uniques et, en Python, hachables ; les valeurs sont de type quelconque.](img/tableau_dictionnaire.svg)

Les quatre couples du dictionnaire sont dessinés séparément : contrairement aux cases d'un tableau, ils ne sont pas rangés dans un ordre imposé.

!!! warning "Un dictionnaire n'est pas ordonné"
    Au niveau du type abstrait, un dictionnaire n'a **pas d'ordre** : c'est un ensemble de couples. En Python, depuis la version 3.7, un `dict` conserve l'ordre d'insertion de ses clés, mais c'est une propriété de **l'implémentation Python**, pas du type abstrait. Un algorithme sur les dictionnaires ne doit pas en dépendre.

*Exemples d'utilisation* : un annuaire (nom ↦ numéro de téléphone), le décompte des mots d'un texte (mot ↦ nombre d'apparitions), un lexique (mot français ↦ mot créole), les notes d'une classe (nom ↦ moyenne).

### 1.2 Interface

| Opération          | Rôle                                                   | Précondition    |
| ------------------ | ------------------------------------------------------ | --------------- |
| `dico_vide()`      | renvoie un dictionnaire vide                           | —               |
| `contient(D, c)`   | renvoie `True` si la clé `c` est présente dans `D`     | —               |
| `valeur(D, c)`     | renvoie la valeur associée à la clé `c`                | `c` présente    |
| `ajouter(D, c, v)` | ajoute le couple `(c, v)` à `D`                        | `c` absente     |
| `modifier(D, c, v)`| associe la nouvelle valeur `v` à la clé `c`            | `c` présente    |
| `supprimer(D, c)`  | retire de `D` la clé `c` et sa valeur                  | `c` présente    |
| `cles(D)`          | renvoie les clés de `D`, dans un ordre quelconque      | —               |

!!! warning "Un type abstrait mutable"
    Les opérations `ajouter`, `modifier` et `supprimer` **modifient** le dictionnaire `D` ; elles ne renvoient rien. C'est le même choix que pour la pile et la file du chapitre IV, et le contraire de l'interface du TAD Liste (C6C1), où `cons` et `queue` renvoient une nouvelle liste.

??? tip "Pourquoi une opération `contient` ?"
    On pourrait imaginer que `valeur(D, c)` renvoie `None` quand la clé est absente. Mais alors, comment distinguer une clé absente d'une clé **présente** dont la valeur est `None` ? Avec une précondition sur `valeur` et une opération `contient`, il n'y a plus d'ambiguïté : on vérifie d'abord, puis on lit.

### 1.3 Interface et implémentation : trois niveaux

On retrouve les trois niveaux des chapitres IV et VI :

| Niveau                   | Question                                       | Pour le dictionnaire                                                   |
| ------------------------ | ---------------------------------------------- | ---------------------------------------------------------------------- |
| **TAD**                  | *Que* peut-on faire ?                          | l'interface du 1.2                                                     |
| **Structure de données** | *Comment* range-t-on les couples en mémoire ?  | une liste chaînée de couples (2.1), ou une table de hachage (2.2)      |
| **Implémentation**       | *Comment* écrit-on les opérations en Python ?  | `dico_liste.py` (2.1), le type `dict` de Python (2.2)                  |

### 1.4 Le type `dict` de Python

Python fournit le dictionnaire comme type de base, avec sa propre syntaxe :

| Interface (1.2)    | En Python                    | Remarque                                                      |
| ------------------ | ---------------------------- | ------------------------------------------------------------- |
| `dico_vide()`      | `D = {}`                     |                                                               |
| `contient(D, c)`   | `c in D`                     |                                                               |
| `valeur(D, c)`     | `D[c]`                       | lève une erreur `KeyError` si `c` est absente                 |
| `ajouter(D, c, v)` | `D[c] = v`                   | la même instruction ajoute **ou** modifie : Python ne vérifie pas la précondition |
| `modifier(D, c, v)`| `D[c] = v`                   |                                                               |
| `supprimer(D, c)`  | `del D[c]`                   | lève une erreur `KeyError` si `c` est absente                 |
| `cles(D)`          | `D.keys()` ou `for c in D:`  |                                                               |

Python propose aussi `len(D)` (nombre de couples), `D.values()` (les valeurs), `D.items()` (les couples) et `D.get(c, defaut)`, qui renvoie `defaut` si `c` est absente.

!!! example "Un usage typique : compter des occurrences"
    ```python
    def occurrences(mots):
        """
        Renvoie un dictionnaire associant à chaque mot son nombre d'apparitions.
        """
        compte = {}
        for m in mots:
            if m in compte:
                compte[m] = compte[m] + 1
            else:
                compte[m] = 1
        return compte
    ```

    ```pycon
    >>> occurrences(["le", "chat", "et", "le", "chien"])
    {'le': 2, 'chat': 1, 'et': 1, 'chien': 1}
    ```

    Chaque tour de boucle fait une recherche de **clé**, en $\mathcal{O}(1)$ en moyenne : le comptage de $n$ mots coûte $\mathcal{O}(n)$ en moyenne. Avec un tableau de couples `[mot, nombre]`, chaque recherche coûterait $\mathcal{O}(n)$, et le comptage $\mathcal{O}(n^2)$.

---

## 2. 🔗 Deux implémentations du dictionnaire

### 2.1 🌿 Avec une liste chaînée de couples

On réutilise la classe `Cellule` du cours C6C1 : chaque cellule contient un **couple** `(clé, valeur)`. Comme pour la classe `Liste` (cours C6C1, section 5.2), une classe `Dico` encapsule la référence vers la première cellule, ce qui permet aux opérations de modifier le dictionnaire.

Fichier `dico_liste.py` :

```python
from liste_cellule import Cellule


class Dico:
    """
    Dictionnaire représenté par une liste chaînée de couples (clé, valeur).
    """

    def __init__(self):
        self.tete = None            # référence vers la première cellule


def cellule_de(D, c):
    """Fonction auxiliaire (hors interface) :
    renvoie la cellule de clé c, ou None si c est absente."""
    cel = D.tete
    while cel is not None:
        if cel.valeur[0] == c:
            return cel
        cel = cel.suivant
    return None


def dico_vide():
    return Dico()


def contient(D, c):
    return cellule_de(D, c) is not None


def valeur(D, c):
    cel = cellule_de(D, c)
    assert cel is not None, "clé absente"
    return cel.valeur[1]


def ajouter(D, c, v):
    assert not contient(D, c), "clé déjà présente"
    D.tete = Cellule((c, v), D.tete)          # ajout en tête


def modifier(D, c, v):
    cel = cellule_de(D, c)
    assert cel is not None, "clé absente"
    cel.valeur = (c, v)


def supprimer(D, c):
    assert contient(D, c), "clé absente"
    if D.tete.valeur[0] == c:         # la clé est dans la première cellule
        D.tete = D.tete.suivant
        return
    cel = D.tete
    while cel.suivant.valeur[0] != c: # on s'arrête sur la cellule précédente
        cel = cel.suivant
    cel.suivant = cel.suivant.suivant


def cles(D):
    resultat = []
    cel = D.tete
    while cel is not None:
        resultat.append(cel.valeur[0])
        cel = cel.suivant
    return resultat
```

```pycon
>>> from dico_liste import (dico_vide, contient, valeur, ajouter,
...                         modifier, supprimer, cles)
>>> D = dico_vide()
>>> ajouter(D, 'Durand', 12)
>>> ajouter(D, 'Chen', 11)
>>> valeur(D, 'Chen')
11
>>> contient(D, 'Martin')
False
>>> supprimer(D, 'Durand')
>>> cles(D)
['Chen']
```

!!! note "Complexité"
    Toutes les opérations, sauf `dico_vide`, commencent par chercher la clé en parcourant la liste depuis la tête : elles coûtent $\mathcal{O}(n)$ dans le pire cas pour un dictionnaire de $n$ couples. Même `ajouter` est en $\mathcal{O}(n)$, car il faut vérifier que la clé est absente.

??? info "Les cellules sont modifiées en place"
    `modifier` et `supprimer` changent des cellules existantes. Au cours C6C1 section 5.4, on a vu que c'est dangereux si des cellules sont **partagées**. Ici, elles ne le sont jamais : seule la classe `Dico` y accède.

### 2.2 ⚡ Avec une table de hachage

??? info "Hors programme : pour comprendre, pas à savoir refaire"
    Le programme ne mentionne pas les tables de hachage. Cette partie explique **pourquoi** le `dict` de Python recherche une clé en temps constant en moyenne. Le vocabulaire et le principe sont à comprendre ; ils ne sont pas exigibles à l'examen.

L'implémentation 2.1 est lente parce qu'il faut parcourir **tous** les couples. L'idée d'une table de hachage est de répartir les couples dans $M$ petites listes chaînées, et de savoir **directement** dans laquelle chercher.

- On utilise un **tableau** de $M$ cases. Chaque case contient une liste chaînée de couples (clé, valeur), ou `None` si elle est vide.
- Une **fonction de hachage** associe à chaque clé un indice entre $0$ et $M-1$ : la case où ranger le couple.
- Deux clés différentes peuvent avoir le même indice : c'est une **collision**. Les deux couples sont alors dans la même liste chaînée. On parle de **résolution des collisions par chaînage**.

Voici une fonction de hachage simple pour des clés de type chaîne :

```python
def hachage(cle, M):
    """Renvoie un indice entre 0 et M - 1 pour la chaîne cle."""
    somme = 0
    for car in cle:
        somme = somme + ord(car)
        # ord renvoie le point de code Unicode du caractère
    return somme % M
```

Avec $M = 5$, on range les cinq couples `('Durand', 12)`, `('Chen', 11)`, `('Ahmed', 13.1)`, `('Dupond', 10.5)` et `('Lebon', 14)`, chacun ajouté en tête de la liste de sa case :

![Table de hachage de 5 cases numérotées 0 à 4. La case 0 vaut None. La case 1 référence une liste chaînée de deux cellules : ('Lebon', 14) puis ('Durand', 12), car hachage('Lebon', 5) et hachage('Durand', 5) valent tous deux 1 : c'est une collision. Les cases 2, 3 et 4 référencent chacune une seule cellule : ('Chen', 11), ('Dupond', 10.5) et ('Ahmed', 13.1).](img/table_hachage.svg)

On reconnaît les cellules du cours C6C1 : chaque case du tableau est une liste chaînée, avec une référence vers la cellule suivante et `None` à la fin.

Pour **chercher** une clé `c`, on calcule `i = hachage(c, M)`, puis on ne parcourt **que** la liste de la case `i` :

```python
class Dico:
    def __init__(self, M):
        self.M = M
        self.table = [None] * M     # M cases, toutes vides


def contient(D, c):
    cel = D.table[hachage(c, D.M)]  # on va directement dans la bonne case
    while cel is not None:
        if cel.valeur[0] == c:
            return True
        cel = cel.suivant
    return False
```

**Pourquoi est-ce rapide ?** Si la fonction de hachage répartit bien les $n$ clés, chaque liste contient en moyenne $\frac{n}{M}$ couples. Ce rapport s'appelle le **facteur de charge**. Quand il devient trop grand, on agrandit le tableau (par exemple en doublant $M$) et on range de nouveau tous les couples : la longueur moyenne des listes reste **bornée par une constante**. La recherche d'une clé coûte alors $\mathcal{O}(1)$ en moyenne.

**Et dans le pire cas ?** Si toutes les clés tombent dans la même case, on retrouve une seule liste chaînée de $n$ couples, et la recherche coûte $\mathcal{O}(n)$.

!!! warning "Une fonction de hachage de mauvaise qualité"
    La fonction `hachage` ci-dessus est **rapide** : son coût est proportionnel à la longueur de la clé. Mais elle **répartit mal** les clés :

    - deux anagrammes ont toujours le même indice : `hachage('abc', M)` et `hachage('cab', M)` sont égaux, car l'addition ne tient pas compte de l'ordre des lettres ;
    - pour des mots courts, les sommes restent petites (moins de 1 300 pour un mot de 10 lettres minuscules) : avec $M = 10\,000$, la plupart des cases ne serviront jamais.

    Une bonne fonction de hachage tient compte de la **position** de chaque caractère.

### 2.3 🐍 Les clés d'un `dict` Python

Le type `dict` de Python est une table de hachage. Il utilise la fonction intégrée `hash` pour calculer l'indice d'une clé, puis compare les clés avec `==` pour distinguer celles qui sont en collision.

```pycon
>>> hash(2)
2
>>> hash((2, 3))            # un tuple d'entiers : accepté
8409376899596376432         # (la valeur exacte dépend de la version de Python)
>>> hash([1, 2, 3])
Traceback (most recent call last):
  ...
TypeError: unhashable type: 'list'
```

Une clé doit être **hachable**. Une **liste**, un **dictionnaire** ou un **ensemble** ne peuvent donc pas servir de clé ; une chaîne, un nombre ou un tuple de chaînes et de nombres le peuvent.

!!! warning "Deux clés égales sont la même clé"
    Python garantit que deux objets égaux (`==`) ont le même `hash`. Comme `1 == True`, ce sont deux écritures de la même clé :
    ```pycon
    >>> {1: 'a', True: 'b'}
    {1: 'b'}
    ```
    En revanche, deux objets différents peuvent avoir le même `hash` : c'est une collision.

??? info "Pour aller plus loin"
    - Le `dict` de Python ne résout pas les collisions par chaînage, mais par **adressage ouvert** : si la case est occupée, on essaie une autre case du même tableau, selon une règle fixée.
    - Pour des raisons de sécurité, le `hash` d'une **chaîne** change d'une exécution du programme à l'autre ; celui d'un entier, non.
    - Les objets d'une classe que vous écrivez sont hachables par défaut (`hash(Cellule(1, None))` fonctionne) : ils sont alors comparés par **identité**, c'est-à-dire que deux objets sont égaux seulement s'ils sont le même objet en mémoire.
    - L'agrandissement du tableau coûte $\mathcal{O}(n)$, mais il est rare : en doublant $M$ à chaque fois, le coût moyen d'un ajout sur une longue suite d'ajouts reste constant. On dit que l'ajout est en $\mathcal{O}(1)$ **amorti** (en moyenne), comme `append` pour une `list`.

---

## 3. 🔍 Rechercher une clé ou une valeur ?

C'est la distinction centrale du chapitre.

!!! danger "À ne pas confondre"
    - **Rechercher une clé** dans un dictionnaire (`c in D`, `D[c]`) : $\mathcal{O}(1)$ en moyenne avec une table de hachage. C'est pour cela qu'on utilise un dictionnaire.
    - **Rechercher une valeur** dans un dictionnaire (`v in D.values()`) : il faut examiner tous les couples, $\mathcal{O}(n)$, comme dans un tableau ou une liste chaînée.

Rechercher une valeur dans un dictionnaire, c'est faire un parcours :

```python
def a_pour_valeur(D, v):
    """Renvoie True si l'une des clés de D est associée à la valeur v."""
    for c in D:
        if D[c] == v:
            return True
    return False
```

Si un programme doit souvent retrouver la clé **à partir de la valeur** (par exemple, le nom à partir du numéro de téléphone), on construit un second dictionnaire, dont les clés sont les numéros.

### Tableau comparatif

Pour une collection de $n$ éléments :

| Opération                          | Tableau (`list` Python)  | Liste chaînée     | Dictionnaire (table de hachage)                   |
| ---------------------------------- | ------------------------ | ----------------- | ------------------------------------------------- |
| Accéder à l'élément d'indice $k$   | $\mathcal{O}(1)$         | $\mathcal{O}(k)$  | —                                                 |
| Ajouter en tête                    | $\mathcal{O}(n)$         | $\mathcal{O}(1)$  | —                                                 |
| Ajouter en fin                     | $\mathcal{O}(1)$ amorti  | $\mathcal{O}(n)$  | —                                                 |
| Rechercher une **clé**             | —                        | —                 | $\mathcal{O}(1)$ en moyenne, $\mathcal{O}(n)$ pire cas |
| Ajouter ou supprimer une **clé**   | —                        | —                 | $\mathcal{O}(1)$ amorti, en moyenne               |
| Rechercher une **valeur**          | $\mathcal{O}(n)$         | $\mathcal{O}(n)$  | $\mathcal{O}(n)$                                  |

Le tiret « — » signale une opération qui n'a pas de sens pour la structure : un dictionnaire n'a pas d'indices, un tableau n'a pas de clés.

Les deux implémentations du dictionnaire, comparées :

| Opération                          | Liste chaînée de couples (2.1) | Table de hachage (2.2)        |
| ---------------------------------- | ------------------------------ | ----------------------------- |
| `contient`, `valeur`, `modifier`   | $\mathcal{O}(n)$               | $\mathcal{O}(1)$ en moyenne   |
| `ajouter`, `supprimer`             | $\mathcal{O}(n)$               | $\mathcal{O}(1)$ amorti, en moyenne |

---

## 4. ⚖️ Choisir une structure

!!! question "À faire"
    Pour chaque situation, choisir une structure parmi **tableau**, **liste chaînée**, **pile**, **file** et **dictionnaire**, et justifier en une phrase.

    1. Le bouton « Retour » d'un navigateur ramène à la dernière page visitée.
    2. Un serveur d'impression traite les documents dans leur ordre d'arrivée.
    3. Un annuaire doit retrouver très vite le numéro d'un élève à partir de son nom.
    4. On enregistre une température par heure et on consulte souvent celle de la $k$-ième heure.
    5. On compte le nombre d'apparitions de chaque espèce dans une liste d'observations.
    6. Un programme ajoute très souvent des éléments au début d'une collection et ne la parcourt que du début à la fin.

??? success "Éléments de correction"
    1. **Pile** : la dernière page visitée est la première à ressortir (LIFO).
    2. **File** : le premier document arrivé est le premier imprimé (FIFO).
    3. **Dictionnaire** (nom ↦ numéro) : recherche d'une **clé** en $\mathcal{O}(1)$ en moyenne.
    4. **Tableau** : accès à l'indice $k$ en $\mathcal{O}(1)$.
    5. **Dictionnaire** (espèce ↦ nombre) : voir la fonction `occurrences` du 1.4.
    6. **Liste chaînée** : ajout en tête en $\mathcal{O}(1)$, alors qu'il coûte $\mathcal{O}(n)$ dans un tableau.

!!! abstract "À retenir"
    - Beaucoup d'**accès par indice** → tableau.
    - Beaucoup d'**ajouts et de suppressions en tête** → liste chaînée.
    - Beaucoup de **recherches par clé** → dictionnaire.
    - Une recherche **par valeur** coûte $\mathcal{O}(n)$ dans toutes ces structures.

---

## 5. 🧠 Synthèse

- Un **dictionnaire** est un ensemble de couples (clé, valeur) dont les clés sont **uniques** ; il n'est **pas ordonné**.
- Son interface : `dico_vide`, `contient`, `valeur`, `ajouter`, `modifier`, `supprimer`, `cles`. C'est un type abstrait **mutable**.
- On l'a implémenté de deux façons, avec la même interface :
    - une **liste chaînée de couples** : toutes les opérations en $\mathcal{O}(n)$ ;
    - une **table de hachage** : recherche d'une clé en $\mathcal{O}(1)$ en moyenne (hors programme, pour comprendre).
- Le `dict` de Python est une table de hachage ; ses clés doivent être **hachables**.
- Rechercher une **clé** dans un dictionnaire est rapide ; rechercher une **valeur** coûte $\mathcal{O}(n)$, comme dans un tableau ou une liste chaînée.
- Il faut savoir **choisir** entre tableau, liste chaînée, pile, file et dictionnaire selon les opérations dont on a besoin.

---

## 📝 Pour s'entraîner

- [✏️ Exercices Dictionnaires](C6E3.md)
