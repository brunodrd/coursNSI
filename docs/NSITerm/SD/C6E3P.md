---
title: "Corrigé — Exercices TAD Dictionnaire"
layout: page
permalink: /NSITerm/SD/C6bC1_exos_corrige.html
description: "Corrigé des exercices du cours sur le TAD dictionnaire (NSI Terminale)."
toc: true
last_modified_at: 2025-11-04
categories: ["NSI", "Structures de données"]
tags: ["dictionnaire", "hachage", "exercices", "corrigé", "Terminale"]
---

# Corrigé — Exercices TAD Dictionnaire

## ✅ Exercice 1 — Implémentation naïve `DictListe`

### Code proposé

```python
class DictListe:
    def __init__(self):
        # Stockage interne : liste de paires (clé, valeur)
        self.donnees = []

    def insert(self, c, v):
        """Ajoute ou remplace la paire (c, v)."""
        i = 0
        trouve = False
        while i < len(self.donnees):
            cle, val = self.donnees[i]
            if cle == c:
                # La clé existe : on remplace la valeur
                self.donnees[i] = (c, v)
                trouve = True
                break
            i = i + 1
        # Si la clé n'a pas été trouvée, on ajoute la paire à la fin
        if not trouve:
            self.donnees.append((c, v))

    def rechercher(self, c):
        """Renvoie la valeur associée ou None si la clé n’existe pas."""
        i = 0
        while i < len(self.donnees):
            cle, val = self.donnees[i]
            if cle == c:
                return val
            i = i + 1
        return None

    def supprimer(self, c):
        """Supprime la paire de clé c si elle existe. Renvoie True/False."""
        i = 0
        while i < len(self.donnees):
            cle, val = self.donnees[i]
            if cle == c:
                del self.donnees[i]
                return True
            i = i + 1
        return False

```

### Analyse de complexité

| Opération | Complexité moyenne/pire |
|------------|------------------------|
| `insert` | O(n) |
| `rechercher` | O(n) |
| `supprimer` | O(n) |

Chaque méthode parcourt la liste séquentiellement : on obtient une complexité **linéaire**.

---

## ✅ Exercice 2 — Fonction de hachage simple

```python
def hachage(s, M):
    somme = 0
    for c in s:
        somme += ord(c)
    return somme % M
```

### 1) Pourquoi peu efficace ?

- **Anagrammes** → même somme de codes ASCII, donc même hash.  
- **Distribution non uniforme** : dépend surtout de la longueur de la chaîne.  
- Résultat : nombreuses **collisions**.

### 2) Calcul du rapport n/M

Pour n = 10⁴ et M = 100 :

$
\dfrac{n}{M} = 100
$
→ En moyenne, 100 éléments par case.

### 3) Conséquences

- Chaque case contiendra en moyenne ~100 paires.
- Les recherches deviennent **linéaires dans la taille de la case**.
- Si n augmente sans agrandir la table, on tend vers une complexité **O(n)**.

### 4) Améliorations possibles

- Utiliser une **fonction de hachage prenant en compte l’ordre** des caractères :  
  `h = h * B + ord(c)` (hachage polynomial).  
- Choisir `M` premier et redimensionner la table quand elle devient trop pleine.
- En Python, utiliser la fonction intégrée `hash()`.

---

## ✅ Exercice 3 — Comparaison empirique

### Script type

```python
import time, random

def mesure_liste(n, essais):
    L = [(i, i*i) for i in range(n)]
    cles = [random.randint(0, n*2) for _ in range(essais)]
    t0 = time.perf_counter()
    for c in cles:
        for cle, v in L:
            if cle == c:
                break
    return time.perf_counter() - t0

def mesure_dict(n, essais):
    D = {i: i*i for i in range(n)}
    cles = [random.randint(0, n*2) for _ in range(essais)]
    t0 = time.perf_counter()
    for c in cles:
        _ = D.get(c, None)
    return time.perf_counter() - t0

for n in [10**3, 10**4, 10**5]:
    print(n, mesure_liste(n, 1000), mesure_dict(n, 1000))
```

### Interprétation

| Structure | Croissance du temps | Complexité observée |
|------------|--------------------|---------------------|
| Liste | augmente proportionnellement à n | O(n) |
| Dictionnaire | quasi constante | O(1) moyenne |

➡️ Les dictionnaires sont **nettement plus efficaces** pour les recherches.

---

## ✅ Bonus — Dictionnaire avec chaînage

### Code possible

```python
class DictChaine:
    def __init__(self, M=100):
        self.M = M
        self.table = [[] for _ in range(M)]

    def _indice(self, c):
        return hash(c) % self.M

    def insert(self, c, v):
        i = self._indice(c)
        for idx, (cle, val) in enumerate(self.table[i]):
            if cle == c:
                self.table[i][idx] = (c, v)
                return
        self.table[i].append((c, v))

    def rechercher(self, c):
        i = self._indice(c)
        for cle, val in self.table[i]:
            if cle == c:
                return val
        return None

    def supprimer(self, c):
        i = self._indice(c)
        for idx, (cle, val) in enumerate(self.table[i]):
            if cle == c:
                del self.table[i][idx]
                return True
        return False
```

### Analyse

- Nombre moyen d’éléments par case ≈ \( n / M \).  
- Plus ce ratio augmente, plus chaque liste devient longue → complexité qui tend vers **O(n)**.  
- Si le rapport est faible (ex. < 1), les opérations restent **O(1)** en moyenne.

---

> **Synthèse**
>
> - La version `DictListe` illustre le TAD de façon simple mais lente.  
> - La version `DictChaine` introduit le hachage et montre comment on obtient de meilleures performances.  
> - En Python, la structure `dict` est encore plus optimisée (hachage + adressage ouvert + redimensionnement automatique).
