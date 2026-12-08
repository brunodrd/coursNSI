Les fractales
=============

<figure markdown="span">
<p><a href="https://commons.wikimedia.org/wiki/File:Helge_von_Koch.jpg#/media/Fichier:Helge_von_Koch.jpg"><img src="https://upload.wikimedia.org/wikipedia/commons/0/0e/Helge_von_Koch.jpg" alt="Helge von Koch.jpg" height="353" width="247"></a><br>Par Olof Edlund, Bookseller (SVAF) — <a rel="nofollow" class="external free" href="http://www.ilabdatabase.com">http://www.ilabdatabase.com</a>, Domaine public, <a href="https://commons.wikimedia.org/w/index.php?curid=10118465">Lien</a></p>
</figure>

[Helge Von-Koch](https://fr.wikipedia.org/wiki/Helge_von_Koch) (1870-1924) est un mathématicien suédois qui a donné son nom en 1904 à l’une des premières __fractales__: le flocon de Von-Koch. Il a décrit ce flocon dans un article intitulé: _Sur une courbe continue sans tangente, obtenue par une construction géométrique élémentaire_.

# Méthode

* On commence par un segment de longueur $a$;
* On coupe ce segment en 3 parties égales : le segment central est remplacé par un triangle équilatéral de coté $\dfrac{a}{3}$;
* Chaque segment de longueur $\dfrac{a}{3}$ est lui même découpé en trois parties égales (donc de longueur $\dfrac{a}{9}$): on
remplace la partie centrale par un triangle équilatéral de côté $\dfrac{a}{9}$;
* on répète ces actions.

![principe](img/principe.png)

# Pour commencer ...

Donner la valeur des trois angles repérés sur la figure ci-dessous.  

![angles](img/angles.png)

# Le module turtle

En Python le module `turtle` permet de réaliser des figures. Voici l’instruction d’import du module `turtle` avec une tortue nommée `t`. :


```python
import turtle as t
```

!!! tip "Astuce"
    Pour éviter que l'exception `Terminator` ne soit levée lorsqu'on réexécute la cellule après avoir fermé la fenêtre, on doit 
    passer l'attribut de classe `_RUNNING` à `True`.

    __Sources__

    * [StackOverflow](https://stackoverflow.com/questions/66750634/why-do-i-get-a-terminator-error-when-i-run-this-program);
    * [code de turtle.py](https://tedboy.github.io/python_stdlib/_modules/turtle.html)

La documentation officielle se trouve à [cette adresse](https://docs.python.org/fr/3.10/library/turtle.html)

# Au boulot

## Question 1


```python
if not t.TurtleScreen._RUNNING:
            t.TurtleScreen._RUNNING = True
```

Sans l'exécuter, dessiner ce que fait le code ci-dessous:

```python
# déplace la tortue aux coordonnées
t.penup()
t.goto(-200, 200)
t.pendown()
# orientation intiale de la tête :
# vers la droite de l’écran
t.setheading(0)
# on cache la tortue
t.hideturtle()
# on accélère la tortue
t.speed(0)
# définition des caractéristiques du tracé
t.color('blue')
t.pensize(1)
# on trace la figure
t.forward(100)
t.left(90)
t.forward(100)
t.right(90)
t.forward(100)
t.right(90)
t.forward(100)
t.left(90)
t.forward(100)
t.exitonclick()
```

## Question 2

Modifier le code précédent afin d’obtenir la figure suivante:

![unmotif](img/un_motif.png)

## Question 3

Compléter l'algorithme récursif ci-dessous, qui permet la construction d'une courbe d'ordre $n$.

![algo](img/algo.png)

## Question 4

Implémenter en Python la fonction `flocon`.

## Question 5

Écrire un programme Python utilisant la fonction `flocon` afin de construire les figures ci-dessous :

![figure](img/figure.png)
