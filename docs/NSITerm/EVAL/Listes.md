DS du 23/11 - Exercice 1
===================

**Barème: 11 points**

1.1.a) Cette instruction permet **l'instanciation** d'un objet `lst` de type `ListeChainee`.

1.1.b) Cette classe comporte 7 méthodes (*dont une spéciale* `__init__`).

1.1.c) On peut l'obtenir avec:

```python
lst.queue().tete()
```

La valeur est `4`.

1.1.d) On obtient la chaîne `'[0, 4, 5, 7]'`

1.1.e) On obtient la chaîne précédente renversée `'[7, 5, 4, 0]'`.

1.2.a) Elle permet de renverser la liste chaînée `lst`.

1.2.b) La dernière ligne du bloc `while` fait apparaître l'instruction `actuel = suivant` qui permet d'avancer d'un élément. Quand on arrivera au dernier, `actuel` prendra la valeur `None` et on sortira de la boucle.

1.2.c) Les trois mots à trouver étaient dans l'ordre (*de haut en bas*) `precedent`, `actuel` et `suivant`. 

1.2.d) Une proposition:


```python
def r_reverse(self):
    actuel = self.head
    
    # Cas de base
    if actuel is None or actuel.suiv is None:
        return
    suivants = actuel.suiv
    actuel.suiv = None
    self.head = suivants
    self.r_reverse()
    suivants.suiv = actuel
```
