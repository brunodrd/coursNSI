---
date: 2026-12-18
categories:
  - Première
  - NSI
  - Cours
  - Exercices
  - TP
tags:
  - Programmation
  - Python
  - Fonctions
  - Tests
  - Langages
---

# Refonte complète du Chapitre II : Introduction à la programmation

Le **Chapitre II** de Première fait peau neuve : deux activités, deux cours, quatorze exercices et un TP en deux séances. Une idée guide l'ensemble : écrire une fonction ne suffit pas, il faut aussi savoir dire **ce qu'elle fait** et vérifier **qu'elle le fait**.

<!-- more -->

!!! success "Accès direct aux ressources du Chapitre II"
    - 🔎 **Activités :**
        - [Activité 1 : Les mêmes briques dans plusieurs langages](../../NSI1/C2/C2A1.md){ .md-button }
        - [Activité 2 : Une fonction fiable](../../NSI1/C2/C2A2.md){ .md-button }
    - 📖 **Cours :**
        - [Cours 1 : Les constructions élémentaires](../../NSI1/C2/C2C1.md){ .md-button }
        - [Cours 2 : Écrire, spécifier et tester une fonction](../../NSI1/C2/C2C2.md){ .md-button }
    - ✏️ **Exercices :**
        - [Constructions élémentaires et fonctions](../../NSI1/C2/C2E1.md){ .md-button .md-button--primary }
    - 🧪 **TP ASCII Art :**
        - [Séance 1 : Dessiner des carrés](../../NSI1/C2/C2TP2a.md){ .md-button }
        - [Séance 2 : Le sapin (TP noté)](../../NSI1/C2/C2TP2b.md){ .md-button }

---

### 🛠️ Ce qui change :

1. **Le tableau d'exécution :** une méthode pour suivre une boucle ligne par ligne, sur papier, et comprendre ce que fait vraiment un programme.
2. **`return` ou `print` ?** Une section du cours 2 et un exercice sont consacrés à cette différence essentielle.
3. **Lire un message d'erreur :** une méthode pour retrouver la ligne à corriger, au lieu de modifier son code au hasard.
4. **Utiliser une documentation :** savoir importer une bibliothèque, c'est bien ; savoir lire ce que font ses fonctions, c'est mieux.
5. **Un TP plus progressif :** des grilles aident à trouver la formule de chaque ligne, d'abord sur des carrés, puis sur le sapin.

### 🎯 À revoir, même si le chapitre est déjà passé

Une fonction qui **affiche** un résultat ne le **renvoie** pas. Après `print`, la valeur est à l'écran, mais le reste du programme ne peut pas s'en servir. C'est l'une des confusions les plus fréquentes, jusqu'en Terminale : la section 2 du cours 2 et l'exercice 6 permettent de la régler une bonne fois pour toutes.

Bon code, et n'oubliez pas les tests !
