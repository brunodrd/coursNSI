# 🛠️ Bilan du devoir du 19/11 – Évaluation listes et dictionnaires

Ce bilan reprend chaque question de l'évaluation : la réponse attendue, l'erreur la plus fréquente dans les copies et la méthode pour ne plus la faire. Une section entière est consacrée à la **rédaction**, qui a coûté des points à presque tout le monde. Une section rappelle la différence entre expression, instruction et fonction. La dernière section propose des exercices pour s'entraîner.

## 🧩 Ce qui a posé problème

- **Construire une liste chaînée avec `ajouter_en_tete`** (question 1.1) : la plupart des copies ajoutent les arrêts dans le mauvais ordre.
- **Parcourir une liste chaînée** (questions 1.3 et 1.4) : la boucle `while` qui avance de cellule en cellule est rarement écrite correctement.
- **Créer et utiliser un dictionnaire** (questions 2.1, 2.4 et 2.5) : la syntaxe vue en Première n'est pas encore assurée, et les deux fonctions à écrire n'ont presque jamais été réussies.
- **Distinguer la valeur d'une clé et la position d'une cellule** (question 3.1a) : beaucoup de copies répondent « 1874 cellules ».
- **Rédiger** (questions 1.5, 3.1 et 3.2) : réponses trop courtes, sans phrase ni justification.
- **Répondre à la question posée** : quand l'énoncé demande *une instruction*, plusieurs copies en donnent plusieurs, et placent des `return` hors de toute fonction. C'est une erreur de syntaxe : le programme ne s'exécute même pas.

## 🐍 Instruction, expression, fonction

Une consigne dit toujours ce qu'il faut écrire : une **expression**, une **instruction** ou une **fonction**. Ce sont trois choses différentes, et répondre l'une à la place de l'autre fait perdre les points de la question.

| On demande… | C'est… | Exemple (exercice 2) |
|---|---|---|
| une expression | un calcul qui a une **valeur** | `"corossol" in prix_kg` vaut `True` ou `False` |
| une instruction | un **ordre** que Python exécute, sur une ligne | `prix_kg["letchi"] = 8` |
| une fonction | un bloc qui commence par `def`, avec des paramètres, et qui renvoie souvent un résultat avec `return` | `def prix_panier(panier, prix_kg):` … |

!!! warning "Attention : `return` n'existe que dans une fonction"
    `return` sert à renvoyer le résultat d'une fonction à celui qui l'a appelée. En dehors d'une fonction, il n'a aucun sens. Ce programme ne s'exécute pas :

    ```python
    prix_kg = {"letchi": 10, "mangue": 4, "ananas": 3, "grenadine": 8}
    return prix_kg
    ```

    Python refuse de le lancer et affiche :

    ```text
    SyntaxError: 'return' outside function
    ```

    Pour **voir** une valeur dans un programme, on utilise `print(prix_kg)`. Pour **renvoyer** une valeur, on écrit une fonction.

!!! tip "Méthode : relire le verbe et le nom de la consigne"
    - « Écrire **l'instruction** qui… » : une seule ligne, sans `def` ni `return`.
    - « Écrire **les deux instructions** qui… » : deux lignes, pas plus.
    - « Écrire **une expression** qui vaut… » : un calcul, sans `=`, sans `return`, sans `print`.
    - « Écrire **une fonction** qui renvoie… » : `def`, les paramètres de l'énoncé, puis `return`.

    Des lignes en trop ne rapportent rien : si l'une d'elles est fausse, elle rend toute la réponse fausse.

## 🛠️ Exercice 1 – La ligne E1

### Question 1 – Construire la liste

**Réponse attendue**

```python
ligne_e1 = Liste()
ligne_e1.ajouter_en_tete("Bras-Panon")
ligne_e1.ajouter_en_tete("Sainte-Suzanne")
ligne_e1.ajouter_en_tete("Saint-Denis")
```

!!! warning "Attention : on ajoute en tête, donc à l'envers"
    La plupart des copies ajoutent Saint-Denis, puis Sainte-Suzanne, puis Bras-Panon, dans l'ordre de la figure. Suivons ce que fait réellement ce code :

    | Instruction | Liste obtenue |
    |---|---|
    | `ligne_e1 = Liste()` | vide |
    | `ligne_e1.ajouter_en_tete("Saint-Denis")` | Saint-Denis |
    | `ligne_e1.ajouter_en_tete("Sainte-Suzanne")` | Sainte-Suzanne → Saint-Denis |
    | `ligne_e1.ajouter_en_tete("Bras-Panon")` | Bras-Panon → Sainte-Suzanne → Saint-Denis |

    Chaque nouvel arrêt passe **devant** les autres : la liste obtenue est à l'envers. Le dernier ajouté se retrouve en tête, comme le dernier élément empilé au sommet d'une pile.

!!! tip "Méthode : simuler le code à la main"
    Avant de rendre un code qui modifie une structure, dessinez la structure **après chaque instruction**, comme dans le tableau ci-dessus. Trois lignes de tableau suffisent pour voir l'erreur.

### Question 2 – Valeurs d'expressions

- `ligne_e1.est_vide()` vaut `False` : la liste contient trois cellules.
- `ligne_e1.tete.suivant.valeur` vaut `"Sainte-Suzanne"` : `tete` désigne la cellule Saint-Denis, et son `suivant` est la cellule Sainte-Suzanne.
- `ligne_e1.tete.suivant.suivant.suivant` vaut `None` : après la troisième cellule (Bras-Panon), il n'y a plus de cellule.

!!! tip "Méthode : lire une expression pointée de gauche à droite"
    Chaque `.suivant` fait avancer d'une flèche sur le schéma. Posez le doigt sur `tete`, puis avancez d'une flèche à chaque `.suivant`.

### Question 3 – La méthode `longueur`

**Réponse attendue**

```python
def longueur(self):
    n = 0
    cellule = self.tete
    while cellule is not None:
        n = n + 1
        cellule = cellule.suivant
    return n
```

Voici l'exécution de `ligne_e1.longueur()`, tour de boucle par tour de boucle :

| Moment | `cellule` désigne | `n` |
|---|---|---|
| avant la boucle | Saint-Denis | 0 |
| après le 1er tour | Sainte-Suzanne | 1 |
| après le 2e tour | Bras-Panon | 2 |
| après le 3e tour | `None` : la boucle s'arrête | 3 |

!!! warning "Attention : une liste chaînée n'est pas une liste Python"
    On ne peut pas écrire `for cellule in self` ni `len(self)` : l'objet `Liste` n'est pas un `list` de Python. Le seul moyen d'atteindre les cellules est de partir de `self.tete` et de suivre les attributs `suivant`.

!!! abstract "À retenir : le parcours d'une liste chaînée"
    Ces trois lignes reviennent dans **toutes** les méthodes qui parcourent une liste chaînée :

    ```python
    cellule = self.tete              # on part de la première cellule
    while cellule is not None:       # tant qu'il reste une cellule
        ...                          # on traite cellule.valeur
        cellule = cellule.suivant    # on avance d'une cellule
    ```

    Oublier la dernière ligne provoque une boucle infinie : `cellule` ne change jamais.

### Question 4 – La méthode `contient`

**Réponse attendue** : c'est le même parcours que pour `longueur`, avec un test sur la valeur de chaque cellule.

```python
def contient(self, valeur):
    cellule = self.tete
    while cellule is not None:
        if cellule.valeur == valeur:
            return True
        cellule = cellule.suivant
    return False
```

!!! warning "Attention : `return False` se place après la boucle"
    Écrire `else: return False` dans la boucle arrête la recherche dès la première cellule : `ligne_e1.contient("Sainte-Suzanne")` renverrait alors `False`. On ne peut conclure que la valeur est absente qu'**après** avoir examiné toutes les cellules.

### Question 5 – Le pire des cas

**Réponse attendue (rédigée)** : « Dans le pire des cas, la méthode `contient` examine les $n$ cellules de la liste, car elle les parcourt une à une à partir de la tête. Ce cas se produit quand l'arrêt cherché est le dernier de la liste, ou quand il n'y figure pas. »

On dit que le coût de la recherche dans une liste chaînée est en $\mathcal{O}(n)$ : il est proportionnel au nombre de cellules.

## 🛠️ Exercice 2 – Au marché forain

### Question 1 – Créer le dictionnaire

**Réponse attendue**

```python
prix_kg = {"letchi": 10, "mangue": 4, "ananas": 3, "grenadine": 8}
```

Une autre écriture, correcte elle aussi, part d'un dictionnaire vide :

```python
prix_kg = {}
prix_kg["letchi"] = 10
prix_kg["mangue"] = 4
prix_kg["ananas"] = 3
prix_kg["grenadine"] = 8
```

!!! warning "Attention : la syntaxe d'un dictionnaire"
    - Des **accolades** `{ }`, pas des crochets `[ ]`.
    - Un **deux-points** entre une clé et sa valeur : `"letchi": 10`, et non `"letchi", 10`.
    - Une **virgule** entre deux entrées.
    - Les clés sont des chaînes de caractères : on les écrit **entre guillemets**.

### Question 2 – Lire un dictionnaire

- a. `prix_kg["ananas"]` vaut `3`.
- b. `prix_kg["corossol"]` provoque une erreur `KeyError` : la clé `"corossol"` n'existe pas dans le dictionnaire.
- c. `"corossol" in prix_kg` vaut `True` si la clé existe, et `False` sinon.

!!! warning "Attention : une expression n'est pas un morceau de programme"
    Voici une réponse rencontrée sur une copie à la question c :

    ```python
    if cle in prix_kg.keys():
        return True
    else:
        return False
    ```

    Elle contient trois erreurs :

    1. **On demandait une expression**, c'est-à-dire un calcul qui a une valeur. Un `if … else` est une instruction : il n'a pas de valeur.
    2. **Les `return` sont hors de toute fonction** : Python refuse d'exécuter ce code (`SyntaxError: 'return' outside function`).
    3. **La variable `cle` n'existe pas** : la question porte sur le corossol, donc sur la chaîne `"corossol"`. Python s'arrêterait sur une erreur `NameError`.

    Le plus important est ailleurs : la condition du `if` **est déjà la réponse**. L'expression `"corossol" in prix_kg` vaut `True` ou `False` à elle seule. Écrire « si c'est vrai, renvoyer vrai, sinon renvoyer faux » revient à recopier ce qu'elle vaut déjà.

    Cette réponse serait correcte à une **autre** question, « Écrire une fonction qui… ». On peut alors la simplifier en une seule ligne, comme le montrent les deux versions ci-dessous, qui font exactement la même chose :

    ```python
    def vend_corossol(prix_kg):
        if "corossol" in prix_kg:
            return True
        else:
            return False


    def vend_corossol(prix_kg):
        return "corossol" in prix_kg
    ```

    En revanche, `.keys()` n'est pas une erreur. En Première, on l'écrivait pour rendre le test explicite (« *Explicit is better than implicit* », Zen de Python). En Terminale, on peut l'omettre : `in` appliqué à un dictionnaire teste ses clés. Les deux écritures, `"corossol" in prix_kg.keys()` et `"corossol" in prix_kg`, sont correctes.

### Question 3 – Modifier et ajouter

```python
prix_kg["letchi"] = 8
prix_kg["corossol"] = 9
```

C'est la même instruction dans les deux cas : si la clé existe, sa valeur est remplacée ; sinon, une nouvelle entrée est créée.

### Question 4 – Le prix du panier

**Réponse attendue**

```python
def prix_panier(panier, prix_kg):
    total = 0
    for fruit in panier:
        total = total + panier[fruit] * prix_kg[fruit]
    return total
```

Avec `panier = {"letchi": 2, "ananas": 1.5, "grenadine": 0.5}` et les prix mis à jour :

| `fruit` | `panier[fruit]` | `prix_kg[fruit]` | `total` après le tour |
|---|---|---|---|
| `"letchi"` | 2 | 8 | 16 |
| `"ananas"` | 1.5 | 3 | 20.5 |
| `"grenadine"` | 0.5 | 8 | 24.5 |

!!! tip "Méthode : une accumulation se construit en trois temps"
    1. Avant la boucle, on initialise le résultat : `total = 0`.
    2. Dans la boucle, on ajoute la contribution de chaque élément.
    3. Après la boucle, on renvoie le résultat : `return total`.

    `for fruit in panier` parcourt les **clés** du dictionnaire. On peut aussi écrire `for fruit, masse in panier.items():` pour obtenir à chaque tour la clé et sa valeur.

### Question 5 – Ajouter au panier

**Réponse attendue**

```python
def ajouter_au_panier(panier, fruit, masse):
    if fruit in panier:
        panier[fruit] = panier[fruit] + masse
    else:
        panier[fruit] = masse
```

!!! warning "Attention : tester la clé avant de la lire"
    Sans le test `if fruit in panier`, l'instruction `panier[fruit] + masse` provoque une `KeyError` dès que le fruit n'est pas encore dans le panier : c'est le cas de la mangue dans l'exemple de l'énoncé.

La fonction ne contient pas de `return` : elle **modifie** le dictionnaire `panier` reçu en paramètre. Après l'appel, la modification est visible partout où l'on utilise ce dictionnaire.

## 🛠️ Exercice 3 – Choisir sa structure

### Question 1 – Dossards du Grand Raid

!!! danger "À ne pas confondre : la valeur d'une clé et la position d'une cellule"
    Beaucoup de copies répondent qu'il faut examiner 1874 cellules pour trouver le dossard 1874. C'est confondre **le numéro du dossard**, qui est une donnée stockée dans une cellule, avec **la position de la cellule** dans la liste.

    Rien ne dit que la cellule du dossard 1874 est la 1874e : les coureurs peuvent avoir été ajoutés dans n'importe quel ordre (par exemple dans l'ordre d'inscription). Pour trouver ce dossard, il faut examiner les cellules une à une depuis la tête, et dans le pire des cas il est dans la **dernière** cellule.

**Réponses attendues (rédigées)**

- a. « Dans le pire des cas, il faut examiner les 2 500 cellules de la liste, car le dossard 1874 peut se trouver dans la dernière cellule, ou ne pas figurer dans la liste. »
- b. « On obtient le nom avec l'expression `coureurs[1874]`, qui accède directement à la valeur associée à la clé 1874. Le temps de cette recherche ne dépend pas, en moyenne, du nombre de coureurs inscrits. »
- c. « Il faut choisir la solution B, car l'organisation cherche toujours un coureur à partir de son dossard, qui est une clé unique : le dictionnaire donne le nom directement, alors que la liste chaînée impose un parcours qui peut examiner les 2 500 cellules. »

### Question 2 – Quelle structure pour quelle situation ?

| Situation | Structure | Justification attendue |
|---|---|---|
| a. Bouton « Retour » | pile | La dernière page consultée est la première à ressortir (LIFO) : on dépile le sommet. |
| b. Guichet de la gare routière | file | Le premier voyageur arrivé est le premier servi (FIFO) : on retire la tête de file et on ajoute en queue. |
| c. Codes postaux | dictionnaire | On cherche le code postal à partir du nom de la commune, qui sert de clé. |
| d. Arrêts d'une ligne | liste | On garde l'ordre des arrêts et on insère un arrêt après une cellule donnée. |

Chaque justification **cite l'opération** qui caractérise la structure : c'est elle qui fait le choix.

## 💡 Bien rédiger une justification

Deux points sur vingt sont réservés à la maîtrise de la langue, comme au baccalauréat. Ils évaluent quatre compétences : l'orthographe, la syntaxe, le lexique (le vocabulaire de la discipline) et l'organisation de la réflexion. Les questions 3.1 a, b et c ont souvent reçu des réponses de ce type :

| Réponse rencontrée | Ce qui manque |
|---|---|
| « 1874 » | une phrase, un raisonnement, et la bonne réponse |
| « 2500 » | une phrase et une justification : pourquoi 2 500 ? |
| « coureurs[1874], non » | une phrase qui dit ce que fait l'expression et pourquoi le temps ne dépend pas du nombre de coureurs |
| « B car c'est plus rapide » | ce qui rend B plus rapide, avec les mots justes : clé, accès direct, parcours |

!!! tip "Méthode : construire une réponse justifiée"
    1. **Reprendre la question** dans une phrase complète, avec un verbe : « Dans le pire des cas, il faut examiner… ».
    2. **Donner la réponse**, avec son unité si elle en a une : « … les 2 500 cellules de la liste… ».
    3. **Justifier** avec un connecteur logique (*car*, *parce que*, *donc*, *puisque*) : « … car le dossard peut se trouver dans la dernière cellule. »
    4. **Employer le mot juste** : *cellule* plutôt que « case » ou « boîte », *clé* et *valeur* pour un dictionnaire, *parcourir* et *examiner* pour une recherche.
    5. **Se relire** : accords, phrases complètes, majuscule et point.

Une réponse rédigée n'est pas une réponse longue : deux phrases bien construites suffisent presque toujours.

## ⭐ Exercice 4 – Compléter la ligne

Personne n'a traité cet exercice. Il réutilise pourtant exactement le parcours des questions 1.3 et 1.4 : c'est un bon entraînement pour la suite.

```python
def inserer_apres(self, arret, nouvel_arret):
    cellule = self.tete
    while cellule is not None and cellule.valeur != arret:
        cellule = cellule.suivant
    assert cellule is not None, "arrêt absent de la ligne"
    cellule.suivant = Cellule(nouvel_arret, cellule.suivant)
```

La nouvelle cellule pointe vers l'ancienne cellule suivante, puis la cellule trouvée pointe vers la nouvelle. Écrire `cellule.suivant = Cellule(nouvel_arret, None)` couperait la liste et perdrait tous les arrêts suivants.

## 📝 Pour s'entraîner

!!! question "À faire : exercice 1 – Construire dans le bon ordre"
    Écrire les instructions qui construisent, avec `Liste()` et `ajouter_en_tete` uniquement, la liste `sud` dont les cellules sont, de la tête à la fin : Saint-Pierre, Saint-Louis, Étang-Salé, Saint-Leu. Vérifier ensuite la réponse en dessinant la liste après chaque instruction.

??? success "Réponse"
    ```python
    sud = Liste()
    sud.ajouter_en_tete("Saint-Leu")
    sud.ajouter_en_tete("Étang-Salé")
    sud.ajouter_en_tete("Saint-Louis")
    sud.ajouter_en_tete("Saint-Pierre")
    ```

!!! question "À faire : exercice 2 – Compter les occurrences"
    Écrire une méthode `compter(self, valeur)` de la classe `Liste`, qui renvoie le nombre de cellules dont la valeur est égale à `valeur`. On s'appuiera sur le parcours de la méthode `longueur`.

??? success "Réponse"
    ```python
    def compter(self, valeur):
        n = 0
        cellule = self.tete
        while cellule is not None:
            if cellule.valeur == valeur:
                n = n + 1
            cellule = cellule.suivant
        return n
    ```

    C'est le parcours de `longueur`, avec un test : on n'augmente `n` que si la cellule contient la valeur cherchée.

!!! question "À faire : exercice 3 – Compter les élèves par classe"
    On dispose de la liste Python `classes = ["TG3", "TG2", "TG4", "TG3", "TG4", "TG3"]`, qui donne la classe de chaque élève d'un groupe. Écrire une fonction `effectifs(classes)` qui renvoie un dictionnaire associant à chaque classe son nombre d'élèves. Ici, `effectifs(classes)` renvoie `{"TG3": 3, "TG2": 1, "TG4": 2}`.

??? success "Réponse"
    ```python
    def effectifs(classes):
        resultat = {}
        for classe in classes:
            if classe in resultat:
                resultat[classe] = resultat[classe] + 1
            else:
                resultat[classe] = 1
        return resultat
    ```

    On retrouve le schéma de `ajouter_au_panier` : tester la clé, puis mettre à jour la valeur ou créer l'entrée.

!!! question "À faire : exercice 4 – Expression, instruction ou fonction ?"
    Pour chacune des réponses suivantes, dire si elle répond à la consigne, et la corriger sinon.

    a. Consigne : « Écrire l'instruction qui ajoute le corossol à 9 €/kg dans `prix_kg`. » Réponse : `return prix_kg["corossol"] = 9`

    b. Consigne : « Écrire une expression qui vaut `True` si le producteur vend des mangues. » Réponse : `if "mangue" in prix_kg: return True`

    c. Consigne : « Écrire une fonction `prix_fruit(prix_kg, fruit)` qui renvoie le prix au kilogramme de `fruit`. » Réponse : `print(prix_kg[fruit])`

??? success "Réponse"
    a. Non : `return` est interdit hors d'une fonction, et une affectation ne se renvoie pas. Réponse correcte : `prix_kg["corossol"] = 9`.

    b. Non : on demande une expression, pas une instruction `if`, et `return` est hors fonction. Réponse correcte : `"mangue" in prix_kg`.

    c. Non : on demande une fonction qui **renvoie** le prix ; `print` l'affiche seulement, et il manque `def`. Réponse correcte :

    ```python
    def prix_fruit(prix_kg, fruit):
        return prix_kg[fruit]
    ```

!!! question "À faire : exercice 5 – Rédiger"
    Réécrire la réponse suivante en deux phrases rédigées et justifiées. Question : « Pour retrouver le numéro de téléphone d'un élève à partir de son nom, faut-il utiliser une liste chaînée ou un dictionnaire ? » Réponse d'un élève : « dico, plus rapide ».

??? success "Réponse"
    « Il faut utiliser un dictionnaire dont les clés sont les noms des élèves et les valeurs leurs numéros de téléphone. En effet, on accède alors directement au numéro à partir du nom, alors qu'avec une liste chaînée il faudrait parcourir les cellules une à une, jusqu'à la dernière dans le pire des cas. »
