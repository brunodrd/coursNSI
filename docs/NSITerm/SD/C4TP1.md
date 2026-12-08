# TP : Piles et Files au service d'un mini-jeu en ligne

> _Retrouver ce TP sur Capytale 5dc9-11949293_.

## Contexte

On simule (en console, sans réseau réel) les coulisses techniques d'un petit jeu en ligne à deux joueurs : un **Morpion**. Deux briques indépendantes du jeu s'appuient directement sur les structures de données vues en cours :

- une **salle d'attente** qui apparie les joueurs dans l'ordre d'arrivée → une **file** ;
- un système **d'annulation / rejeu de coups** → une ou deux **piles**.

> 📌 On n'écrit pas de vrai serveur réseau: tout est simulé dans un seul programme Python, avec des listes de "joueurs" et des scénarios de coups déjà écrits à l'avance. L'objectif est la manipulation des structures de données, pas la programmation réseau.

## Objectifs

- Réutiliser et adapter les interfaces `Pile` et `File` vues en cours dans un contexte nouveau.
- Manipuler deux piles ensemble pour construire un mécanisme *annuler / rejouer*.
- Comparer expérimentalement deux implémentations de file sur un jeu de données volumineux.

---

## 1 — La salle d'attente (file)

Quand un joueur clique sur "Jouer", il est mis en file d'attente. Dès que deux joueurs sont disponibles, on les apparie et on crée une partie.

**À faire :**

1. Reprendre l'implémentation triviale de la file (liste Python, `append`/`pop(0)`) du cours.
2. Écrire la fonction `apparier(file_attente)` qui :
   - si la file contient au moins 2 joueurs, en défile deux et renvoie le couple `(joueur1, joueur2)` ;
   - sinon renvoie `None`.
3. Simuler l'arrivée de 6 joueurs (`'Alice'`, `'Bob'`, `'Chloé'`, ...) dans la file, puis appeler `apparier` en boucle jusqu'à ce que la file soit épuisée. Afficher les paires formées, dans l'ordre.

**Squelette fourni :**


```python
def creer_file():
    return []

def enfiler(f, x):
    f.append(x)

def defiler(f):
    assert not est_file_vide(f), "Erreur file vide"
    return f.pop(0)

def est_file_vide(f):
    return len(f) == 0

def apparier(file_attente):
    # à compléter
    ...

# Simulation
file_attente = creer_file()
for joueur in ['Alice', 'Bob', 'Chloé', 'David', 'Emma', 'Farid']:
    enfiler(file_attente, joueur)

# à compléter : appeler apparier() en boucle et afficher les paires
```

**Question de compréhension :** pourquoi une **pile** serait-elle un mauvais choix pour la salle d'attente ? Donnez un exemple concret où ça se verrait (nombre de joueurs impair, ordre d'arrivée...).

---

## 2 — Historique des coups et annulation (pile)

Chaque coup joué au Morpion est une paire `(position, symbole)`, par exemple `(4, 'X')` pour "X joue au centre". On empile chaque coup joué. Le bouton **Annuler** dépile le dernier coup et l'enlève de la grille.

**À faire :**

1. On modélise la grille comme une liste de 9 cases (`None` si vide, `'X'` ou `'O'` sinon). Écrire une fonction `creer_grille()` qui renvoie une grille ainsi qu'une fonction `afficher_grille(grille)` qui prend en paramètre une grille et l'affiche sous la forme d'une matrice 3X3.
2. Écrire `jouer_coup(grille, historique, position, symbole)` qui place le symbole sur la grille **et** empile le coup dans `historique`.
3. Écrire `annuler_coup(grille, historique)` qui dépile le dernier coup et remet la case correspondante à `None`. Gérer le cas où l'historique est vide (rien à annuler).
4. Simuler une partie de 5 coups, afficher la grille, annuler les deux derniers coups, afficher à nouveau la grille.

**Question de compréhension :** que se passe-t-il si on annule un coup, puis qu'on en rejoue un **différent** (pas un rejeu) ? Le coup annulé peut-il encore être "rejoué" après ça ? Pourquoi ?

*(cette dernière question prépare la suite ...)*

---

## 3 — Rejouer un coup annulé (deux piles)

On veut maintenant un bouton **Rejouer**, qui remet en place le dernier coup annulé — tant qu'aucun nouveau coup n'a été joué entre-temps. C'est exactement le même principe que la file à deux piles vue en cours, mais appliqué à un problème différent : ici, les deux piles ne servent pas à inverser un ordre, mais à séparer *ce qui est actif* de *ce qui est annulé*.

**À faire :**

1. Créer une pile supplémentaire `annules`, qui stockera les coups annulés en attente d'un éventuel rejeu.
2. Écrire une nouvelle version de la fonction `annuler_coup(grille, historique, annules)`: en plus de dépiler `historique` et de vider la case de la grille (comme au **2**), elle doit maintenant empiler le coup qui vient d'être retiré dans `annules`.
3. Écrire `rejouer_coup(grille, historique, annules)` qui dépile `annules`, remet le coup sur la grille, et le réempile dans `historique`.
4. Si un nouveau coup est joué après une annulation, la pile `annules` doit être vidée (le rejeu n'a alors plus de sens — c'est la même logique que dans un traitement de texte : on ne peut pas « refaire » après avoir tapé autre chose). Écrire une nouvelle version de `jouer_coup(grille, historique, annules, position, symbole)` qui prend désormais `annules` en paramètre supplémentaire et la vide (_sans rien faire si elle est déjà vide_) à chaque nouveau coup.

**Question de compréhension :** en quoi cette structure à deux piles est-elle *la même idée* que la file à deux piles du cours, alors que le résultat obtenu (annuler/rejouer, pas une file FIFO) semble complètement différent ?

---

## 4 Pour les "experts" — Combien coûte une file, vraiment ?

On revient à la salle d'attente du **1**, mais cette fois pour la stresser avec un très grand nombre de joueurs, et mesurer ce que le cours annonçait en théorie.

**À faire :**

1. Reprendre l'implémentation de file bornée avec tableau circulaire vue en cours.
2. Écrire un script qui :
   - crée une file (triviale, puis circulaire) ;
   - y enfile puis défile *N* joueurs (avec *N* qui prend successivement les valeurs 1 000, 5 000, 10 000, 20 000, 40 000) ;
   - chronomètre chaque défilement complet avec `time.perf_counter()`.
3. Tracer (à la main sur papier millimétré, ou avec `matplotlib` si vous êtes à l'aise) le temps total en fonction de *N*, pour les deux implémentations, sur le même graphique.

**Ce que vous devriez observer :** une courbe qui reste quasiment plate pour le tampon circulaire, et une courbe qui s'envole pour la version triviale. C'est la traduction concrète de l'écart O(1) contre O(n) déjà vu en cours — ici mesuré, pas seulement affirmé.


```python
import time

def chronometrer_defilement(creer_f, enfiler_f, defiler_f, n):
    f = creer_f(n)  # attention : creer_file() vs creer_file(capacite) selon l'implémentation !
    for i in range(n):
        enfiler_f(f, i)
    debut = time.perf_counter()
    for i in range(n):
        defiler_f(f)
    fin = time.perf_counter()
    return fin - debut
```

**Question de compréhension :** pourquoi chronométrer *le défilement complet des N éléments*, plutôt qu'un seul appel à `defiler` ? (indice : un seul appel de `pop(0)` sur une liste presque vide ne révèle rien d'intéressant...)
