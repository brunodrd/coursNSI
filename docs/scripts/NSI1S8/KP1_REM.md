# Commentaires

La construction `nom, poids, prix = objet` alors que `objet` est une liste de python de
type `['A', 10, 300]` est appelée *déballage de la liste* (en anglais *list unpacking*).
Elle est totalement équivalente à:  

```python
nom = objet[0]
poids = objet[1]
prix = objet[2]
```

L'utilisation du paramètre `reverse=True` dans l'appel de `sorted` permet un tri par
ordre décroissant.
