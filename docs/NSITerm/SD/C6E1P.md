# ✅ Corrigé — TP Listes chaînées avec des tuples (Terminale NSI)

Ce corrigé présente des solutions possibles aux 8 exercices. D’autres variantes sont possibles, notamment avec des versions récursives ou itératives différentes.

---

## 🧩 Exercice 1 — Représentation d’une cellule

### Représentation
La liste `3 → 5 → 7 → None` se représente par :

```python
l = (3, (5, (7, None)))
```

### Fonction `tete` et `reste`

```python
def tete(liste):
    # Renvoie la valeur stockée dans la première cellule
    if liste is None:
        raise ValueError("Liste vide")
    return liste[0]

def reste(liste):
    # Renvoie la liste privée de son premier élément
    if liste is None:
        return None
    return liste[1]
```

✅ Tests :
```python
l = (3, (5, (7, None)))
print(tete(l))   # 3
print(reste(l))  # (5, (7, None))
```

---

## 🧩 Exercice 2 — Parcours d’une liste chaînée

```python
def affiche(liste):
    # Affiche les valeurs de la liste chaînée avec des flèches
    courant = liste
    while courant is not None:
        print(courant[0], end=" -> ")
        courant = courant[1]
    print("None")
```

✅ Test :
```python
l = (3, (5, (7, None)))
affiche(l)  # 3 -> 5 -> 7 -> None
```

---

## 🧩 Exercice 3 — Longueur

Version itérative :
```python
def longueur(liste):
    n = 0
    courant = liste
    while courant is not None:
        n += 1
        courant = courant[1]
    return n
```

Version récursive possible :
```python
def longueur_rec(liste):
    if liste is None:
        return 0
    return 1 + longueur_rec(liste[1])
```

✅ Tests :
```python
print(longueur(None))                     # 0
print(longueur((4, None)))                # 1
print(longueur((1, (2, (3, None)))))      # 3
```

---

## 🧩 Exercice 4 — Insertion en tête

```python
def inserer_en_tete(valeur, liste):
    return (valeur, liste)
```

✅ Test :
```python
l = (2, (3, None))
l = inserer_en_tete(1, l)
print(l)  # (1, (2, (3, None)))
```

---

## 🧩 Exercice 5 — Insertion en fin

Version récursive (simple) :
```python
def inserer_en_fin(valeur, liste):
    if liste is None:
        return (valeur, None)
    return (liste[0], inserer_en_fin(valeur, liste[1]))
```

✅ Test :
```python
print(inserer_en_fin(4, None))                   # (4, None)
print(inserer_en_fin(4, (1, (2, None))))         # (1, (2, (4, None)))
```

---

## 🧩 Exercice 6 — Recherche

```python
def contient(liste, valeur):
    courant = liste
    while courant is not None:
        if courant[0] == valeur:
            return True
        courant = courant[1]
    return False
```

✅ Tests :
```python
print(contient((1, (2, (3, None))), 2))  # True
print(contient((1, (2, (3, None))), 5))  # False
```

---

## 🧩 Exercice 7 — Suppression en tête

```python
def supprimer_tete(liste):
    if liste is None:
        return None
    return liste[1]
```

✅ Tests :
```python
print(supprimer_tete(None))                     # None
print(supprimer_tete((1, (2, (3, None)))))      # (2, (3, None))
```

---

## 🧩 Exercice 8 — Suppression d’une valeur

```python
def supprimer_valeur(liste, valeur):
    if liste is None:
        return None
    if liste[0] == valeur:
        return liste[1]
    return (liste[0], supprimer_valeur(liste[1], valeur))
```

✅ Test :
```python
l = (1, (4, (2, (4, None))))
print(supprimer_valeur(l, 4))  # (1, (2, (4, None)))
```

---

## ✍️ Remarques générales

- Les **tuples sont immuables**, donc chaque insertion ou suppression crée une **nouvelle liste**.  
- On peut réécrire la plupart des fonctions en **récursif** ou en **itératif**.  
- Ces implémentations ne modifient jamais la liste d’origine — elles renvoient une **nouvelle structure**.

---

✅ Fin du corrigé
