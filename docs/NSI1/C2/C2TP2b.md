---
pdf: true
---

# 🧪 TP ASCII Art (séance 2) – Le sapin

!!! abstract "À la fin de ce TP, je sais…"
    1. **Trouver** une formule à partir d'une grille, ligne par ligne.
    2. **Spécifier** une fonction et **écrire** un test.
    3. **Assembler** plusieurs fonctions pour résoudre un problème.
    4. **Utiliser** une fonction d'une bibliothèque après avoir lu sa documentation.

Ce TP est **noté**. Il se fait en classe, en binôme, dans un notebook Capytale.

| | |
|---|---|
| **Code Capytale** | `d338-13766397` |
| **Durée** | 2h |
| **Barème** | 20 points, dont 2 pour la maîtrise de la langue |
| **Documents autorisés** | les cours [C2C1](C2C1.md) et [C2C2](C2C2.md), la séance 1 de ce TP |

## 1. 👥 Travailler en binôme

Dans un binôme, chacun a un rôle, et on **échange les rôles à chaque partie** du TP.

- Le **pilote** tient le clavier et écrit le code ou la réponse.
- Le **copilote** lit la consigne, vérifie ce qui est écrit, cherche les erreurs et propose des tests.

On n'écrit rien sans que les deux élèves aient compris. Chacun doit pouvoir expliquer chaque fonction.

## 2. 📋 Se préparer

Avant la séance, je vérifie que je sais :

- construire une chaîne avec `+`, `*` et `"\n"` (séance 1, activité d'amorce) ;
- trouver la formule de la ligne `i` à partir d'une grille (séance 1, partie 4) ;
- écrire la documentation d'une fonction : rôle, paramètres, préconditions, résultat (cours C2C2, section 3) ;
- écrire un test avec `assert` (cours C2C2, section 4) ;
- lire la documentation d'une fonction avec `help` (cours C2C2, section 6.2).

!!! warning "Attention : la barre oblique inversée"
    Dans une chaîne, le caractère `\` annonce un caractère spécial, comme dans `"\n"`. Pour obtenir une vraie barre oblique inversée, on la double : `print("\\")` affiche `\`.
