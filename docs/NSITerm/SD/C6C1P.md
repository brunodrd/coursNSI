# ✅ Corrigé — Exercices sur le TAD Liste

## 📝 Exercice 1 — Calcul de la longueur d'une liste (version paires / tuples)

> Écrire une fonction `longueur(L)` qui renvoie la taille d’une liste représentée par **paires (tuples)**.  
> Puis écrire une version **récursive** et une version **itérative**.

### 1) Version récursive

```python
def longueur_rec(L):
    if est_vide(L):
        return 0
    return 1 + longueur_rec(queue(L))
```

- Suit directement la définition récursive d'une liste.  
- **Complexité** :
  - Temps : O(n)
  - Espace : O(n) (pile d'appels)

> ⚠️ Attention à la profondeur de récursion sur de longues listes.

---

### 2) Version itérative

```python
def longueur_iter(L):
    n = 0
    courant = L
    while not est_vide(courant):
        n += 1
        courant = queue(courant)
    return n
```

- **Complexité** :
  - Temps : O(n)
  - Espace : O(1)

---

### ✅ Cas de test rapides

```python
assert longueur_iter(liste_vide()) == 0
L = cons(3, cons(2, cons(1, liste_vide())))
assert longueur_rec(L) == 3
assert longueur_iter(L) == 3
```

---

## 📝 Exercice 2 — Insertion dans une liste chaînée (version maillons / POO)

> Écrire une fonction `insert_k(L, k, x)` qui insère `x` à la position `k` (0 = tête) dans une **liste chaînée orientée objet**.  
> Lever une erreur si `k` est supérieur à la longueur.

### 📌 Rappel API (maillons)

```python
class Cellule:
    def __init__(self, valeur, suivant):
        self.valeur = valeur
        self.suivant = suivant

def liste_vide():
    return None

def est_vide(L):
    return L is None

def cons(x, L):
    return Cellule(x, L)

def tete(L):
    return L.valeur

def queue(L):
    return L.suivant
```

---

### 1) Version impérative (in-place)

```python
def insert_k(L, k, x):
    if k < 0:
        raise IndexError("Indice négatif interdit")

    # Cas 1 : insertion en tête
    if k == 0:
        return cons(x, L)

    # Cas 2 : insertion après le (k-1)-ième maillon
    courant = L
    i = 0
    while i < k - 1 and not est_vide(courant):
        courant = courant.suivant
        i += 1

    if est_vide(courant):
        # Position invalide
        raise IndexError("Indice hors de la liste")

    # Insertion
    nouveau = Cellule(x, courant.suivant)
    courant.suivant = nouveau
    return L
```

- **Complexité** :
  - Temps : O(k)
  - Espace : O(1)

---

### 📌 Cas limites

| Cas | Résultat |
|-----|----------|
| `k == 0` | insertion en tête, retourne une nouvelle tête |
| `k == longueur(L)` | insertion en queue |
| `k > longueur(L)` | `IndexError` |
| Liste vide + `k == 0` | devient une liste d’un élément |
| Liste vide + `k > 0` | `IndexError` |

---

### 2) 💡 Bonus — Version fonctionnelle sur paires (sans mutation)

```python
def insert_k_pairs(L, k, x):
    if k < 0:
        raise IndexError("Indice négatif interdit")

    if k == 0:
        return cons(x, L)

    if est_vide(L):
        raise IndexError("Indice hors de la liste")

    return cons(tete(L), insert_k_pairs(queue(L), k - 1, x))
```

- **Temps** : O(k)
- **Espace** : O(k) (pile + reconstruction)
- ⚠️ Ne modifie pas la liste d'origine : crée une **nouvelle structure**.

---

### ✅ Cas de test rapides

```python
# Construction d'une liste [1, 2, 3]
L = cons(1, cons(2, cons(3, liste_vide())))

# Insertion en tête
L2 = insert_k(L, 0, 0)   # [0, 1, 2, 3]

# Insertion en milieu
L3 = insert_k(L2, 2, 99) # [0, 1, 99, 2, 3]

# Insertion en queue
L4 = insert_k(L3, 5, 42) # [0, 1, 99, 2, 3, 42]
```

---

### 📊 Résumé des complexités

| Opération                 | Paires (fonctionnel) | Maillons (impératif) |
|---------------------------|-------------------------|--------------------------|
| Longueur                 | O(n) réc / itér       | O(n) réc / itér        |
| Insertion en tête        | O(1)                  | O(1)                   |
| Insertion au milieu      | O(k) + reconstruction | O(k) (in-place)       |

---
