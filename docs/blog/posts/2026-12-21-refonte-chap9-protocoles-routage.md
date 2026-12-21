---
date: 2026-12-21
categories:
  - Terminale
  - NSI
  - Cours
  - Exercices
tags:
  - Réseaux
  - Routage
  - RIP
  - OSPF
  - Graphes
  - Baccalauréat
---

# Refonte complète du Chapitre IX : Protocoles de routage

Le **Chapitre IX** de Terminale est entièrement réécrit. Un même réseau de cinq routeurs sert de fil rouge : on y suit un paquet de routeur en routeur, puis on compare les routes choisies par les protocoles **RIP** et **OSPF**. C'est exactement ce que demandent les sujets du baccalauréat.

<!-- more -->

!!! success "Accès direct aux ressources du Chapitre IX"
    - 📖 **Cours :**
        - [Cours : Protocoles de routage](../../NSITerm/ARSE/C9C1.md){ .md-button }
    - ✏️ **Pour s'entraîner :**
        - [Exercices](../../NSITerm/ARSE/C9E1.md){ .md-button .md-button--primary }

---

### 🛠️ Ce qui change :

1. **La table de routage au centre :** un exemple complet montre comment lire les tables pour retrouver, routeur après routeur, la route d'un paquet. C'est la compétence demandée par le programme.
2. **Table ou protocole ?** Le cours distingue clairement la table, consultée pour chaque paquet, et le protocole de routage, qui sert à la remplir.
3. **RIP pas à pas :** un tableau montre comment les routeurs apprennent les routes, échange après échange, et ce qui se passe en cas de panne.
4. **OSPF et la formule du coût :** calcul du coût à partir du débit, et l'inverse. Attention, la constante de la formule change d'un sujet à l'autre : on utilise toujours celle de l'énoncé.
5. **Une première idée des graphes :** choisir une route, c'est chercher un plus court chemin. On y reviendra au chapitre des graphes.
6. **Six exercices progressifs,** de la lecture de tables jusqu'à un exercice en Python, dans l'esprit des sujets d'examen.

### 🎯 L'essentiel à retenir

Un routeur ne connaît pas le chemin complet d'un paquet : il choisit seulement à quel routeur voisin le transmettre. Pour trouver la route, on suit donc les tables d'un routeur à l'autre, jusqu'à celui qui est directement relié au réseau de destination.

Bonne route !
