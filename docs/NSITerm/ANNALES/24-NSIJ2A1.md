24-NSIJ2A1
==========

Exercice 1
----------

### Question 1

Dans une liste de taille 10, un élément absolument majoritaire aura pour effectif une valeur comprise entre 6 et 10 inclus.

### Question 2


```python
def effectif(val, lst):
    """
    Renvoie le nombre d'apparitions de val dans lst;
    """
    occurrence = 0
    for element in lst:
        if element == val:
            occurrence += 1
    return occurrence
```


```python
effectif(1, [1, 4, 1, 6, 1, 7, 2, 1, 1])
```




    5



### Question 3

Il s'agit de tester chaque élément de la liste. Pour une liste de taille $n$, on effectue $n$ comparaisons.  
L'appel `effectif(1, [1, 4, 1, 6, 1, 7, 2, 1, 1])` effectuera 9 comparaisons.

### Question 4


```python
def majo_abs1(lst):
    """
    Renvoie l'élément absolument majoritaire de lst s'il existe, None sinon.
    """
    for valeur in lst:
        if effectif(valeur, lst) > len(lst) // 2:
            return valeur
    return None
```


```python
print(majo_abs1([1, 4, 1, 6, 1, 7, 2, 1, 1]))
```

    1



```python
print(majo_abs1([1, 4, 6, 1, 7, 2, 1, 1]))
```

    None


### Question 5

La taille de `[1, 4, 1, 6, 1, 7, 2, 1, 1]` est $n=9$. Pour chacune de ces valeurs de `lst`, la fonction `effectif` effectue $n=9$ comparaisons. 

Le premier appel de `majo_abs1([1, 4, 1, 6, 1, 7, 2, 1, 1])` nécessite 1 + 9 (_fonction effectif_) comparaisons et ... c'est tout car on quitte la fonction `majo_abs1` vu qu'on a trouvé la valeur majoritaire.

!!! tip "Complexité asymptotique"
    Dans le pire des cas, la complexité asymptotique en temps de cette version naïve, est quadratique. Néanmoins, on peut légèrement améliorer les résultats (_en exploitant les propriétés de l'élément majoritaire_) mais globalement on aura toujours une complexité en $\mathcal{O(n^2)}$. 

### Question 6


```python
def eff_dico(lst):
    dico_sortie = {}
    for valeur in lst:
        if valeur in dico_sortie:
            dico_sortie[valeur] += 1
        else:
            dico_sortie[valeur] = 1
    return dico_sortie
```


```python
eff_dico([1, 4, 1, 6, 1, 7, 2, 1, 1])
```




    {1: 5, 4: 1, 6: 1, 7: 1, 2: 1}



### Question 7


```python
def majo_abs2(lst):
    """
    Renvoie l'élément absolument majoritaire de lst s'il existe, None sinon.
    """
    for valeur, effectif in eff_dico(lst).items():
        if effectif > len(lst) // 2:
            return valeur
    return None
```


```python
majo_abs2([1, 4, 1, 6, 1, 7, 2, 1, 1])
```




    1




```python
print(majo_abs2([1, 4, 6, 1, 7, 2, 1, 1]))
```

    None


### Question 8

Si `lst` n'a qu'un élément, celui-ci est l'élément absolument majoritaire.

### Question 9

Si, ni `lst1` ni `lst2` n’admet d’élément absolument majoritaire, cela signifie que le nombre d'occurence de tout $x$ appartenant à chacune de ces listes est inférieur ou égal à $\dfrac{n}{4}$. Pour peu que cet $x$ se retrouve dans les deux listes, on aura au plus:

$occurrence(x)\leq \dfrac{1}{4} + \dfrac{1}{4}$, soit $occurrence(x)\leq \dfrac{1}{2}$. Il n'y a donc pas d'élément absolument majoritaire.

### Question 10

Supposons que `maj1` soit un élément absolument majoritaire sur `lst1`. Pour vérifier que `maj1` soit absolument majoritaire sur `lst`, il faut:

* calculer son effectif sur `lst`;
* vérifier que cet effectif soit strictement supérieur à $\dfrac{n}{2}$, $n$ étant le nombre d'élément de `lst`.

### Question 11


```python
def majo_abs3(lst):
    n = len(lst)
    if n == 1:
        return lst[0]
    else:
        lst_g = lst[:n//2]
        lst_d = lst[n//2:]
        maj_g = majo_abs3(lst_g)
        maj_d = majo_abs3(lst_d)
        if maj_g is not None:
            eff = effectif(maj_g, lst)
            if eff > n/2:
                return maj_g
        if maj_d is not None:
            eff = effectif(maj_d, lst)
            if eff > n/2:
                return maj_d
```


```python
majo_abs3([1, 4, 1, 6, 1, 7, 2, 1, 1])
```




    1


