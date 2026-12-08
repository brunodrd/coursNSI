# Autre solution

On remarque que l'appel de la fonction `rendu_aux` est assez lourd et que les deux derniers paramètres seront systématiquement `[]` et `0`. On pourrait alors simplifier l'appel avec une fonction `rendu` telle celle présentée ci-dessous:

```python
def rendu_aux(v, sol, i):
    """
        v (entier): somme à rendre;
        sol (liste python): la solution
        i (entier): index de la pièce à tester
        """
    # Cas de base
    if v == 0:
        return sol
    # Cas récursifs
    if v < PIECES[i]:
        # On ne peut prendre la pièce, on essaie avec la suivante
        return rendu_aux(v, sol, i+1)
    else:        
        sol.append(PIECES[i]) # On prend la pièce...
        # ... et on résoud le pb avec v - PIECES[i]
        return rendu_aux(v - PIECES[i], sol, i)

def rendu(somme):
    """ résoud récursivement le pb du rendu de monnaie"""    
    return rendu_aux(somme, [], 0)
```
