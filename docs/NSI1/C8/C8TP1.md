---
pdf: true
---

# 🧪 TP 1 – Simuler un réseau local avec Filius

!!! abstract "À la fin de ce TP, je sais…"
    1. **Construire** et configurer un réseau local dans le simulateur Filius.
    2. **Tester** une liaison avec les commandes `ipconfig` et `ping`.
    3. **Observer** les échanges de données entre deux machines.

**Durée** : 2 h. **Prérequis** : cours [C8C1](C8C1.md) ; cours [C8C2](C8C2.md), section 5 (adresse MAC). **Travail rendu** : le projet Filius enregistré, et les réponses aux questions sur papier.

Filius est un simulateur de réseau : on y dessine un réseau, on configure ses machines, puis on le fait fonctionner, sans toucher au vrai réseau du lycée. Il a deux modes, que l'on choisit avec les boutons de la barre d'outils :

| Mode | Bouton | Ce qu'on y fait |
|---|---|---|
| conception | ![Bouton du mode conception de Filius : un marteau.](img/filius_mode_conception.png) | placer les machines et les câbles, configurer les adresses |
| simulation | ![Bouton du mode simulation de Filius : un triangle vert.](img/filius_mode_simulation.png) | faire fonctionner le réseau, lancer des logiciels sur les machines |

!!! warning "Attention : enregistrer son travail"
    Enregistrer le projet dès la partie 1, dans votre dossier personnel, sous le nom `C8TP1_nom1_nom2.fls`, puis régulièrement. Un autre groupe peut utiliser ce poste à l'heure suivante.

## 1. 🔌 Construire le réseau

En mode conception, faire glisser trois **ordinateurs** et un **switch** (commutateur, nommé « Switch / Wi-Fi » dans Filius) depuis la colonne de gauche, puis les relier par des **câbles** : cliquer sur l'outil câble, puis sur les deux équipements à relier.

Double-cliquer sur chaque ordinateur : son panneau de configuration s'ouvre en bas de la fenêtre. Remplir les champs « Nom », « Adresse IP » et « Masque » comme dans le tableau suivant. Laisser vides « Passerelle » et « Serveur DNS », et laisser décochées les cases de droite. Attention : Filius propose une adresse par défaut, `192.168.0.10`, qu'il faut remplacer.

| Nom | Adresse IP | Masque |
|---|---|---|
| M1 | `192.168.1.1` | `255.255.255.0` |
| M2 | `192.168.1.2` | `255.255.255.0` |
| M3 | `192.168.1.3` | `255.255.255.0` |

!!! question "À faire"
    **Q1.** Écrire l'adresse de M1 en notation CIDR, puis donner l'adresse du réseau des trois machines.

    **Q2.** Combien de machines pourrait-on encore ajouter à ce réseau ?

## 2. 📡 Tester la liaison

Passer en mode simulation. Double-cliquer sur M1 : son bureau s'ouvre. Ouvrir « Installation des logiciels ». Dans la liste « Disponibles », sélectionner **Ligne de commande**, la faire passer dans la liste « Installés » avec la flèche verte, puis cliquer sur « Appliquer les modifications ». Revenir à l'écran d'accueil et lancer la ligne de commande.

!!! question "À faire"
    **Q3.** Taper `ipconfig`. Relever l'adresse IP, le masque et l'**adresse physique** (adresse MAC) de M1. Combien d'octets compte cette adresse MAC ?

    **Q4.** Taper `ping 192.168.1.3`. Combien de réponses M1 reçoit-elle ? Que signifie ce résultat ?

    **Q5.** Taper `ping 192.168.1.9`. Que se passe-t-il ? Pourquoi ?

## 3. 📋 Observer les échanges

Fermer la ligne de commande. Faire un clic droit sur M1, puis choisir « Afficher les échanges de données ». Une fenêtre affiche une ligne par message envoyé ou reçu par M1. Relancer la ligne de commande de M1, et taper `ping 192.168.1.2`.

!!! question "À faire"
    **Q6.** Les premières lignes utilisent le protocole **ARP**. Cliquer sur la première : quelle question M1 pose-t-elle ? À quelle adresse MAC de destination l'envoie-t-elle, et pourquoi à celle-là ?

    **Q7.** Qui répond, et avec quelle information ?

    **Q8.** Les lignes suivantes utilisent le protocole **ICMP** : c'est le ping. Combien de messages ICMP voit-on pour un ping ? Associer chacun à « aller » ou « retour ».

    **Q9.** Taper une deuxième fois `ping 192.168.1.2`. Les lignes ARP réapparaissent-elles ? Proposer une explication.

??? info "Pour aller plus loin : ARP"
    Le protocole ARP est présenté dans le cours C8C2, section 5. Il n'est pas au programme : retenir seulement qu'une machine doit connaître l'adresse MAC de son voisin pour construire une trame.

## 4. ⚠️ Une machine mal configurée

Repasser en mode conception. Ajouter un ordinateur M4, le relier au switch, et lui donner l'adresse `192.168.2.4` avec le masque `255.255.255.0`.

!!! question "À faire"
    **Q10.** Depuis M1, taper `ping 192.168.2.4`. Le ping réussit-il ?

    **Q11.** M4 est pourtant branchée sur le même switch que M1. Expliquer le résultat par une phrase, à l'aide du cours C8C1 (section 5).

    **Q12.** Modifier l'adresse de M4 pour que le ping réussisse, et vérifier.

## 5. ⭐ Agrandir le réseau

Ajouter un deuxième switch, relié au premier par un câble, et deux ordinateurs M5 (`192.168.1.5/24`) et M6 (`192.168.1.6/24`) reliés à ce second switch.

!!! question "À faire"
    **Q13.** Depuis M1, faire un ping vers M6. Combien de réseaux le schéma compte-t-il ? Justifier.

## 6. 🧠 Synthèse

!!! abstract "À retenir"
    - `ipconfig` affiche la configuration d'une machine ; `ping` vérifie qu'une autre machine répond.
    - Avant d'envoyer des données à une machine de son réseau, une machine doit connaître son adresse MAC.
    - Deux machines branchées sur le même switch ne communiquent directement que si elles sont dans le même réseau IP.

??? info "Sources"
    Ce TP prolonge une activité Filius de D. Roche.
