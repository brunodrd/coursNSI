Le code est suffisamment commenté pour être compris. 


```python
from math import inf


def rendu_monnaie_dyn(devises, nb_pieces, somme):
    """
    Renvoie un tuple de 2 tableaux correspondant au nb de pièce optimal pour rendre 'somme',
    ainsi que l'index des pièces nécessaires à la construction de la solution optimale.
    devises: tuple de pièces utilisées (tuple)
    nb_pieces: nombre de pièces composant la devise utilisée (int)
    somme: somme à former (int)
    """
    # Initialisation de variables utiles à la résolution
    sol_optimale = [0] * (somme + 1) # va contenir le nb pieces optimal pour former chaque 'somme'
    index_sol = [None] * (somme + 1) # contient l'indice des pièces choisies pour la solution optimale de chaque somme
    
    for s in range(1, somme+1): # Recherche la solution optimale pour toutes les sommes
        mini = inf # x < inf est toujours vrai
        for i in range(nb_pieces): # On examine la solution issue de toutes les pièces disponibles ...
            if devises[i] <= s: # ...à condition qu'elles soient + petite que la somme à rendre
                if 1 + sol_optimale[s - devises[i]] < mini:
                    mini = 1 + sol_optimale[s - devises[i]] # MAJ de mini
                    piece_choisie = i # utile pour retrouver la pièce conduisant à la solution
        sol_optimale[s] = mini
        index_sol[s] = piece_choisie
    return sol_optimale, index_sol
```


```python
mes_pieces = (5, 4, 1)
```


```python
opt, sol = rendu_monnaie_dyn(mes_pieces, 3, 13)
```


```python
print(opt)
```

    [0, 1, 1, 2, 2, 1]



```python
print(sol)
```

    [None, 2, 1, 1, 1, 0]


Interprétation du retour de la fonction
---------------------------------------

![image](img/monnaie_detail.png)

`opt` contient le nombre de pièces optimal pour former la somme demandée. L'__indice du tableau est la somme__ et la __valeur__ correspond au __nombre de pièce minimal__ pour former cette somme.

Par exemple, avec le système proposé, pour former la somme 9, il faut 3 pièces. Pour former la somme 8, il faut 2 pièces.

`sol` est un tableau dont les couples (indice, valeur) correspondent à:

* indice: somme à former;
* valeur: indice de la pièce à utiliser pour former cette somme.

Par exemple, pour former la somme 9, il faut utiliser la pièce d'indice 1, c'est-à-dire 6.

Afficher la solution
--------------------


```python
def monnaie(solution, devises, somme):
    while somme > 0:
        print(devises[solution[somme]], end=' ')
        somme -= devises[solution[somme]]
```


```python
def rendu_monnaie_4(devises, somme):
    opt, sol = rendu_monnaie_dyn(devises, len(devises), somme)
    monnaie(sol, devises, somme)
```


```python
rendu_monnaie_4((5,4,1), 13)
```

    5 4 4 


```python

```
