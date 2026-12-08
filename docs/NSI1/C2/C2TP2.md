__Objectifs__ 

* Utiliser des techniques de programmation de base _impérative_ : boucles, tests, création et appels de fonction etc.
* Savoir utiliser les spécicifications d'une fonction;
* Manipuler le type chaîne de caractères en python (_objectif secondaire_).

!!! important "À savoir"
    Ce TP comporte des zones de code à compléter, __non évaluées__ et auto-corrigées. Il est cependant essentiel de traiter ces parties honnêtement. _Le contenu est fortement inspiré d'un TP du livre NSI Hachette 1re_.

Introduction
------------

<figure markdown="span">
    <p><a href="https://commons.wikimedia.org/wiki/File:ASCII_Panzerhaubitze_und_Sattelzug.png#/media/Fichier:ASCII_Panzerhaubitze_und_Sattelzug.png"><img src="https://upload.wikimedia.org/wikipedia/commons/4/4d/ASCII_Panzerhaubitze_und_Sattelzug.png" alt="Un char d’assaut et un camion réalisés en art ASCII." height="129" width="171"></a><br>Par <a href="https://en.wikipedia.org/wiki/User:Porsche997SBS" class="extiw" title="wikipedia:User:Porsche997SBS">Porsche997SBS</a> sur <a href="https://en.wikipedia.org/wiki/" class="extiw" title="wikipedia:">Wikipédia anglais</a> — Cette <a href="https://fr.wikipedia.org/wiki/infographie" class="extiw" title="fr:infographie">infographie</a> PNG a été créée avec <a href="https://fr.wikipedia.org/wiki/Microsoft_Paint" class="extiw" title="fr:Microsoft Paint">Microsoft Paint</a>., Domaine public, <a href="https://commons.wikimedia.org/w/index.php?curid=6184083">Lien</a></p>
    <figcaption>Un char d’assaut et un camion réalisés en art ASCII</figcaption>
</figure>

L'_ASCII Art_ consiste à utiliser les caractères alphanumériques du code ASCII pour produire des images. Voir [la page wikipedia](https://fr.wikipedia.org/wiki/Art_ASCII) pour une description et quelques exemples.

On commencera très simplement par dessiner un carré à l'aide de la lettre `X`. Puis, on augmentera progressivement la difficulté.

Préambule: concaténation et répétition des chaînes de caractères
----------------------------------------------------------------

Python possède des types d'objets numériques natifs:

* le type `int` (*integer*) pour manipuler les entiers relatifs;
* le type `float` pour manipuler les nombres décimaux (_dit à virgule flottante_).
*   
Pour manipuler les chaînes de caractères, on dispose du type `str` (*string*). Ces dernières sont déclarées en étant entourées de double quotes `" "` ou de simples quotes `' '`  (s'il n'y a pas d'ambiguités avec l'apostrophe). Par exemple: 

```python
mavariable = "programmation"
```
La fonction `print` permet d'afficher une chaîne de caractères en terminant par un retour-chariot (ou _retour à la ligne_). Durant ce TP, on calculera d'abord le contenu d'une chaîne de caractères (_souvent dans une fonction_) avant de l'afficher. Pour cela, on peut utiliser des boucles : 


```python
ligne = "[]"
for i in range(5):
    ligne = ligne + "-->8--" 

print(ligne) # []-->8---->8---->8---->8---->8-- 
```

    []-->8---->8---->8---->8---->8--


On peut également utiliser les opérateurs de concaténation `+` et de répétition `*` des chaines :


```python
print("[]" + " ->8--" * 5) # [] ->8-- ->8-- ->8-- ->8-- ->8--
```

    [] ->8-- ->8-- ->8-- ->8-- ->8--


On peut en outre, forcer un passage à la ligne en introduisant la séquence `\n`:


```python
ligne = '-->8--' * 4 + '\n' + '-' * 24
print(ligne)
```

    -->8---->8---->8---->8--
    ------------------------


Premier exemple
---------------

!!! question "À faire :star:"
    Compléter la fonction `carre` ci-dessous qui renvoie une chaîne de caractères correspondant à un carré. _On pourra utiliser avec profit les trois fonctions d'assistance_ `ligne_...` _fournies_. 

<figure markdown="span">
  ![image carre9](img/carre9.png){ width="200" }
  <figcaption>Un carré de côté 9</figcaption>
</figure>


```python
def ligne_XX(n):
    """ Renvoie une ligne remplie de n caractères 'X X ...X X' """
    assert n >= 1
    return 'X ' * n

def ligne_X__X(n):
    """ Renvoie une ligne de n caractères 'X __ __ ....__ X' """
    assert n >= 2
    return 'X ' + '  ' * (n-2) + 'X '

def ligne__X(n):
    """ Renvoie une ligne de n caractères '__ __ ...__ X'"""
    assert n >= 1
    return '  '*(n-1) + 'X '
```


```python
# Quelques tests

print(ligne_XX(5))
print(ligne_X__X(5))
print(ligne__X(5))
```

    X X X X X 
    X       X 
            X 


{{ IDE('NSI1C2/carre', MAX=10) }}

Deuxième exemple guidé
----------------------

On s'intéresse maintenant à un carré de coté $c$ avec une croix à l'intérieur. Voir le schéma ci-dessous:

<figure markdown="span">
  ![carrecroix](img/dessin3.png){ width="300" }
  <figcaption>Un carré avec une croix</figcaption>
</figure>

!!! question "À faire :star:"
    En s'appuyant sur ce qui a déjà été vu et suivant la même méthode, compléter la fonction `croixcarre` ci-dessous.

{{ IDE('NSI1C2/croixcarre', MAX=10) }}

Dernier exemple guidé
---------------------

Dans ce dernier exemple, on souhaiterait construire un carré de côté $c$ avec sa diagonale gauche:

<figure markdown="span">
  ![carrecroix](img/diaggauche.png){ width="200" }
  <figcaption>Un carré avec sa diagonale gauche</figcaption>
</figure>

On remarque qu'en dehors de la 1re (_index 0_) et de la dernière (_index_ $c-1$) ligne, chaque ligne peut être composée avec `ligne_X__X` et `ligne__X`.

!!! question "À faire :star:"
    Compléter la fonction `diaggauche` qui renvoie une chaîne correspondant à un carré avec sa diagonale gauche.

{{ IDE('NSI1C2/diaggauche', MAX=10) }}

Diverses figures 
---------------

!!! question "À faire :star::star:"
    En utilisant ce qui précède, écrire les fonctions `diagdroite`, `origami` et `triangle` qui renvoient une chaîne correspondant aux figures suivantes:

<figure markdown="span">
  ![carrecroix](img/diagdroite.png){ width="200" }
  <figcaption>Un carré avec sa diagonale droite</figcaption>
</figure>

<figure markdown="span">
  ![carrecroix](img/origami.png){ width="200" }
  <figcaption>Origami</figcaption>
</figure>

<figure markdown="span">
  ![carrecroix](img/triangleisocele.png){ width="200" }
  <figcaption>Un triangle isocèle</figcaption>
</figure>

Un sapin ...:star::star::star:
------------

Il s'agit maintenant dessiner un sapin de Noël, en plusieurs étapes, qui aurait l'allure finale suivante:

<figure markdown="span">
  ![sapinnoel](img/sapinfinal.png){ width="200" }
  <figcaption>Un sapin avec sa décoration</figcaption>
</figure>

!!! warning
    Pour inclure une barre oblique inversée (`'\'` ou « backslash ») dans une chaîne de caractères, pour le bord droit du sapin, il faut répéter celle-ci : `'\\'`. La raison est la suivante : certains caractères spéciaux sont représentés dans les chaînes de caractères Python par un backslash suivit d’un code, par exemple `\n` pour le retour chariot et `\t` pour la tabulation. Pour afficher un backslash normal, il faut le doubler : `print("\\")` affiche `\`

On procède comme pour le carré. On devra définir une fonction `sapin` qui prendra entre autres comme paramètre la hauteur de son feuillage. 

* __Étape 1__
  
!!! question "À faire :star::star::star:"
    Écrire une fonction `feuillage`, prenant un paramètre `hf` correspondant au nombre de lignes et qui utilise les barres obliques  `/` et `\` ainsi que l'accent circonflexe pour le sommet `^`.
    
<figure markdown="span">
![feuillage](img/figfeuille.png){ width="200" }
<figcaption>Le feuillage</figcaption>
</figure>

!!! note
    L'accent circonflexe est séparé de `hf` espaces du bord gauche...
    
* __Étape 2__

!!! question "À faire :star::star::star:"
    Écrire une première version `sapin_1(ht, hf)` qui construit un sapin en appelant la fonction `feuillage(hf)` __après__ avoir ajouté une étoile au sommet puis qui rajoute un tronc dont la hauteur est paramétrée par `ht`.
<figure markdown="span">
    ![sapin1](img/sapinf1.png){ width="200" }
<figcaption>Une première version</figcaption>
</figure>

* __Étape 3__

On aimerait changer la texture du feuillage, en alternant les guillemets simples et doubles `'` et `”`.
<figure markdown="span">
![feuillage2](img/figfeuille3.png){ width="200" }
<figcaption>Une autre texture du feuillage</figcaption>
</figure>
!!! question "À faire :star::star::star:"
    Compléter le code de `feuillage_2(hf)` ci-dessous permettant de réaliser cet effet, puis proposer une nouvelle version `sapin_2(ht, hf)`.

{{ IDE('NSI1C2/feuillage_2', MAX=10) }}

* __Étape 4__

On voudrait ajouter des décorations, représentées par des caractères `o` disposés aléatoirement sur le sapin.
<figure markdown="span">
![deco](img/decosapin.png){ width="200" }
<figcaption>Un peu de décoration</figcaption>
</figure>
On utilisera la fonction `random` de la bibliothèque `random` qui renvoie un nombre décimal aléatoire compris entre `0` (_inclus_) et `1` (_exclus_), suivant une distribution uniforme (_tous les nombres entre 0 et 1 ont la même chance d'être tirés au sort_). 

Ce nombre est différent chaque fois que l'on appelle la fonction `random`. 

!!! question "À faire :star::star::star:"
    En utilisant `random()`, modifier le code de la fonction `feuillage_2` afin qu'une décoration `o` apparaisse 20 % du temps à la place d'un guillemet. Le sapin sera différent à chaque appel de  `sapin(...)`. Donner le code de la fonction finale `sapin(ht, hf, deco)`, le paramètre `deco`étant un décimal compris entre 0 et 1 qui traduit le pourcentage de `o` présent sur le sapin.


!!! note
    On pourra s'appuyer sur le code (_incomplet_) de la fonction `feuillage_3` suivant:

```python
from random import random


def feuillage_3(hf, deco):
    figure = ' '*(hf-1) + '^' + '\n'
    for i in range(hf-1):
        figure += ' '*(...) + '/'
        for k in range(...):
            if random() < deco:
                car = 'o'
            else:
                if k%2 == 0:
                    car = "'"
                else:
                    car = '"'
            figure += car
        figure += '\\' + '\n'
    return figure
```
