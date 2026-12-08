On peut se passer des tranches en passant en paramètres les index dans une fonction auxiliaire:

```python
def appartient_aux(x, t, i, j):
    """
    Renvoie True ou False selon que x appartienne à t ou pas
    """
    if i > j:
        return False
    elif x == t[i]:
        return True
    else:
        return appartient_aux(x, t, i+1, j)    

def appartient2(x, t):
    return appartient_aux(x, t, 0, len(t)-1)

```