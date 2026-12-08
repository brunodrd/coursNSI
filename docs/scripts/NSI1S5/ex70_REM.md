# Autre solution

On aurait pu boucler sur les éléments plutôt que sur les indices:

```python
def occurences(v, t):
    """
    renvoie le nombre d'occurence de la valeur 'v' dans le tableau 't'
    v: entier
    t: tableau non vide
    """
    # Supprimer 'pass' et compléter
    compteur = 0
    for valeur in t:
        if valeur == v:
            compteur = compteur + 1
    return compteur
```
