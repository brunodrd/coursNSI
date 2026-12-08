# ✅ Corrigé – Série 2 : Implémentation impérative / POO du TAD Liste

## 📌 Primitives rappel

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

## 🧠 Exercice 1 — Longueur

### Version récursive

```python
def longueur_rec(L):
    if est_vide(L):
        return 0
    return 1 + longueur_rec(queue(L))
```

- Temps : O(n)  
- Espace : O(n) (pile d'appels)

### Version itérative

```python
def longueur_iter(L):
    n = 0
    courant = L
    while not est_vide(courant):
        n += 1
        courant = queue(courant)
    return n
```

- Temps : O(n)  
- Espace : O(1)

---

## 🧠 Exercice 2 — Accès au k-ième élément

```python
def kieme(L, k):
    if k < 0:
        raise IndexError("Indice négatif interdit")

    courant = L
    i = 0
    while i < k and not est_vide(courant):
        courant = queue(courant)
        i += 1

    if est_vide(courant):
        raise IndexError("Indice hors de la liste")

    return tete(courant)
```

- Temps : O(k)  
- Espace : O(1)

---

## 🧠 Exercice 3 — Insertion à l'indice k

```python
def insert_k(L, k, x):
    if k < 0:
        raise IndexError("Indice négatif interdit")

    # Cas insertion en tête
    if k == 0:
        return cons(x, L)

    courant = L
    i = 0
    while i < k - 1 and not est_vide(courant):
        courant = courant.suivant
        i += 1

    if est_vide(courant):
        raise IndexError("Indice hors de la liste")

    nouveau = Cellule(x, courant.suivant)
    courant.suivant = nouveau
    return L
```

- Temps : O(k)  
- Espace : O(1)  
- Cas limites : insertion en tête, en queue, indice trop grand.

---

## 🧠 Exercice 4 — Suppression à l'indice k

```python
def supprime_k(L, k):
    if k < 0:
        raise IndexError("Indice négatif interdit")

    # Cas suppression en tête
    if k == 0:
        if est_vide(L):
            raise IndexError("Liste vide")
        return L.suivant

    courant = L
    i = 0
    while i < k - 1 and not est_vide(courant):
        courant = courant.suivant
        i += 1

    if est_vide(courant) or est_vide(courant.suivant):
        raise IndexError("Indice hors de la liste")

    courant.suivant = courant.suivant.suivant
    return L
```

- Temps : O(k)  
- Espace : O(1)

---

## 🧠 Exercice 5 — Concaténation

```python
def concat(L1, L2):
    if est_vide(L1):
        return L2
    courant = L1
    while not est_vide(courant.suivant):
        courant = courant.suivant
    courant.suivant = L2
    return L1
```

- Temps : O(n) (n = longueur de L1)  
- Espace : O(1)

---

## ✍️ Exercice 6 — Filtrage (version récursive)

```python
def filtre(L, pred):
    if est_vide(L):
        return liste_vide()
    if pred(tete(L)):
        return cons(tete(L), filtre(queue(L), pred))
    else:
        return filtre(queue(L), pred)
```

- Temps : O(n)  
- Espace : O(n) (pile + nouvelle structure)

---

## 📝 Exercice 7 — Analyse de complexité

| Opération            | Temps | Espace |
|----------------------|-------|---------|
| longueur             | O(n)  | O(1) itératif / O(n) récursif |
| accès k-ième         | O(k)  | O(1) |
| insertion en tête    | O(1)  | O(1) |
| insertion au milieu  | O(k)  | O(1) |
| suppression tête     | O(1)  | O(1) |
| suppression milieu   | O(k)  | O(1) |
| concaténation        | O(n)  | O(1) |
| filtrage (récursif)  | O(n)  | O(n) |

---

## 🟡 Bonus

- Si on maintient un **pointeur sur le dernier maillon**, insertion en queue devient O(1).  
- Les listes doublement chaînées permettent des suppressions et insertions dans les deux sens mais sont hors programme Terminale.

---

✅ **Bilan** : Ce corrigé illustre la maîtrise des opérations classiques sur une liste chaînée en version impérative, ainsi que la compréhension des indices et de la complexité temporelle.
