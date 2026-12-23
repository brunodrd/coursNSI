---
pdf: true
---

# 🧪 TP 2 – Relier deux réseaux par un routeur avec Filius

!!! abstract "À la fin de ce TP, je sais…"
    1. **Relier** deux réseaux par un routeur dans Filius.
    2. **Expliquer** le rôle de la passerelle.
    3. **Observer** l'encapsulation lors de la consultation d'une page web.

**Durée** : 2 h. **Prérequis** : TP [C8TP1](C8TP1.md) ; cours [C8C1](C8C1.md), section 5 ; cours [C8C2](C8C2.md), sections 3 et 4. **Travail rendu** : le projet Filius `C8TP2_nom1_nom2.fls`, et les réponses aux questions sur papier.

On va construire dans Filius le réseau étudié dans le cours C8C1 :

![Deux réseaux reliés par un routeur R. À gauche, le réseau 192.168.1.0/24 : un commutateur relie les postes A (.1) et B (.2). À droite, le réseau 192.168.2.0/24 : un commutateur relie les postes C (.1) et D (.2). Le routeur R a une interface dans chaque réseau, d'adresse .254 des deux côtés.](img/deux_reseaux_routeur.svg)

## 1. 🔌 Construire les deux réseaux

En mode conception, placer quatre ordinateurs, deux switchs et un **routeur**. Filius demande le nombre d'interfaces du routeur : en choisir 2. Relier les équipements comme sur le schéma.

Configurer les ordinateurs dans leur panneau de configuration, comme au TP 1, **en laissant vide le champ « Passerelle » pour l'instant** :

| Nom | Adresse IP | Masque |
|---|---|---|
| A | `192.168.1.1` | `255.255.255.0` |
| B | `192.168.1.2` | `255.255.255.0` |
| C | `192.168.2.1` | `255.255.255.0` |
| D | `192.168.2.2` | `255.255.255.0` |

Double-cliquer sur le routeur : chaque onglet correspond à une interface. Donner l'adresse `192.168.1.254` à l'interface reliée au réseau de A et B, et `192.168.2.254` à l'interface reliée au réseau de C et D, avec le masque `255.255.255.0`.

!!! question "À faire"
    **Q1.** Pourquoi le routeur a-t-il besoin de **deux** adresses IP ?

## 2. 🚪 Le rôle de la passerelle

Passer en mode simulation et installer la ligne de commande sur A.

!!! question "À faire"
    **Q2.** Depuis A, faire un ping vers B, puis vers C. Lequel réussit ? Expliquer pourquoi l'autre échoue, alors que tout est relié par des câbles.

    **Q3.** Repasser en mode conception. Indiquer `192.168.1.254` comme passerelle de A **seulement**. Refaire le ping de A vers C. Le ping réussit-il ? Que manque-t-il à C pour pouvoir **répondre** ?

    **Q4.** Donner une passerelle correcte à B, C et D. Vérifier que A peut maintenant joindre C et D.

    **Q5.** Depuis A, taper `traceroute 192.168.2.2`. Par quelle machine les paquets passent-ils avant d'atteindre D ?

## 3. 🌐 Consulter une page web

Sur D, installer le **Serveur web**, comme la ligne de commande au TP 1 (« Installation des logiciels », flèche verte, « Appliquer les modifications »), puis le lancer et le démarrer. Sur A, installer de la même façon le **Navigateur web**. Faire un clic droit sur A et afficher les échanges de données, puis, dans le navigateur de A, saisir l'adresse `http://192.168.2.2`.

!!! question "À faire"
    **Q6.** La page d'accueil du serveur s'affiche-t-elle ?

    **Q7.** Dans la fenêtre des échanges, la colonne « Couche » indique la couche de chaque message. Quelles couches apparaissent pour la page web ? Pour un ping (partie 2), quelles couches apparaissaient ?

    **Q8.** Repérer la ligne qui contient la requête `GET` envoyée au serveur. À quelle couche appartient-elle, et quel protocole utilise-t-elle ?

    **Q9.** Quand D envoie la page, A lui répond par des messages TCP qui ne contiennent pas de données. À l'aide du cours C8C2 (section 4), dire à quoi servent ces messages.

    **Q10.** Expliquer, en citant les quatre couches, comment la requête `GET` est encapsulée avant de quitter A.

??? info "Hors programme : l'ouverture de la connexion TCP"
    Avant la requête `GET`, on voit aussi trois messages TCP sans données. Ils ouvrent la **connexion** : A et D vérifient que l'autre est prêt et choisissent les premiers numéros de leurs segments. Ce détail n'est pas au programme.

## 4. 🧠 Synthèse

!!! abstract "À retenir"
    - Un routeur a une adresse IP dans chacun des réseaux qu'il relie.
    - Pour joindre une machine d'un autre réseau, une machine envoie ses paquets à sa **passerelle** : il faut la configurer sur l'expéditeur **et** sur le destinataire, pour que la réponse puisse revenir.
    - Un ping n'utilise pas la couche transport ; la consultation d'une page web utilise les quatre couches : HTTP dans TCP, dans IP, dans une trame Ethernet.
