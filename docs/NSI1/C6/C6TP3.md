---
pdf: true
---

# 🧪 TP 3 – Formulaires : comparer GET et POST

!!! abstract "À la fin de ce TP, je sais…"
    1. **Relier** le code d'un formulaire à la requête envoyée.
    2. **Comparer** la transmission des paramètres par GET et par POST.
    3. **Reconnaître** une transmission chiffrée.

**Durée** : 2 h. **Prérequis** : cours [C6C4](C6C4.md) et TP [C6TP2](C6TP2.md).

**Fichiers** : [C6_serveur.zip](fichiers/C6_serveur.zip), le même serveur qu'au TP 2. Le lancer avec `python3 serveur.py`, puis ouvrir `http://localhost:8000` dans une fenêtre privée de Firefox, à côté du terminal.

!!! warning "Attention : pas de vrai mot de passe"
    Le serveur affiche dans le terminal tout ce qu'il reçoit. Utiliser seulement un identifiant et un mot de passe **inventés**.

## 1. 🔍 La recherche : méthode GET

!!! question "À faire"
    **Q1.** Dans le code de la page d'accueil (++ctrl+u++), repérer le formulaire de recherche. Relever la valeur de `action`, celle de `method`, et le `name` de chaque champ.

    **Q2.** Chercher les romans de Verne. Recopier l'URL affichée, et entourer les paramètres.

    **Q3.** Retrouver ces paramètres dans le terminal. Dans quelle ligne de la requête sont-ils placés ?

    **Q4.** Sans revenir au formulaire, modifier l'URL dans la barre d'adresse pour obtenir les **pièces de théâtre** de **Corneille**. Quelle URL avez-vous écrite ?

    **Q5.** Avec le formulaire, chercher les poésies de Leconte de Lisle. Par quel caractère les espaces ont-ils été remplacés dans l'URL ?

## 2. 📮 La connexion : méthode POST

!!! question "À faire"
    **Q6.** Remplir le formulaire de connexion avec l'identifiant `camille` et le mot de passe `essai 974`, puis valider. L'URL contient-elle ces informations ?

    **Q7.** Dans le terminal, retrouver le mot de passe. Où est-il placé dans la requête ? Est-il chiffré ?

    **Q8.** Dans l'onglet « Réseau » de Firefox, cliquer sur la requête `connexion`, puis sur l'onglet « Requête ». Que voit-on ?

## 3. 🔄 Et si l'on changeait de méthode ?

!!! question "À faire"
    **Q9.** Ouvrir `accueil.html` dans l'éditeur. Dans le formulaire de connexion, remplacer `method="post"` par `method="get"`, enregistrer, puis recharger la page d'accueil et se connecter de nouveau. Qu'est-ce qui change dans la barre d'adresse ?

    **Q10.** Citer deux endroits où une autre personne pourrait maintenant lire ce mot de passe, sans rien connaître aux réseaux. Remettre ensuite `method="post"`.

    **Q11.** Recopier et compléter le tableau.

    | | GET | POST |
    |---|---|---|
    | Où sont les paramètres ? | | |
    | Sont-ils visibles dans la barre d'adresse ? | | |
    | Sont-ils chiffrés par la méthode elle-même ? | | |
    | Exemple d'usage | | |

## 4. 🔒 La transmission chiffrée

!!! question "À faire"
    **Q12.** Ouvrir le site `https://fr.wikipedia.org`. Cliquer sur le cadenas de la barre d'adresse. Qu'indique Firefox sur la connexion ? Quelle organisation a délivré le certificat du site ?

    **Q13.** Le serveur du TP utilise HTTP. Rédiger, en trois phrases au plus, un conseil à la médiathèque : quelle méthode garder pour la connexion, quel protocole adopter, et pourquoi il faut les **deux**.

## ⭐ Pour aller plus loin

L'étoile signale un prolongement. Dans `accueil.html`, ajouter au formulaire de recherche une case à cocher de `name` égal à `disponible`. Comparer les requêtes envoyées quand la case est cochée, puis quand elle ne l'est pas. Que constate-t-on ?
