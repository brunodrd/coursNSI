---
pdf: true
---

# 🧪 TP 2 – Observer le dialogue entre le client et le serveur

!!! abstract "À la fin de ce TP, je sais…"
    1. **Observer** les requêtes et les réponses dans les outils de développement.
    2. **Dire** ce qui est exécuté par le client et par le serveur.
    3. **Montrer** qu'un cookie est mémorisé par le client et retransmis au serveur.

**Durée** : 2 h en tout. Ce TP se fait **en même temps** que le cours [C6C3](C6C3.md) : on observe d'abord ici, puis on lit la section du cours indiquée à la fin de chaque partie. **Prérequis** : la ligne de commande (chapitre I).

**Fichiers** : [C6_serveur.zip](fichiers/C6_serveur.zip). Il contient un petit serveur web, écrit en Python. Pendant ce TP, le même ordinateur joue les deux rôles : le serveur dans le terminal, le client dans Firefox.

## 1. 🚀 Lancer le serveur

1. Extraire l'archive, puis ouvrir un terminal dans le dossier `C6_serveur`.
2. Lancer le serveur :

    ```text
    python3 serveur.py
    ```

3. Dans Firefox, ouvrir une **fenêtre privée** (++ctrl+shift+p++), puis l'adresse `http://localhost:8000`.
4. Placer les deux fenêtres côte à côte : le terminal affiche chaque requête reçue et chaque réponse envoyée.

Pour arrêter le serveur, taper ++ctrl+c++ dans le terminal.

!!! warning "Attention : si l'adresse est déjà utilisée"
    Le message `Address already in use` signifie qu'un serveur tourne déjà. Chercher l'autre terminal et arrêter ce serveur avec ++ctrl+c++.

## 2. ✉️ Requêtes et réponses

Dans Firefox, ouvrir les outils de développement (++f12++), onglet « Réseau », puis recharger la page d'accueil. Chaque ligne du tableau est une requête. Un clic sur une ligne en montre le détail.

!!! question "À faire"
    **Q1.** Combien de requêtes ont été envoyées ? Recopier et compléter le tableau avec une ligne par requête.

    | Méthode | Chemin | Code de la réponse | Type de la ressource |
    |---|---|---|---|
    | GET | `/` | | |

    **Q2.** Ouvrir le code de la page (++ctrl+u++). Pour chaque ressource autre que `/`, donner l'élément HTML qui a provoqué la requête.

    **Q3.** Saisir l'adresse `http://localhost:8000/horaires`. Quel est le code de la réponse ? Que signifie-t-il ?

Ensuite, lire les sections 1 et 2 du cours [C6C3](C6C3.md).

## 3. ⏱️ Client ou serveur ?

La page d'accueil propose un bouton « Quelle heure est-il ? » et un lien « L'heure du serveur ».

!!! question "À faire"
    **Q4.** Cliquer plusieurs fois sur le bouton en regardant le terminal. Une requête apparaît-elle ? Quelle machine calcule l'heure ?

    **Q5.** Cliquer sur le lien. Quelles requêtes apparaissent ? Quelle machine calcule l'heure, cette fois ?

    **Q6.** Revenir à l'accueil, puis **arrêter le serveur**. Le bouton fonctionne-t-il encore ? Et le lien ? Expliquer en deux phrases. Relancer ensuite le serveur.

    **Q7.** Ouvrir `pages.py` et trouver la fonction qui fabrique la page de l'heure. Dans Firefox, afficher le code de cette page (++ctrl+u++). Y voit-on la fonction Python ? Que voit-on à la place ?

    **Q8.** Modifier cette fonction pour que la page affiche aussi « Bonjour ! ». Relancer le serveur et vérifier.

Ensuite, lire la section 3 du cours [C6C3](C6C3.md).

## 4. 🍪 Ce que le client mémorise

Le lien « Mes visites » ouvre la page `/visites`. Dans les outils de développement, l'onglet « Stockage » montre les cookies conservés par le navigateur.

!!! question "À faire"
    **Q9.** Ouvrir la page `/visites`, puis la recharger deux fois. À l'aide du terminal, recopier et compléter le tableau.

    | Visite | Cookie envoyé par le client | Cookie renvoyé par le serveur | Nombre affiché |
    |---|---|---|---|
    | 1 | | | |
    | 2 | | | |
    | 3 | | | |

    **Q10.** Dans l'onglet « Stockage », donner à `visites` la valeur 41 (double-clic sur la valeur), puis recharger la page. Quel nombre s'affiche ? Quelle machine conserve ce nombre ?

    **Q11.** Arrêter le serveur, le relancer, puis recharger la page. Le compte repart-il à 1 ? Expliquer.

    **Q12.** Un site marchand enregistre le prix d'un article dans un cookie, puis utilise ce cookie pour calculer la somme à payer. D'après la question 10, pourquoi est-ce une mauvaise idée ? Répondre en deux phrases.

Ensuite, lire la section 4 du cours [C6C3](C6C3.md).

## 5. 🧠 Synthèse

!!! abstract "À retenir"
    - Afficher une page demande plusieurs requêtes : une par ressource.
    - Un clic traité en JavaScript ne produit pas de requête ; un clic sur un lien en produit une.
    - Le client reçoit le **résultat** des calculs du serveur, jamais son programme.
    - Un cookie est conservé par le **client** : il survit à l'arrêt du serveur, et l'utilisateur peut le modifier.
