La version sans tranches:

```python
def placer_aux(x, t, i, j):
    if i > j:
        return [x]
    elif x < t[i]:
        return [x] + [elt for elt in t]
    else:
        return [t[i]] + placer_aux(x, t, i+1, j)

def placer2(x, t):
    return placer_aux(x, t, 0, len(t)-1)
```