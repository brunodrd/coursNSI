---
date: 2026-12-23 12:00:00
categories:
  - Première
  - NSI
  - Cours
  - Exercices
  - TP
tags:
  - Web
  - HTML
  - JavaScript
  - Événements
  - Client-serveur
  - HTTP
  - Cookies
  - Formulaires
  - HTTPS
---

# Refonte complète du Chapitre VI : Interactions sur le Web

Le **Chapitre VI** de Première est entièrement réécrit. On part d'une page web et de ses boutons, on programme ce qui se passe quand on clique, puis on passe de l'autre côté de l'écran : que devient une demande quand elle arrive au **serveur** ? Un petit site de médiathèque, à lancer sur son propre ordinateur, permet de tout observer en direct.

<!-- more -->

!!! success "Accès direct aux ressources du Chapitre VI"
    - 🧩 **La page web et ses composants :**
        - [Cours 1 : La page web](../../NSI1/C6/C6C1.md){ .md-button } [Exercices 1](../../NSI1/C6/C6E1.md){ .md-button .md-button--primary }
    - 🖱️ **Événements et JavaScript :**
        - [Cours 2 : Rendre une page interactive](../../NSI1/C6/C6C2.md){ .md-button } [Exercices 2](../../NSI1/C6/C6E2.md){ .md-button .md-button--primary } [TP 1 : Réaliser une interface](../../NSI1/C6/C6TP1.md){ .md-button }
    - 🤝 **Le dialogue entre le client et le serveur :**
        - [Cours 3 : Client et serveur](../../NSI1/C6/C6C3.md){ .md-button } [TP 2 : Observer les échanges](../../NSI1/C6/C6TP2.md){ .md-button } [Exercices 3](../../NSI1/C6/C6E3.md){ .md-button .md-button--primary }
    - 📮 **Envoyer des données :**
        - [Cours 4 : Formulaires, GET, POST et HTTPS](../../NSI1/C6/C6C4.md){ .md-button } [Exercices 4](../../NSI1/C6/C6E4.md){ .md-button .md-button--primary } [TP 3 : Comparer GET et POST](../../NSI1/C6/C6TP3.md){ .md-button }

---

### 🛠️ Ce qui change :

1. **Décrire, puis programmer :** le HTML dit qu'il y a un bouton, le JavaScript dit ce qu'il fait. Cette séparation guide les deux premiers cours.
2. **Des fonctions JavaScript expliquées ligne par ligne :** on apprend à les lire, puis à les modifier, sans devenir expert du langage.
3. **Un vrai cahier des charges :** le TP 1 demande de réaliser, étape par étape, la page qui calcule une pénalité de retard.
4. **Son propre serveur web :** un programme Python, à lancer sur son ordinateur, affiche chaque requête reçue et chaque réponse envoyée.
5. **Qui exécute quoi ?** On arrête le serveur pour voir ce qui fonctionne encore, et ce qui ne fonctionne plus.
6. **Les cookies, enfin expliqués :** ce que le navigateur garde en mémoire, et ce qu'il redonne au serveur à chaque requête.
7. **GET, POST et HTTPS :** un simulateur montre, étape par étape, ce qu'une personne malveillante peut lire sur le réseau.
8. **Vingt-quatre exercices,** répartis en quatre feuilles, avec trois prolongements ⭐.

### 🎯 L'essentiel à retenir

Devant une page web, on se pose toujours la même question : **qui fait quoi, et quand ?** Le client demande, le serveur calcule et répond, puis le navigateur affiche la page et exécute le JavaScript. Et pour un mot de passe, il faut POST **et** HTTPS : POST évite de l'afficher dans la barre d'adresse, seul HTTPS le chiffre.

Bonne découverte des coulisses du Web !
