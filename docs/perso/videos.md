# 🎬 Vidéos : pour aller plus loin

Cette page s'adresse à celles et ceux qui ont envie d'**autre chose** que le cours. Rien de ce qui est signalé « hors programme » n'est exigible au baccalauréat. En revanche, chaque vidéo part d'une notion vue en classe et montre ce qu'il y a derrière.

!!! tip "Méthode : regarder une conférence en anglais"
    - Activer les sous-titres **anglais** plutôt que la traduction automatique : les mots techniques y sont mieux rendus.
    - Regarder par tranches de 10 minutes, l'éditeur Python ouvert à côté.
    - S'arrêter dès qu'un résultat surprend, et le **vérifier sur machine**.
    - Noter trois choses : une idée comprise, une idée à creuser, une question. C'est un bon point de départ pour un projet ou pour le Grand oral.

| Vidéo | Quand la regarder | Par rapport au programme |
|:--|:--|:--|
| [1. Programmation dynamique](#dynamique) | après le chapitre X (Terminale) | au programme, puis prolongement |
| [2. Le tas et le tri par tas](#tas) | après le chapitre XI (Terminale) | hors programme |
| [3. Les structures de données en mémoire](#structures) | après le chapitre VI (Terminale) | hors programme |
| [4. La gestion de la mémoire en Python](#memoire) | après le chapitre VI (Terminale) | hors programme |
| [5. Le créateur de Python répond aux critiques](#guido) | après le chapitre XII (Terminale) | prolongement |
| [6. Une histoire de la programmation](#histoire) | en Terminale, avec un bon niveau d'anglais | culture |
| [7. Des vidéos courtes en français](#francais) | dès la Première pour certaines | variable |

## 1. 🧗 Programmation dynamique { #dynamique }

[Dynamic Programming I: Fibonacci, Shortest Paths](https://www.youtube.com/watch?v=OQ5jsbhAv_M) – Erik Demaine, MIT, 2011, en anglais ([transcription](https://www.ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/3eb48db83a86800455567bc7daa7c0f9_OQ5jsbhAv_M.pdf) et [notes de cours](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/b6d4083131dd16e7d97f56d04b6e858f_MIT6_006F11_lec19.pdf))

**Ce qu'on y voit.** Le début est en terrain connu : Fibonacci, d'abord naïf, puis avec mémoïsation, puis de bas en haut. Erik Demaine en tire une règle de calcul du coût, le nombre de sous-problèmes multiplié par le temps passé sur chacun. Il applique ensuite la même recette à un problème qui n'a rien à voir en apparence : le plus court chemin dans un graphe.

**L'intérêt en NSI.** La première moitié fait réviser le [cours sur la programmation dynamique](../NSITerm/ALGO/C10C4.md). La seconde relie trois chapitres : la récursivité, les graphes et le [routage](../NSITerm/ARSE/C9C1.md), car on y retrouve l'algorithme de Bellman-Ford, dont le principe est utilisé par le protocole RIP.

??? info "Hors programme"
    La programmation dynamique **est** au programme de Terminale. L'algorithme de Bellman-Ford, le tri topologique et les démonstrations de coût sur les graphes ne le sont pas.

!!! question "À faire"
    Voici un graphe orienté pondéré, donné par les **prédécesseurs** de chaque sommet :

    ```python
    pred = {
        "A": {},
        "B": {"A": 4, "C": 1},
        "C": {"A": 2, "D": 1},
        "D": {"B": 5},
    }
    ```

    1. Ce graphe contient un cycle. Lequel ?
    2. Pourquoi la fonction récursive « distance de A à v = minimum, sur les prédécesseurs u de v, de la distance de A à u plus le poids de l'arc » ne se termine-t-elle pas ?
    3. Demaine ajoute un paramètre `k`, le nombre maximal d'arcs autorisés. Écrire `distance(v, k)` avec mémoïsation, et calculer la distance de A à D.

??? success "Éléments de correction"
    1. Le cycle est B → D → C → B.
    2. Pour connaître la distance de B, il faut celle de C, qui demande celle de D, qui demande celle de B. La mémoïsation n'y change rien : la valeur de B n'est pas encore calculée quand on en a besoin.
    3. Avec `k`, chaque appel récursif porte sur `k - 1` : il y a un variant, donc la fonction se termine. Comme les poids sont positifs, un plus court chemin ne repasse jamais par un même sommet : il a au plus 3 arcs dans un graphe à 4 sommets.

    ```python
    memo = {}


    def distance(v, k):
        """Renvoie le poids minimal d'un chemin de A à v utilisant au plus k arcs"""
        if v == "A":
            return 0
        if k == 0:
            return float("inf")
        if (v, k) not in memo:
            meilleur = float("inf")
            for u in pred[v].keys():
                meilleur = min(meilleur, distance(u, k - 1) + pred[v][u])
            memo[(v, k)] = meilleur
        return memo[(v, k)]


    assert distance("B", 1) == 4
    assert distance("B", 2) == 3
    assert distance("D", 3) == 8
    ```

    Passer par C pour aller en B coûte 3 au lieu de 4 : il a fallu autoriser deux arcs pour le découvrir.

## 2. 🔺 Le tas et le tri par tas { #tas }

[Heaps and Heap Sort](https://www.youtube.com/watch?v=B7hVxCmfPtM) – Srini Devadas, MIT, 2011, en anglais ([transcription](https://www.ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/ebf9f8cb1129d112a39066990693ca6f_B7hVxCmfPtM.pdf) et [diapositives](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/8ebfeb1c645b10b3709919603e7d51be_MIT6_006F11_lec04.pdf))

**Ce qu'on y voit.** Le cours part d'un type abstrait, la **file de priorité** : on y insère des éléments et on en retire toujours le plus grand. Il cherche ensuite une bonne implémentation et trouve le **tas**, un arbre binaire rangé dans un simple tableau, sans aucun pointeur. Un nouvel algorithme de tri en découle presque gratuitement.

**L'intérêt en NSI.** C'est un exemple parfait de la démarche du programme : une interface d'abord, une implémentation ensuite. On y réutilise les [arbres binaires](../NSITerm/SD/C11C1b.md), leur hauteur et le logarithme, et on obtient un tri en $\mathcal{O}(n \log_2 n)$ qui, contrairement au [tri fusion](../NSITerm/ALGO/C10C1.md) habituel, travaille directement dans le tableau.

??? info "Hors programme"
    Ni la file de priorité, ni le tas, ni le tri par tas ne figurent au programme. Ce sont des classiques de première année après le bac.

!!! warning "Attention : deux différences avec nos habitudes"
    - Dans la vidéo, les indices commencent à **1** : les enfants du nœud `i` sont en `2 * i` et `2 * i + 1`. Avec un tableau Python, qui commence à 0, ils sont en `2 * i + 1` et `2 * i + 2`.
    - Un tas n'est **pas** un arbre binaire de recherche : un parent est plus grand que ses deux enfants, mais rien n'ordonne la gauche par rapport à la droite.

!!! question "À faire"
    1. Dessiner l'arbre représenté par le tableau `[16, 14, 10, 8, 7, 9, 3, 2, 4, 1]`.
    2. Écrire une fonction `est_tas_max(t)` qui renvoie `True` si chaque nœud est supérieur ou égal à ses enfants, `False` sinon.
    3. Un tableau trié dans l'ordre décroissant est-il toujours un tas ? Et la réciproque ?

??? success "Éléments de correction"
    Il suffit de comparer chaque élément, sauf la racine, à son parent, qui se trouve à l'indice `(i - 1) // 2`.

    ```python
    def est_tas_max(t):
        """Renvoie True si le tableau t représente un tas max, False sinon"""
        for i in range(1, len(t)):
            if t[i] > t[(i - 1) // 2]:
                return False
        return True


    assert est_tas_max([16, 14, 10, 8, 7, 9, 3, 2, 4, 1])
    assert not est_tas_max([16, 4, 10, 14, 7, 9, 3, 2, 8, 1])
    assert est_tas_max([])
    ```

    Un tableau décroissant est toujours un tas, car le parent est placé avant ses enfants. La réciproque est fausse : le premier tableau est un tas et il n'est pas trié.

    Pour continuer, le module `heapq` de Python fournit un tas **min** tout fait.

## 3. 🦆 Les structures de données en mémoire { #structures }

[All Your Ducks In A Row](https://www.youtube.com/watch?v=fYlnfvKVDoM&t=331s) – Brandon Rhodes, PyCon 2014, en anglais (30 min ; le lien saute l'attente du début) ([diapositives](https://rhodesmill.org/brandon/slides/2014-04-pycon/data-structures))

**Ce qu'on y voit.** La mémoire de l'ordinateur n'est qu'une longue suite d'octets numérotés. Comment fabriquer avec cela des tableaux, des p-uplets, des listes Python, des dictionnaires ? Brandon Rhodes les construit un par un, puis annonce la structure « la plus dangereuse » de Python : la **liste** !

| Début | Sujet | À relier à |
|:--|:--|:--|
| [7:30](https://www.youtube.com/watch?v=fYlnfvKVDoM&t=450s) | Octets, adresses, et pourquoi `t[i]` est immédiat | tableaux, [cours C6C1](../NSITerm/SD/C6C1.md), section 6 |
| [16:13](https://www.youtube.com/watch?v=fYlnfvKVDoM&t=973s) | L'indirection : Python range des adresses, pas des objets | partage de cellules, [cours C6C1](../NSITerm/SD/C6C1.md), section 5.4 |
| [19:05](https://www.youtube.com/watch?v=fYlnfvKVDoM&t=1145s) | Comment une liste peut grandir sans tout recopier | [piles et files](../NSITerm/SD/C2C1.md) |
| [24:32](https://www.youtube.com/watch?v=fYlnfvKVDoM&t=1472s) | Pourquoi la liste est « dangereuse » | coût des opérations d'une [file](../NSITerm/SD/C2C1.md) |
| [26:53](https://www.youtube.com/watch?v=fYlnfvKVDoM&t=1613s) | Le dictionnaire : échanger de la place contre du temps | table de hachage, [cours C6C2b](../NSITerm/SD/C6C2b.md), section 2.2 |
| [33:59](https://www.youtube.com/watch?v=fYlnfvKVDoM&t=2039s) | Où sont passés les listes chaînées et les arbres ? | [arbres binaires](../NSITerm/SD/C11C1b.md) |

**L'intérêt en NSI.** Le cours affirme que l'accès à `t[i]` se fait en temps constant, et qu'insérer en tête d'un tableau coûte cher. Ici, on voit **pourquoi**. À retenir aussi, sa méthode pour juger un algorithme : se demander ce qu'il coûte pour mille éléments, puis pour un million. Si le coût gagne deux fois plus de zéros que les données, il est quadratique.

??? info "Hors programme"
    La représentation en mémoire des types Python, la surallocation des listes, le coût amorti et les modules `array`, `struct` ou `heapq` sont hors programme.

!!! warning "Attention : la vidéo date de 2014"
    - Elle dit qu'un dictionnaire oublie l'ordre de ses clés. Ce n'est plus vrai : depuis Python 3.7, un `dict` conserve l'ordre d'insertion.
    - Les tailles successives d'une liste qu'elle annonce (par exemple 1 120 cases au 991e ajout) ont changé depuis. Le principe reste le même.

!!! question "À faire"
    **1. Sans place libre.** Imaginons une liste qui ne réserve aucune case d'avance : à chaque ajout, il faut recopier toutes les adresses déjà présentes. Combien de copies pour construire ainsi une liste de 10 éléments ? De 1 000 ? D'un million ?

    **2. Avec de la place libre.** Exécuter ce programme, puis expliquer pourquoi la taille n'augmente pas à chaque ajout.

    ```python
    import sys

    t = []
    taille = sys.getsizeof(t)
    for i in range(50):
        t.append(i)
        nouvelle = sys.getsizeof(t)
        if nouvelle != taille:
            print(len(t), "éléments :", nouvelle, "octets")
            taille = nouvelle
    ```

    **3. Le piège.** Ces deux fonctions vident une liste. Prévoir laquelle est la plus lente, puis mesurer.

    ```python
    from time import perf_counter


    def vider_par_la_fin(n):
        t = [0] * n
        while len(t) > 0:
            t.pop()


    def vider_par_le_debut(n):
        t = [0] * n
        while len(t) > 0:
            t.pop(0)


    for n in [10_000, 20_000, 40_000]:
        for vider in [vider_par_la_fin, vider_par_le_debut]:
            debut = perf_counter()
            vider(n)
            print(n, vider.__name__, round(perf_counter() - debut, 3), "s")
    ```

    **4. Pour débattre.** Brandon Rhodes soutient que les listes chaînées n'ont presque plus d'intérêt en Python. Pourquoi les étudie-t-on quand même ?

??? success "Éléments de correction"
    1. Au $k$-ième ajout, on recopie $k - 1$ adresses. Pour $n$ éléments, cela fait $0 + 1 + \dots + (n - 1) = \dfrac{n(n-1)}{2}$ copies : 45 pour 10 éléments, 499 500 pour 1 000, et presque **500 milliards** pour un million. Trois zéros de plus sur les données, six de plus sur le coût : il est quadratique.
    2. Quand la place manque, Python réserve **plus** de cases que nécessaire. Les ajouts suivants remplissent ces cases libres et ne coûtent presque rien. Un ajout isolé peut donc coûter $\mathcal{O}(n)$, mais $n$ ajouts successifs coûtent $\mathcal{O}(n)$ au total : on parle de coût constant **amorti**.
    3. `pop(0)` décale toutes les adresses restantes d'une case. Vider la liste par le début est donc quadratique : quand `n` double, la durée est multipliée par 4 environ, parfois davantage. Par la fin, elle ne fait que doubler. C'est pourquoi une file ne s'implémente pas naïvement avec `pop(0)`.
    4. Quelques pistes : en Python, une liste chaînée ajoute des liens à des objets qui sont déjà désignés par des adresses, et prend donc plus de place. Mais elle permet de comprendre les références et la récursivité, elle prépare aux arbres, et elle reste utile dans d'autres langages. Rhodes le signale lui-même : `deque`, la file de Python, en cache une.

## 4. ♻️ La gestion de la mémoire en Python { #memoire }

[Memory Management in Python – The Basics](https://www.youtube.com/watch?v=F6u5rhUQ6dU) – Nina Zakharenko, PyCon 2016, en anglais (27 min) ([diapositives](https://speakerdeck.com/pycon2016/nina-zakharenko-memory-management-in-python-the-basics))

**Ce qu'on y voit.** En Python, une variable est un **nom** accroché à un objet. Python compte combien de références mènent à chaque objet ; quand le compte tombe à zéro, il libère la mémoire. Mais que se passe-t-il quand deux objets se désignent l'un l'autre ? C'est là qu'intervient le **ramasse-miettes**.

C'est la conférence en anglais **la plus accessible** de cette page : débit posé, vocabulaire expliqué au fur et à mesure, sous-titres anglais de bonne qualité.

| Début | Sujet | À relier à |
|:--|:--|:--|
| [3:01](https://www.youtube.com/watch?v=F6u5rhUQ6dU&t=181s) | Des noms, des références, des objets | effets de bord, [cours C6C1](../NSITerm/SD/C6C1.md), section 5 |
| [8:40](https://www.youtube.com/watch?v=F6u5rhUQ6dU&t=520s) | Compter les références pour libérer la mémoire | [programmation objet](../NSITerm/SD/C3C1.md) |
| [11:13](https://www.youtube.com/watch?v=F6u5rhUQ6dU&t=673s) | Le cas qui résiste : les cycles | [graphes](../NSITerm/SD/C13C1.md), détection de cycle |
| [13:15](https://www.youtube.com/watch?v=F6u5rhUQ6dU&t=795s) | Marquer ce qui est accessible, balayer le reste | [parcours de graphes](../NSITerm/ALGO/C10C2.md) |
| [22:32](https://www.youtube.com/watch?v=F6u5rhUQ6dU&t=1352s) | Le GIL : un seul fil d'exécution à la fois | [processus](../NSITerm/ARSE/C7C1.md) |

**L'intérêt en NSI.** C'est l'explication de fond des effets de bord et du danger du partage de cellules. C'est aussi une très belle application des graphes : les objets sont des sommets, les références des arcs. Trouver ce qui sert encore, c'est **parcourir** le graphe depuis les noms du programme ; tout ce que le parcours n'atteint pas peut être détruit.

??? info "Hors programme"
    Le comptage de références, le ramasse-miettes, `__slots__` et le verrou global de l'interpréteur (GIL) sont hors programme.

!!! warning "Attention : trois précisions"
    - **À 4:23.** Après `x = 300` et `y = 300`, il n'y a qu'un seul objet 300 dans son exemple. Ce n'est pas une règle du langage : cela dépend de la façon dont le code est exécuté. Pour comparer des valeurs, on utilise `==`, jamais `is`.
    - **À 19:57.** Elle dit que `__slots__` remplace le dictionnaire des attributs par un p-uplet. C'est une image : les attributs restent **modifiables**. Seul l'ajout d'un attribut non prévu est refusé.
    - **À 24:43.** Elle présente le GIL comme installé pour toujours. Depuis, une variante de Python **sans** GIL est apparue avec la version 3.13.

!!! question "À faire"
    **1. Compter à la main.** Voici l'exemple de la conférence (à 11:13), avec nos notations. Dessiner les trois cellules et leurs liens. Combien de références mènent à chacune ? Et après les trois dernières lignes ?

    ```python
    class Cellule:
        def __init__(self, valeur):
            self.valeur = valeur
            self.suivant = None


    racine = Cellule("racine")
    gauche = Cellule("gauche")
    droite = Cellule("droite")
    racine.suivant = gauche
    gauche.suivant = droite
    droite.suivant = gauche

    racine = None
    gauche = None
    droite = None
    ```

    **2. Vérifier.** La méthode `__del__` est appelée par Python juste avant la destruction d'un objet. Prévoir l'affichage de ce programme, **puis** l'exécuter.

    ```python
    import gc


    class Cellule:
        def __init__(self, valeur):
            self.valeur = valeur
            self.suivant = None

        def __del__(self):
            print("destruction de la cellule", self.valeur)


    gc.disable()  # on suspend le passage automatique du ramasse-miettes

    racine = Cellule("racine")
    gauche = Cellule("gauche")
    droite = Cellule("droite")
    racine.suivant = gauche
    gauche.suivant = droite
    droite.suivant = gauche

    print("On efface les noms")
    racine = None
    gauche = None
    droite = None

    print("On lance le ramasse-miettes")
    gc.collect()
    ```

??? success "Éléments de correction"
    1. Au départ : une référence vers `racine` (son nom), trois vers `gauche` (son nom, `racine` et `droite`), deux vers `droite` (son nom et `gauche`). Une fois les noms effacés, plus rien ne mène à la racine : elle est détruite, et son lien vers `gauche` disparaît avec elle. Il reste **une** référence vers `gauche` et **une** vers `droite` : elles se tiennent l'une l'autre.

    2. L'affichage le confirme :

    ```text
    On efface les noms
    destruction de la cellule racine
    On lance le ramasse-miettes
    destruction de la cellule gauche
    destruction de la cellule droite
    ```

    Aucun des deux derniers compteurs ne peut tomber à zéro, alors que le programme ne peut plus atteindre ces cellules. Il faut le ramasse-miettes pour s'en apercevoir.

## 5. 🐍 Le créateur de Python répond aux critiques { #guido }

[Keynote](https://www.youtube.com/watch?v=EBRMq2Ioxsc) – Guido van Rossum, PyCon **2012**, en anglais (1 h)

**Ce qu'on y voit.** Guido van Rossum passe en revue, avec humour, les reproches adressés à Python. Trois passages se regardent séparément :

| Début | Sujet | À relier à |
|:--|:--|:--|
| [18:42](https://www.youtube.com/watch?v=EBRMq2Ioxsc&t=1122s) | Un langage à typage dynamique est-il moins sûr ? | [mise au point et bugs](../NSITerm/LP2/C5C1.md) |
| [44:21](https://www.youtube.com/watch?v=EBRMq2Ioxsc&t=2661s) | Python est-il un langage fonctionnel ? | [paradigmes](../NSITerm/LP2/C12C1.md) |
| [54:01](https://www.youtube.com/watch?v=EBRMq2Ioxsc&t=3241s) | Compteur de références et ramasse-miettes | [vidéo 4](#memoire) |

**L'intérêt en NSI.** Un langage n'est pas tombé du ciel : c'est une suite de **choix**, discutables et discutés. Sur le typage, il rappelle qu'un compilateur ne voit pas qu'on mélange des pouces et des centimètres : rien ne remplace les tests. Sur le style fonctionnel, il répond que disposer de `map`, `filter` et `lambda` ne suffit pas. Il conseille pourtant d'apprendre un langage fonctionnel, puis d'en employer les idées là où elles conviennent : transformer des données, par exemple, mais pas copier des fichiers.

!!! question "À faire"
    Préparer une réponse orale de deux minutes, avec un exemple de code : « Python est-il un langage fonctionnel ? » Distinguer un langage qui **permet** un style et un langage qui l'**impose**.

## 6. 🕰️ Une histoire de la programmation { #histoire }

[The History of Programming](https://www.youtube.com/watch?v=Tr9E_vzKRVo) – Mark Rendle, DevCon 2016, en anglais (1 h 05)

**Ce qu'on y voit.** Une traversée au pas de course, des automates d'Héron d'Alexandrie jusqu'à TypeScript. Le fil conducteur : le programme « Hello World » écrit dans des dizaines de langages. On y croise le métier à tisser de Jacquard, Ada Lovelace, Grace Hopper, Fortran, Lisp, Simula, Smalltalk, C, et même Intercal, un langage-canular dont le compilateur se plaint si le programme ne dit pas assez « s'il vous plaît ».

**L'intérêt en NSI.** Elle illustre deux points du programme : la diversité des langages, et leur parenté. Mark Rendle montre bien, par exemple, ce que Smalltalk apportait : des objets qui s'envoient des **messages**, idée souvent oubliée au profit de l'héritage.

!!! warning "Attention : un spectacle, pas une source"
    Mark Rendle est un humoriste autant qu'un informaticien : mauvaise foi assumée, quelques grossièretés, et plusieurs erreurs historiques. Ne rien recopier sans vérifier.

!!! question "À faire"
    Voici trois affirmations de la conférence. Chacune contient au moins une erreur : la trouver, et citer une source fiable.

    1. À 6:02 : Ada Lovelace a traduit un texte de l'**italien** vers l'anglais.
    2. À 5:07 : le musée des sciences de Londres a construit la **machine analytique** de Babbage.
    3. À 8:51 : l'ordinateur Colossus était fait de **relais** télégraphiques, et il servait contre la machine **Enigma**.

??? success "Éléments de correction"
    1. L'auteur, Luigi Menabrea, était italien, mais son article de 1842 est écrit en **français**. Ada Lovelace y a ajouté de longues notes, plus célèbres que l'article.
    2. La machine analytique n'a **jamais** été construite. Le musée a construit la machine à différences n° 2, un autre projet de Babbage, qui n'est pas programmable.
    3. Le calcul de Colossus reposait sur des **tubes à vide**, et la machine attaquait le chiffre de **Lorenz**. Contre Enigma, on utilisait une autre machine, la « Bombe ».

    Pour vérifier : [Computer History Museum](https://www.computerhistory.org/babbage/history) pour Babbage et Lovelace, [Crypto Museum](https://cryptomuseum.com/crypto/colossus) pour Colossus.

## 7. 🗼 Des vidéos courtes en français { #francais }

La chaîne [Wandida](https://www.youtube.com/c/Wandida) est née à l'EPFL (École polytechnique fédérale de Lausanne). C'est la meilleure porte d'entrée pour qui n'est pas à l'aise en anglais.

| Vidéo | Durée | Ce qu'on y voit | Quand la regarder |
|:--|:--|:--|:--|
| [Complexité d'un algorithme](https://www.youtube.com/watch?v=exaHKrP6RsA) | 8 min | trois algorithmes de recherche dans une liste, de plus en plus rapides | dès la Première (fin récursive : Terminale) |
| [Au cœur de Google : PageRank](https://www.youtube.com/watch?v=wR0wVxK3m_o) | 10 min | un lien entre deux pages compte comme un vote | après les graphes (hors programme) |
| [Décidabilité et indécidabilité](https://www.youtube.com/watch?v=PsTcL7KlGBg) | 7 min | la démonstration de Turing pour le problème de l'arrêt | avec le [cours de calculabilité](../NSITerm/ALGO/C16C1.md) (au programme) |
| [P versus NP](https://www.youtube.com/watch?v=rkDlTQFucBM) | 10 min | vérifier une solution est-il plus facile que la trouver ? | en Terminale (hors programme) |
| [Le codage de Huffman](https://www.youtube.com/watch?v=UAY-wpHZCs4) | 7 min | un arbre binaire pour compresser un texte | après les arbres (hors programme) |

Les quatre premières sont de Rachid Guerraoui, la dernière d'Olivier Lévêque.

!!! warning "Attention : trois précisions"
    - **Complexité.** Le premier algorithme recalcule la taille de la liste à chaque tour, d'où un coût en $\mathcal{O}(n^2)$. En Python, `len(t)` est immédiat : la même boucle y serait en $\mathcal{O}(n)$.
    - **Huffman.** Ce codage est le meilleur parmi ceux qui codent chaque lettre **séparément**. D'autres méthodes, qui codent plusieurs lettres à la fois, peuvent faire mieux.
    - **P versus NP.** Les idées de P et de NP sont bien expliquées, mais l'exemple de la « clique » est mal choisi. Une vraie clique est un groupe où **toutes** les personnes sont reliées deux à deux ; chercher une clique de taille donnée est un problème réputé difficile. La vidéo donne une autre définition, bien plus facile à traiter : c'est l'objet du défi ci-dessous.

!!! question "À faire"
    **Le défi : prendre la vidéo en défaut.** Voici sa définition (à 4:48) : un groupe non vide d'utilisateurs convient si **chaque publication** d'un membre est aimée par **au moins un autre** membre du groupe. La vidéo propose d'essayer tous les groupes possibles, soit environ $2^n$ essais.

    On suppose que chacun a publié au moins une fois. Pour chaque utilisateur, on donne la liste de ses publications, et pour chaque publication la liste des personnes qui l'aiment :

    ```python
    aime = {
        "A": [["B"], ["C"]],
        "B": [["A"]],
        "C": [["B", "D"]],
        "D": [[]],
    }
    ```

    1. L'utilisateur D peut-il faire partie d'un groupe qui convient ?
    2. En déduire un algorithme qui trouve un groupe qui convient, s'il en existe un, sans essayer tous les groupes. Le programmer.
    3. Justifier que son coût est polynomial.

??? success "Éléments de correction"
    1. Non : personne n'aime sa publication. D n'appartient à aucun groupe qui convient.
    2. On part de **tout le monde** et on retire ceux qui ont une publication que personne d'autre n'aime dans le groupe. Ces départs peuvent en provoquer d'autres : on recommence tant que le groupe diminue. Une personne retirée ne pouvait appartenir à aucun groupe qui convient ; s'il reste quelqu'un à la fin, le groupe restant convient.

    ```python
    def est_soutenu(u, groupe, aime):
        """Renvoie True si chaque publication de u est aimée par un autre membre du groupe"""
        for fans in aime[u]:
            trouve = False
            for v in fans:
                if v != u and v in groupe:
                    trouve = True
            if not trouve:
                return False
        return True


    def plus_grand_groupe(aime):
        """Renvoie le plus grand groupe qui convient (liste vide s'il n'y en a pas)"""
        groupe = [u for u in aime.keys()]
        taille = len(groupe) + 1
        while len(groupe) < taille:
            taille = len(groupe)
            groupe = [u for u in groupe if est_soutenu(u, groupe, aime)]
        return groupe


    assert plus_grand_groupe(aime) == ["A", "B", "C"]
    assert plus_grand_groupe({"A": [["B"]], "B": [["C"]], "C": [[]]}) == []
    ```

    3. Chaque tour, sauf le dernier, retire au moins une personne : il y a au plus $n + 1$ tours. Un tour examine une fois chaque mention « j'aime », en cherchant son auteur dans le groupe. Le coût est donc polynomial, très loin de $2^n$.

    Cela ne démontre évidemment pas que P = NP : seulement que l'exemple de la vidéo n'est pas celui qu'elle annonce.

## 8. 🔌 Deux chaînes pour bricoler { #chaines }

- [Learn Linux TV](https://www.youtube.com/c/LearnLinuxtv), en anglais : administration d'un système Linux, avec notamment une série de 18 épisodes sur les scripts Bash. Elle prolonge le [travail en ligne de commande](../NSI1/C1/C1C2.md) de Première.
- [Derek Molloy](https://www.youtube.com/c/DerekMolloyatDCU), en anglais : électronique numérique et Linux embarqué sur BeagleBone et Raspberry Pi, par un professeur de la Dublin City University. À voir avant un projet avec des capteurs ou un objet connecté.
