---
corrections: false
---

# Évaluation formative – Listes et dictionnaires

!!! abstract "Capacités évaluées"
    1. **Accéder** aux attributs et aux méthodes d'une classe (exercice 1).
    2. **Parcourir** une liste chaînée pour la mesurer ou y rechercher une valeur (exercice 1).
    3. **Construire** une entrée de dictionnaire et **itérer** sur ses éléments (exercice 2).
    4. **Distinguer** la recherche d'une valeur dans une liste et dans un dictionnaire (exercices 1 et 3).
    5. **Choisir** une structure de données adaptée à la situation à modéliser (exercice 3).
    6. **Rédiger** une justification organisée, correctement écrite, avec le vocabulaire de la discipline (questions 1.5, 3.1 et 3.2).

**Durée : 1 heure.** Sur papier, sans ordinateur ni calculatrice. Les trois exercices sont indépendants.

Le barème est indicatif. L'évaluation est notée sur 20 points : 18 points pour les exercices et **2 points pour la maîtrise de la langue**. Ces 2 points portent sur quatre compétences : orthographe, syntaxe, lexique, organisation de la réflexion. Les réponses aux questions 1.5, 3.1 et 3.2 sont rédigées en phrases complètes.

L'exercice 4, marqué ⭐, est un prolongement facultatif pour celles et ceux qui ont terminé : il n'est pas compté dans le barème.

## 🔗 Exercice 1 – La ligne E1 du Car Jaune (7 points)

La ligne E1 du Car Jaune relie Saint-Denis à Saint-Benoît par la côte Est. On retient six de ses arrêts, desservis dans cet ordre au départ de Saint-Denis : Saint-Denis, Sainte-Marie, Sainte-Suzanne, Saint-André, Bras-Panon et Saint-Benoît. On représente la ligne par une liste chaînée de ces arrêts, dans l'ordre de desserte.

La classe `Cellule` représente un arrêt et le lien vers l'arrêt suivant :

```python
class Cellule:
    def __init__(self, valeur, suivant):
        self.valeur = valeur
        self.suivant = suivant
```

La classe `Liste` donne accès à la première cellule par son attribut `tete` :

```python
class Liste:
    def __init__(self):
        self.tete = None

    def est_vide(self):
        return self.tete is None

    def ajouter_en_tete(self, valeur):
        self.tete = Cellule(valeur, self.tete)
```

La figure ci-dessous représente la liste `ligne_e1`, qui ne contient pour l'instant que trois de ces six arrêts.

![Schéma de la liste chaînée ligne_e1. Une flèche part de la variable ligne_e1 vers un objet Liste, dont l'attribut tete pointe vers une première cellule de valeur Saint-Denis. Le champ suivant de cette cellule pointe vers une cellule de valeur Sainte-Suzanne, dont le champ suivant pointe vers une cellule de valeur Bras-Panon. Le champ suivant de cette dernière cellule vaut None. Une accolade sous la première cellule indique qu'une cellule est formée d'une case valeur et d'une case suivant.](img/ligne_e1_chainee.svg)

La liste se lit en suivant les flèches depuis l'attribut `tete` : la première cellule contient le premier arrêt desservi, et `None` marque la fin de la liste.

1. Écrire les instructions qui créent la liste `ligne_e1` de la figure, en utilisant uniquement le constructeur `Liste()` et la méthode `ajouter_en_tete`. **(1,5 point)**

2. Donner la valeur de chacune des expressions suivantes, sans justifier. **(1,5 point)**

    ```python
    ligne_e1.est_vide()
    ligne_e1.tete.suivant.valeur
    ligne_e1.tete.suivant.suivant.suivant
    ```

3. Recopier et compléter la méthode `longueur` de la classe `Liste`, qui renvoie le nombre d'arrêts de la liste. Par exemple, `ligne_e1.longueur()` renvoie `3`. **(1,5 point)**

    ```python
    def longueur(self):
        n = 0
        cellule = ...
        while ...:
            n = n + 1
            cellule = ...
        return n
    ```

4. Écrire une méthode `contient(self, valeur)` de la classe `Liste`, qui renvoie `True` si `valeur` est l'un des arrêts de la liste, et `False` sinon. Par exemple, `ligne_e1.contient("Sainte-Suzanne")` renvoie `True` et `ligne_e1.contient("Saint-Pierre")` renvoie `False`. **(1,5 point)**

5. Une liste compte $n$ arrêts. Dans le pire des cas, combien de cellules la méthode `contient` examine-t-elle ? Dans quel cas ce pire cas se produit-il ? Répondre par une ou deux phrases rédigées. **(1 point)**

??? success "Éléments de correction – exercice 1"
    **Question 1.** L'ajout se fait en tête : il faut donc ajouter les arrêts **dans l'ordre inverse** de la ligne (1 point pour l'ordre, 0,5 point pour la syntaxe).

    ```python
    ligne_e1 = Liste()
    ligne_e1.ajouter_en_tete("Bras-Panon")
    ligne_e1.ajouter_en_tete("Sainte-Suzanne")
    ligne_e1.ajouter_en_tete("Saint-Denis")
    ```

    **Question 2.** `False` ; `"Sainte-Suzanne"` ; `None` (0,5 point chacune).

    **Question 3.** (0,5 point par ligne complétée)

    ```python
    def longueur(self):
        n = 0
        cellule = self.tete
        while cellule is not None:
            n = n + 1
            cellule = cellule.suivant
        return n
    ```

    **Question 4.** Parcours avec sortie anticipée dès que l'arrêt est trouvé : initialisation sur `self.tete` et condition de boucle (0,5), comparaison et `return True` (0,5), `return False` après la boucle (0,5).

    ```python
    def contient(self, valeur):
        cellule = self.tete
        while cellule is not None:
            if cellule.valeur == valeur:
                return True
            cellule = cellule.suivant
        return False
    ```

    Erreur fréquente à signaler : un `return False` placé dans un `else` à l'intérieur de la boucle arrête la recherche dès la première cellule.

    **Question 5.** Au pire, la méthode examine les $n$ cellules : cela se produit quand l'arrêt cherché est le dernier de la liste ou qu'il n'y figure pas. Le coût de la recherche est en $\mathcal{O}(n)$ (0,5 point pour $n$, 0,5 point pour le cas).

## 🗂️ Exercice 2 – Au marché forain (7 points)

Un producteur du marché forain de Saint-Pierre affiche ses prix au kilogramme :

| Fruit | letchi | mangue | ananas | grenadine (fruit de la passion) |
|---|---|---|---|---|
| Prix (€/kg) | 10 | 4 | 3 | 8 |

Il les enregistre dans un dictionnaire `prix_kg` dont les clés sont les noms des fruits, écrits en minuscules et sans accent, et les valeurs les prix au kilogramme.

1. Écrire l'instruction qui crée le dictionnaire `prix_kg` correspondant à ce tableau. **(1 point)**

2. **(1,5 point)**

    a. Que vaut `prix_kg["ananas"]` ?

    b. Que se passe-t-il à l'exécution de `prix_kg["corossol"]` ?

    c. Écrire une expression qui vaut `True` si le producteur vend du corossol, et `False` sinon.

3. En fin de matinée, le prix des letchis baisse à 8 €/kg, et le producteur met en vente du corossol à 9 €/kg. Écrire les deux instructions qui mettent à jour `prix_kg`. **(1 point)**

4. Le panier d'un client est lui aussi un dictionnaire, qui associe à chaque fruit sa masse en kilogrammes. Par exemple :

    ```python
    panier = {"letchi": 2, "ananas": 1.5, "grenadine": 0.5}
    ```

    Écrire une fonction `prix_panier(panier, prix_kg)` qui renvoie le prix total du panier. On suppose que tous les fruits du panier figurent dans `prix_kg`. Avec les prix mis à jour à la question 3, `prix_panier(panier, prix_kg)` renvoie `24.5`. **(1,5 point)**

5. Écrire une fonction `ajouter_au_panier(panier, fruit, masse)` qui ajoute la masse `masse` du fruit `fruit` au panier. Si le fruit est déjà dans le panier, sa masse augmente ; sinon, une nouvelle entrée est créée. La fonction modifie `panier` et ne renvoie rien. **(2 points)**

    ```pycon
    >>> ajouter_au_panier(panier, "letchi", 1)
    >>> ajouter_au_panier(panier, "mangue", 2)
    >>> panier
    {'letchi': 3, 'ananas': 1.5, 'grenadine': 0.5, 'mangue': 2}
    ```

??? success "Éléments de correction – exercice 2"
    **Question 1.**

    ```python
    prix_kg = {"letchi": 10, "mangue": 4, "ananas": 3, "grenadine": 8}
    ```

    **Question 2.** a. `3` (0,5). b. Une erreur `KeyError` : la clé `"corossol"` n'existe pas (0,5). c. `"corossol" in prix_kg` (0,5).

    **Question 3.** La même syntaxe modifie une entrée existante ou en crée une nouvelle (0,5 point chacune).

    ```python
    prix_kg["letchi"] = 8
    prix_kg["corossol"] = 9
    ```

    **Question 4.** Parcours des clés du panier (0,5), accès à la masse et au prix par la clé (0,5), accumulation et renvoi du total (0,5) : $2 \times 8 + 1{,}5 \times 3 + 0{,}5 \times 8 = 24{,}5$.

    ```python
    def prix_panier(panier, prix_kg):
        total = 0
        for fruit in panier:
            total = total + panier[fruit] * prix_kg[fruit]
        return total
    ```

    Une version avec `for fruit, masse in panier.items():` est aussi attendue et valorisée.

    **Question 5.** Test d'appartenance (0,5), mise à jour (0,5), création (0,5), modification en place sans `return` (0,5).

    ```python
    def ajouter_au_panier(panier, fruit, masse):
        if fruit in panier:
            panier[fruit] = panier[fruit] + masse
        else:
            panier[fruit] = masse
    ```

    Erreur fréquente à signaler : `panier[fruit] = panier[fruit] + masse` sans test provoque une `KeyError` pour un fruit absent du panier.

## ⚖️ Exercice 3 – Choisir sa structure (4 points)

1. **(2 points)** Pour le Grand Raid, on suppose que 2 500 coureurs sont inscrits. L'organisation veut retrouver le nom d'un coureur à partir de son numéro de dossard. Deux solutions sont envisagées :

    - **solution A** : une liste chaînée dont chaque cellule contient un couple `(dossard, nom)` ;
    - **solution B** : un dictionnaire `coureurs` dont les clés sont les numéros de dossard et les valeurs les noms, par exemple `coureurs[1874]` vaut `"Payet"`.

    a. Avec la solution A, combien de cellules faut-il examiner, au pire, pour trouver le nom du coureur portant le dossard 1874 ?

    b. Avec la solution B, comment obtient-on ce nom ? Le temps de cette recherche dépend-il du nombre de coureurs inscrits ?

    c. Quelle solution choisir ? Justifier en une ou deux phrases rédigées.

2. **(2 points)** Pour chaque situation, indiquer la structure la plus adaptée parmi **pile**, **file**, **liste** et **dictionnaire**, et justifier par une phrase qui cite l'opération principale utilisée. Chaque structure est utilisée une fois.

    a. Le bouton « Retour » d'un navigateur ramène à la dernière page consultée.

    b. Au guichet de la gare routière de Saint-Denis, les voyageurs sont servis dans leur ordre d'arrivée.

    c. Une application associe à chaque commune de l'île son code postal (Saint-Denis : 97400, Saint-Pierre : 97410…).

    d. On conserve l'ordre des arrêts d'une ligne du Car Jaune, en voulant pouvoir insérer un nouvel arrêt entre deux arrêts existants.

??? success "Éléments de correction – exercice 3"
    **Question 1.** a. Au pire les 2 500 cellules, si le dossard est en fin de liste ou absent (0,5). b. `coureurs[1874]` : l'accès se fait directement par la clé, et le temps de recherche ne dépend pas, en moyenne, du nombre de coureurs (0,5 + 0,5). c. La solution B : on recherche toujours un coureur à partir de son dossard, qui est une clé unique ; le dictionnaire évite le parcours en $\mathcal{O}(n)$ de la liste (0,5).

    **Question 2.** (0,5 point par situation, justification comprise)

    | Situation | Structure | Opération principale |
    |---|---|---|
    | a. Bouton « Retour » | pile | on dépile la dernière page empilée (LIFO) |
    | b. Guichet | file | on sert la tête de file, on ajoute en queue (FIFO) |
    | c. Codes postaux | dictionnaire | accès à une valeur par sa clé (le nom de la commune) |
    | d. Arrêts d'une ligne | liste | parcours dans l'ordre et insertion après une cellule donnée |

## ✍️ Maîtrise de la langue (2 points)

Comme à l'épreuve écrite, 2 points sur 20 sont dédiés à la maîtrise de la langue. Ils sont appréciés sur l'ensemble de la copie, en particulier sur les réponses rédigées (questions 1.5, 3.1 et 3.2), selon quatre compétences.

| Compétence | Ce qui est attendu |
|------------------------|--------------------------------------------------------|
| Orthographe | orthographe lexicale et grammaticale maîtrisée : accords, conjugaison, homophones |
| Syntaxe, construction des phrases | phrases complètes et correctement construites |
| Lexique | vocabulaire de la discipline juste et bien employé : cellule, parcours, clé, valeur, tête de file, sommet… |
| Organisation de la réflexion | réponse organisée, qui suit un fil conducteur : affirmation, puis justification |

??? success "Éléments de correction – maîtrise de la langue"
    La copie est située, pour chaque compétence, sur l'un des quatre paliers de la grille nationale.

    | Compétence | Très insuffisant | Insuffisant | Satisfaisant | Très satisfaisant |
    |---|---|---|---|---|
    | Orthographe | erreurs très fréquentes, y compris sur des règles simples | erreurs fréquentes ou répétées | erreurs ponctuelles, non systématiques | orthographe maîtrisée, erreurs isolées |
    | Syntaxe | nombreuses phrases mal construites ou incompréhensibles | maladresses récurrentes | phrases globalement bien construites | syntaxe maîtrisée, voire riche |
    | Lexique | employé à mauvais escient ou très pauvre | pauvre, parfois mal employé | globalement correct | riche et correctement utilisé |
    | Organisation | propos non organisé | organisation peu pertinente | organisation globalement cohérente | fil conducteur perceptible et pertinent |

    La grille ne fixe pas de conversion en points. Proposition : on retient le palier atteint par la majorité des quatre compétences, et on attribue 0 point (très insuffisant), 0,5 point (insuffisant), 1,5 point (satisfaisant) ou 2 points (très satisfaisant).

    Exemple de réponse attendue à la question 1.5 : « Dans le pire des cas, la méthode examine les $n$ cellules de la liste, car elle doit les parcourir une à une depuis la tête. Cela arrive quand l'arrêt cherché est le dernier de la liste ou quand il n'y figure pas. »

    Ne sont pas valorisés : une réponse réduite à « n » sans phrase, un mot employé à la place d'un autre (« la case du dictionnaire » pour « la clé », « la boîte » pour « la cellule »), des phrases sans verbe.

## ⭐ Exercice 4 – Compléter la ligne (prolongement, non noté)

La liste `ligne_e1` de l'exercice 1 ne contient que trois des six arrêts : il manque Sainte-Marie (entre Saint-Denis et Sainte-Suzanne), Saint-André (entre Sainte-Suzanne et Bras-Panon) et le terminus, Saint-Benoît.

Écrire une méthode `inserer_apres(self, arret, nouvel_arret)` de la classe `Liste`, qui insère une cellule de valeur `nouvel_arret` juste après la cellule de valeur `arret`. La méthode modifie la liste et ne renvoie rien. On ajoutera une assertion si `arret` n'est pas dans la liste.

```pycon
>>> ligne_e1.inserer_apres("Saint-Denis", "Sainte-Marie")
>>> ligne_e1.inserer_apres("Sainte-Suzanne", "Saint-André")
>>> ligne_e1.inserer_apres("Bras-Panon", "Saint-Benoît")
>>> ligne_e1.longueur()
6
```

??? success "Éléments de correction – exercice 4"
    On cherche la cellule de l'arrêt, puis on la fait pointer vers une nouvelle cellule, qui pointe elle-même vers l'ancienne cellule suivante.

    ```python
    def inserer_apres(self, arret, nouvel_arret):
        cellule = self.tete
        while cellule is not None and cellule.valeur != arret:
            cellule = cellule.suivant
        assert cellule is not None, "arrêt absent de la ligne"
        cellule.suivant = Cellule(nouvel_arret, cellule.suivant)
    ```

    L'ordre des opérations compte : écrire `cellule.suivant = Cellule(nouvel_arret, None)` perdrait toute la fin de la ligne.

## 📋 Grille d'auto-évaluation

À remplir après la correction : cocher une case par ligne.

| Je sais… | Questions | Acquis | En cours | Non acquis |
|----------------------------------------------|----------------|:--------:|:--------:|:----------:|
| accéder aux attributs et aux méthodes d'un objet | 1.1, 1.2 | | | |
| parcourir une liste chaînée de cellule en cellule | 1.3, 1.4 | | | |
| créer, lire et modifier une entrée de dictionnaire | 2.1, 2.2, 2.3, 2.5 | | | |
| itérer sur les éléments d'un dictionnaire | 2.4 | | | |
| distinguer la recherche dans une liste et dans un dictionnaire | 1.5, 3.1 | | | |
| choisir une structure adaptée à une situation | 3.2 | | | |
| rédiger une réponse organisée, correctement écrite, avec le vocabulaire de la discipline | 1.5, 3.1, 3.2 | | | |
