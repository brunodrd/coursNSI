---
date: 2026-12-21 10:00:00
categories:
  - Première
  - NSI
  - Cours
  - Exercices
  - TP
tags:
  - Réseaux
  - Adresse IP
  - TCP/IP
  - Encapsulation
  - Bit alterné
  - Filius
---

# Refonte complète du Chapitre VIII : Réseaux

Le **Chapitre VIII** de Première est entièrement réécrit. On part du réseau du lycée et de l'adresse de son propre poste, on suit des données découpées en paquets et emballées couche par couche, puis on joue au tableau un protocole qui récupère les paquets perdus : le **bit alterné**. Deux TP sur le simulateur **Filius** permettent de construire ses propres réseaux.

<!-- more -->

!!! success "Accès direct aux ressources du Chapitre VIII"
    - 🔌 **Architecture d'un réseau :**
        - [Cours 1 : Architecture d'un réseau et adresses IP](../../NSI1/C8/C8C1.md){ .md-button } [Exercices 1](../../NSI1/C8/C8E1.md){ .md-button .md-button--primary }
    - 📦 **Paquets et protocoles :**
        - [Cours 2 : Paquets et protocoles](../../NSI1/C8/C8C2.md){ .md-button } [Exercices 2](../../NSI1/C8/C8E2.md){ .md-button .md-button--primary }
    - 🔁 **Le protocole du bit alterné :**
        - [Cours 3 : Le bit alterné](../../NSI1/C8/C8C3.md){ .md-button } [Exercices 3](../../NSI1/C8/C8E3.md){ .md-button .md-button--primary }
    - 🧪 **Simuler un réseau avec Filius :**
        - [TP 1 : Un réseau local](../../NSI1/C8/C8TP1.md){ .md-button } [TP 2 : Relier deux réseaux](../../NSI1/C8/C8TP2.md){ .md-button }

---

### 🛠️ Ce qui change :

1. **Le réseau du lycée comme point de départ :** chacun lit sur son poste son adresse IP et l'adresse de sa passerelle, puis on découvre le rôle de chaque appareil : commutateur, point d'accès Wi-Fi, routeur.
2. **Les adresses IP pas à pas :** partie réseau et partie machine, masque, nombre de machines d'un réseau, avec l'exemple du réseau du lycée.
3. **Pourquoi des paquets ?** Un calcul simple montre ce que l'on gagne à découper les données : en cas d'erreur, on ne renvoie qu'un petit morceau.
4. **L'encapsulation en poupées russes :** chaque couche ajoute son en-tête, et l'on distingue enfin l'adresse IP, qui reste la même de bout en bout, de l'adresse MAC, qui change à chaque routeur.
5. **Le bit alterné joué en classe :** trois élèves, Alice, Bob et le réseau, échangent des cartes, puis on suit le protocole sur des chronogrammes, jusqu'au cas où il se trompe.
6. **Deux TP Filius :** construire un réseau local, puis relier deux réseaux par un routeur et observer une page web voyager.
7. **Dix-neuf exercices progressifs,** répartis en trois feuilles, avec deux prolongements en Python.

### 🎯 L'essentiel à retenir

Deux machines branchées sur le même commutateur ne communiquent directement que si elles sont dans le même réseau. Pour joindre une machine d'un autre réseau, on passe par un **routeur**, la **passerelle** : c'est ainsi que des millions de réseaux reliés entre eux forment Internet.

Bon voyage sur le réseau !
