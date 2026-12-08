Si on veut absolument éviter l'utilisation des tranches, on peut envisager une solution où on passe l'index de fin de chaîne en paramètre:

```python
def renverse_aux(c, j):
    """
    Renverse une chaine c dont l'index de fin est j
    """
    if j == 0:
        return c[j]
    elif j < 0:
        return ''
    else:
        return c[j] + renverse_aux(c, j-1)

def renverse2(c):
    """
    Délègue le travail à la fonction auxiliaire.
    """
    return renverse_aux(c, len(c)-1)
```