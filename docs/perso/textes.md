# 📰 Textes : pour aller plus loin

Cette page s'adresse aux **curieux**, et presque exclusivement à eux ! Aucun de ces textes n'est exigible au baccalauréat, et plusieurs dépassent largement le lycée. Chacun part pourtant d'une notion vue en classe, et montre ce qui se cache en dessous.

!!! tip "Méthode : lire un texte technique"
    - Lire une première fois **sans s'arrêter**, pour repérer le plan et la question posée.
    - Relire ensuite crayon en main : refaire chaque schéma, recopier chaque exemple de code et **l'exécuter**.
    - Noter la date du texte : en informatique, un détail vrai en 2010 peut être faux aujourd'hui. Plusieurs textes de cette page en donnent un exemple.
    - Garder une trace : une idée comprise, une idée à creuser, une question. C'est un bon point de départ pour un projet ou pour le Grand oral.

| Texte | Langue | Quand le lire | Difficulté |
|:--|:--|:--|:--|
| [1. Les objets en mémoire](#memoire) | français | après le chapitre V de Première | ⭐ |
| [2. Comment grandit une liste Python](#listes) | anglais | en Terminale, après les piles | ⭐⭐ |
| [3. Le tas binaire](#tas) | français | après les arbres binaires (Terminale) | ⭐⭐ |
| [4. Labyrinthes et arbres](#labyrinthes) | français et anglais | après les graphes (Terminale) | ⭐⭐ |
| [5. La pile, les registres et l'assembleur](#pile) | anglais | en Terminale, avec des bases de langage C | ⭐⭐⭐ |

Pour compléter, la page [Vidéos](videos.md) propose des conférences sur des sujets voisins.

## 1. 🔗 Les objets en mémoire { #memoire }

[Représentation mémoire](https://framagit.org/judicael/upa-formation-projets-2018/uploads/4b995d12aec8d3e0807b73f6a39ff4f7/aliasing.pdf) – Judicaël Courant, lycée La Martinière-Monplaisir (Lyon), 2018, diapositives en français (56 pages, sous licence Art libre)

**Ce qu'on y lit.** Pourquoi `b = a` ne copie-t-il pas un tableau ? Pourquoi `t.sort()` modifie-t-il aussi `u` ? Judicaël Courant répond avec une seule « règle d'or » : en Python, une variable contient l'**adresse** d'un objet. Il en tire une « distinction fondamentale » : **modifier une variable** (lui faire désigner un autre objet) n'est pas **modifier un objet**. Chaque exemple est accompagné d'un schéma de la mémoire.

**L'intérêt en NSI.** C'est l'explication complète des pièges du [cours C5C1](../NSI1/C5/C5C1.md) (section 5, alias et copie) et du [cours C5C3](../NSI1/C5/C5C3.md) (la fausse grille `[[0] * p] * n`). C'est aussi le texte le plus accessible de cette page, et le complément écrit de la [vidéo de Nina Zakharenko](videos.md#memoire).

??? info "Hors programme"
    Le modèle de la mémoire (tas et pile), l'opérateur `+=` sur un tableau, `copy`, `deepcopy` et les tableaux NumPy sont hors programme.

!!! warning "Attention : un modèle, pas la réalité"
    L'auteur le dit dès la diapositive 4 : ses cases de 64 bits et ses adresses sont une **représentation** simplifiée. Elle suffit pour prévoir le comportement d'un programme, mais une vraie mémoire n'est pas organisée exactement ainsi.

!!! question "À faire"
    Ces deux exercices viennent des diapositives 45 et 49. Prévoir les affichages **sans machine**, en dessinant la mémoire, puis vérifier.

    ```python
    u = [[1, 2, 3], [4, 5, 6]]
    v = u.copy()
    w = v
    u[0] = [7, 8, 9]
    u[1][0] = 17
    print(u, v, w)

    m = [[0] * 3] * 4
    m[0][1] = 17
    print(m)
    ```

??? success "Éléments de correction"
    ```text
    [[7, 8, 9], [17, 5, 6]] [[1, 2, 3], [17, 5, 6]] [[1, 2, 3], [17, 5, 6]]
    [[0, 17, 0], [0, 17, 0], [0, 17, 0], [0, 17, 0]]
    ```

    - `v` est un **nouveau** tableau, mais il contient les mêmes adresses que `u` : les deux tableaux partagent leurs lignes. Remplacer la ligne 0 de `u` ne touche pas `v`, alors que modifier la ligne 1, commune aux deux, se voit dans les deux. `w` est un deuxième nom de `v`.
    - `[0] * 3` est construit **une seule fois** ; `* 4` recopie quatre fois son adresse. Les quatre « lignes » sont donc la même ligne.

## 2. 📏 Comment grandit une liste Python { #listes }

[Python list implementation](https://www.laurentluce.com/posts/python-list-implementation/) – Laurent Luce, article de blog en anglais, écrit pour Python 2

**Ce qu'on y lit.** Laurent Luce ouvre le code source de Python, écrit en C. Une liste y est un tableau d'adresses, avec deux nombres : le nombre d'éléments présents et le nombre de cases **réservées**. L'article suit ensuite `append`, `insert`, `pop` et `remove`, et en déduit leur coût.

**L'intérêt en NSI.** En Première, on travaille avec des tableaux de taille fixe. L'article montre comment Python construit, à partir d'eux, la liste qui grandit utilisée en Terminale avec les [piles](../NSITerm/SD/C2C1.md). C'est la version écrite de la [conférence de Brandon Rhodes](videos.md#structures).

??? info "Hors programme"
    Le code source de Python, la surallocation et le coût amorti sont hors programme.

!!! warning "Attention : l'article date de Python 2"
    La règle d'agrandissement qu'il donne a changé depuis : avec un Python récent, on ne retrouve pas sa suite de capacités. C'est l'objet de l'activité.

!!! question "À faire"
    La capacité d'une liste est son nombre de cases réservées. Sur un ordinateur actuel, chaque case occupe 8 octets : on peut donc la mesurer avec `sys.getsizeof`.

    ```python
    import sys

    VIDE = sys.getsizeof([])


    def capacites_mesurees(n):
        """Renvoie les capacités successives d'une liste à laquelle on ajoute n éléments"""
        t = []
        resultat = []
        for i in range(n):
            t.append(i)
            capacite = (sys.getsizeof(t) - VIDE) // 8
            if len(resultat) == 0 or capacite != resultat[-1]:
                resultat.append(capacite)
        return resultat


    def capacites_simulees(regle, n):
        """Simule les capacités successives, quand la liste s'agrandit selon regle"""
        capacite = 0
        resultat = []
        for taille in range(1, n + 1):
            if taille > capacite:
                capacite = regle(taille)
                resultat.append(capacite)
        return resultat


    def regle_luce(taille):
        """Règle donnée dans l'article : taille + taille // 8, plus 3 ou 6"""
        if taille < 9:
            return taille + taille // 8 + 3
        return taille + taille // 8 + 6
    ```

    1. Afficher `capacites_simulees(regle_luce, 100)`. Retrouve-t-on la suite de l'article, 4, 8, 16, 25, 35, 46… ?
    2. Afficher `capacites_mesurees(100)`. La règle de l'article est-elle encore celle de votre Python ?
    3. Les versions récentes de Python ajoutent 6 à `taille + taille // 8`, puis arrondissent au multiple de 4 inférieur. Écrire la fonction `regle_recente`, et vérifier qu'elle reproduit la mesure.

??? success "Éléments de correction"
    1. Oui : la simulation donne 4, 8, 16, 25, 35, 46, 58, 72, 88, 106.
    2. Non : avec Python 3.13, on mesure 4, 8, 16, 24, 32, 40, 52, 64, 76, 92, 108. La règle a donc changé depuis l'article.
    3. Arrondir au multiple de 4 inférieur, c'est diviser par 4 puis multiplier par 4 :

    ```python
    def regle_recente(taille):
        """Règle des versions récentes de Python"""
        return (taille + taille // 8 + 6) // 4 * 4


    assert capacites_simulees(regle_recente, 100) == capacites_mesurees(100)
    ```

    Les deux règles ont le même principe : réserver environ un huitième de place en plus. Le coût d'un ajout reste donc constant **en moyenne**. Le texte explique encore très bien le principe ; seuls les nombres ont vieilli.

## 3. 🔺 Le tas binaire { #tas }

[Tas binaire](https://fr.wikipedia.org/wiki/Tas_binaire) – article de Wikipédia, en français

**Ce qu'on y lit.** Un tas binaire est un arbre binaire **complet** où chaque nœud est plus grand que ses enfants. On le range dans un simple tableau, sans aucun pointeur. L'article décrit l'insertion (on ajoute à la fin, puis on fait **remonter** l'élément), le retrait du maximum (on le remplace par le dernier, que l'on fait **descendre**), et une construction en temps linéaire.

**L'intérêt en NSI.** C'est l'implémentation classique de la **file de priorité**, et une belle application des [arbres binaires](../NSITerm/SD/C11C1b.md) : une opération coûte au plus la hauteur de l'arbre, soit environ $\log_2 n$. Il complète la [vidéo sur le tas](videos.md#tas), où l'on vérifie qu'un tableau est un tas.

??? info "Hors programme"
    Le tas, la file de priorité, le tri par tas et la construction en temps linéaire sont hors programme.

!!! warning "Attention : deux numérotations"
    L'article présente deux façons de numéroter les cases : la racine à l'indice 0 ou à l'indice 1. Avec un tableau Python, qui commence à 0, les enfants du nœud `i` sont en `2 * i + 1` et `2 * i + 2`, et son parent en `(i - 1) // 2`.

!!! question "À faire"
    Écrire la fonction `inserer(tas, v)`, qui ajoute `v` à un tas max sans en détruire la propriété. On utilise la fonction `est_tas_max` de la [page Vidéos](videos.md#tas), recopiée ici.

    ```python
    from random import randint


    def est_tas_max(t):
        """Renvoie True si le tableau t représente un tas max, False sinon"""
        for i in range(1, len(t)):
            if t[i] > t[(i - 1) // 2]:
                return False
        return True


    def inserer(tas, v):
        """Ajoute v au tas max tas, en conservant la propriété de tas"""
        ...


    tas = [16, 14, 10, 8, 7, 9, 3, 2, 4, 1]
    inserer(tas, 15)
    assert tas == [16, 15, 10, 8, 14, 9, 3, 2, 4, 1, 7]
    tas = []
    for _ in range(200):
        inserer(tas, randint(0, 1000))
        assert est_tas_max(tas)
    print("Tests réussis")
    ```

??? tip "Coup de pouce : l'idée"
    On place `v` à la fin du tableau. Tant qu'il n'est pas à la racine et qu'il est plus grand que son parent, on l'échange avec ce parent.

??? success "Éléments de correction"
    ```python
    def inserer(tas, v):
        """Ajoute v au tas max tas, en conservant la propriété de tas"""
        tas.append(v)
        i = len(tas) - 1
        while i > 0 and tas[i] > tas[(i - 1) // 2]:
            parent = (i - 1) // 2
            tas[i], tas[parent] = tas[parent], tas[i]
            i = parent
    ```

    Dans l'exemple, 15 est ajouté à l'indice 10, sous 7. Il est échangé avec 7, puis avec 14, et s'arrête sous 16. Chaque tour de boucle remonte d'un niveau : le nombre d'échanges ne dépasse jamais la hauteur de l'arbre.

## 4. 🌀 Labyrinthes et arbres { #labyrinthes }

[Modélisation mathématique d'un labyrinthe](https://fr.wikipedia.org/wiki/Mod%C3%A9lisation_math%C3%A9matique_d%27un_labyrinthe) – article de Wikipédia, en français

[Maze Generation: Aldous-Broder algorithm](https://weblog.jamisbuck.org/2011/1/17/maze-generation-aldous-broder-algorithm) – Jamis Buck, 17 janvier 2011, article de blog en anglais

**Ce qu'on y lit.** Un labyrinthe **parfait** relie chaque case à toutes les autres par un chemin et un seul. L'article de Wikipédia compte les murs à ouvrir et présente deux familles d'algorithmes de génération : la fusion de chemins et l'exploration exhaustive. Jamis Buck en présente un troisième, d'une simplicité étonnante : marcher **au hasard**, et abattre un mur chaque fois que l'on entre dans une case jamais visitée. Sa page propose une animation, à faire tourner.

**L'intérêt en NSI.** Une case est un sommet, un passage est une arête : un labyrinthe parfait est un **arbre**, c'est-à-dire un graphe connexe sans cycle ([cours sur les graphes](../NSITerm/SD/C13C1.md)). L'exploration exhaustive est exactement la méthode de la question 2 du [TP Labyrinthe](../NSITerm/ALGO/C10TP3.md), avec une pile. La vérification de l'activité utilise un [parcours en profondeur](../NSITerm/ALGO/C10C2.md).

??? info "Hors programme"
    Les arbres couvrants, l'algorithme d'Aldous-Broder, celui de Wilson et la structure Union-Find sont hors programme.

!!! warning "Attention : deux remarques sur l'article de Wikipédia"
    - Il dit que les chemins d'un labyrinthe parfait se représentent par des « graphes orientés acycliques ». Le mot le plus juste est plus simple : le labyrinthe lui-même est un **arbre**, sans orientation.
    - Il signale qu'une exploration **récursive** peut échouer sur un grand labyrinthe, faute de place dans la pile. Python limite la profondeur des appels récursifs à 1 000 par défaut : un labyrinthe de 40 × 40 cases peut déjà la dépasser. C'est une raison d'utiliser une pile, comme dans le TP.

!!! question "À faire"
    Les cases d'une grille de `n` lignes et `p` colonnes sont des couples `(i, j)`. Un passage entre deux cases voisines est rangé sous la forme d'un couple de cases, la plus petite en premier.

    ```python
    from random import choice, randrange


    def voisines(case, n, p):
        """Renvoie la liste des cases voisines de case dans une grille n x p"""
        i, j = case
        resultat = []
        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            if 0 <= i + di < n and 0 <= j + dj < p:
                resultat.append((i + di, j + dj))
        return resultat


    def aldous_broder(n, p):
        """Renvoie l'ensemble des passages d'un labyrinthe parfait n x p, et le nombre de pas"""
        case = (randrange(n), randrange(p))
        visitees = {case}
        passages = set()
        pas = 0
        while len(visitees) < n * p:
            suivante = choice(voisines(case, n, p))
            pas = pas + 1
            if suivante not in visitees:
                visitees.add(suivante)
                passages.add((min(case, suivante), max(case, suivante)))
            case = suivante
        return passages, pas
    ```

    1. Sans machine : combien de passages faut-il ouvrir pour relier toutes les cases d'une grille de $n \times p$ cases, sans créer de cycle ?
    2. Écrire la fonction `est_connexe(passages, n, p)`, qui vérifie par un parcours en profondeur que toutes les cases sont reliées à la case `(0, 0)`. En déduire un test qui vérifie que le résultat d'`aldous_broder(10, 10)` est bien un labyrinthe parfait.
    3. Afficher le nombre de pas pour une grille de 10 × 10, puis de 20 × 20. Pourquoi Jamis Buck qualifie-t-il cet algorithme d'inefficace ?

??? success "Éléments de correction"
    1. Un arbre à $k$ sommets a exactement $k - 1$ arêtes : il faut $n \times p - 1$ passages.
    2. Un graphe à $k$ sommets, connexe et avec $k - 1$ arêtes, est un arbre : les deux tests suffisent.

    ```python
    def est_connexe(passages, n, p):
        """Renvoie True si toutes les cases sont reliées à la case (0, 0)"""
        voisins = {}
        for a, b in passages:
            voisins.setdefault(a, []).append(b)
            voisins.setdefault(b, []).append(a)
        vues = {(0, 0)}
        pile = [(0, 0)]
        while len(pile) > 0:
            case = pile.pop()
            for autre in voisins.get(case, []):
                if autre not in vues:
                    vues.add(autre)
                    pile.append(autre)
        return len(vues) == n * p


    passages, pas = aldous_broder(10, 10)
    assert len(passages) == 10 * 10 - 1
    assert est_connexe(passages, 10, 10)
    ```

    3. Il faut quelques milliers de pas pour 100 cases, et plusieurs dizaines de milliers pour 400 cases, alors que 99 et 399 passages suffisent. La marche repasse sans cesse par des cases déjà visitées, surtout à la fin, quand il ne reste que quelques cases isolées à trouver. Sa qualité est ailleurs : il tire **chaque** labyrinthe parfait possible avec la même probabilité, ce que ne fait pas l'exploration exhaustive.

## 5. 🧱 La pile, les registres et l'assembleur { #pile }

[Hack the virtual memory: the stack, registers and assembly code](https://blog.holbertonschool.com/hack-virtual-memory-stack-registers-assembly-code/) – Holberton School, 2017, article de blog en anglais. **Prérequis** : le langage C, en particulier les pointeurs, et la ligne de commande Linux.

**Ce qu'on y lit.** Que se passe-t-il vraiment quand une fonction est appelée ? L'article compile de petits programmes en C, puis lit le code machine produit, en assembleur x86-64. On y voit la fonction réserver sa place sur la **pile**, ranger ses variables locales, puis rendre la main grâce à une **adresse de retour** stockée juste à côté. Pour finir, l'auteur modifie cette adresse, et son programme exécute une fonction qu'il n'a jamais appelée.

**L'intérêt en NSI.** On y retrouve les registres et le langage machine du [cours sur l'architecture de von Neumann](../NSI1/C4/C4C2.md), et la **pile d'appels** qui rend possible la [récursivité](../NSITerm/LP2/C1C1.md). Le dernier exemple montre aussi pourquoi un débordement de tableau, en C, est une faille de sécurité, et pas un simple bug.

??? info "Hors programme"
    Le langage C, l'assembleur x86-64, les registres `rbp` et `rsp` et la mémoire virtuelle sont hors programme.

!!! warning "Attention : un texte de 2017, sur une machine précise"
    L'auteur travaille sous Ubuntu 14.04, avec gcc 4.8. Avec un système et un compilateur récents, les adresses et une partie du code produit seront différentes. Et comme l'auteur, on ne fait ces expériences que sur ses **propres** programmes.

!!! question "À faire"
    Python aussi empile un « cadre » à chaque appel de fonction, et limite le nombre de cadres empilés.

    ```python
    import sys


    def descendre(n):
        """Renvoie la profondeur atteinte avant que Python refuse un appel de plus"""
        try:
            return descendre(n + 1)
        except RecursionError:
            return n


    print(sys.getrecursionlimit(), descendre(1))
    ```

    1. Exécuter ce programme. Comparer les deux nombres affichés.
    2. Dessiner la pile d'appels de `factorielle(3)`, au moment où `factorielle(1)` s'exécute, avec la fonction récursive du cours. Que contient chaque cadre ?

??? success "Éléments de correction"
    1. La limite est de 1 000 par défaut, et `descendre` s'arrête un peu avant : quelques cadres sont déjà occupés par le programme principal et par `print`. Sans cette limite, une récursion sans fin finirait par épuiser la mémoire.
    2. Trois cadres sont empilés : `factorielle(3)`, `factorielle(2)` et, au sommet, `factorielle(1)`. Chacun contient **son propre** `n` et l'endroit où reprendre le calcul, qui attend le résultat de l'appel suivant : c'est l'équivalent de l'adresse de retour de l'article.
