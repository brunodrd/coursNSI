---
pdf: true
---

# 🧪 TP 1 – Réaliser une interface : la pénalité de retard

!!! abstract "À la fin de ce TP, je sais…"
    1. **Traduire** un cahier des charges en composants graphiques et en fonctions.
    2. **Modifier** une fonction JavaScript exécutée lors d'un clic.
    3. **Tester** une interface, y compris avec des saisies incorrectes.

**Durée** : 2 h. **Prérequis** : cours [C6C1](C6C1.md) et [C6C2](C6C2.md).

**Fichiers** : [C6TP1.zip](fichiers/C6TP1.zip). Extraire le dossier, ouvrir `penalite.html` dans Firefox, et les trois fichiers dans l'éditeur de texte. Après chaque modification : enregistrer, puis recharger la page.

## 1. 📜 Le cahier des charges

La médiathèque veut une page qui calcule ce que doit payer un lecteur en retard. Voici sa demande.

| Numéro | Exigence |
|---|---|
| E1 | L'utilisateur saisit le nombre de jours de retard et le nombre de livres. |
| E2 | Un bouton « Calculer » affiche la somme à payer, en euros. |
| E3 | Le tarif est de 10 centimes par livre et par jour de retard. |
| E4 | La somme ne dépasse jamais 5 €. |
| E5 | Si un nombre est négatif, la page affiche « Saisie incorrecte » à la place de la somme. |
| E6 | Un bouton « Effacer » vide les champs et le résultat. |

!!! question "À faire"
    **Q1.** Quels composants graphiques faut-il ? Donner leur balise et l'exigence à laquelle ils répondent.

    **Q2.** Calculer à la main la somme due dans les quatre cas suivants. Ces résultats serviront de tests.

    | Jours | Livres | Somme due |
    |---|---|---|
    | 3 | 2 | |
    | 0 | 4 | |
    | 25 | 2 | |
    | 30 | 2 | |

## 2. 🏗️ Décrire l'interface (E1)

Le comportement de la page est déjà en partie écrit. Le fichier `penalite.js` contient deux fonctions, qui se partagent le travail :

- `penalite(jours, livres)` fait le **calcul** et renvoie un nombre de centimes. Elle ne s'occupe pas de la page ;
- `calculer()` s'occupe de la **page** : elle lit les champs, appelle `penalite`, puis affiche le résultat.

!!! question "À faire"
    **Q3.** Dans `penalite.html`, à la place du commentaire, ajouter deux champs de nombre avec leur étiquette. Leurs identifiants doivent être `jours` et `livres` : la fonction `calculer` les utilise déjà.

    **Q4.** Ajouter un bouton « Calculer » associé à la fonction `calculer`. Cliquer : quel résultat s'affiche, quelles que soient les valeurs saisies ? Pourquoi ?

## 3. ⚙️ Programmer le calcul (E2, E3 et E4)

La fonction `penalite` renvoie toujours 0. Il faut maintenant lui faire calculer la somme.

!!! tip "Pourquoi compter en centimes ?"
    Un nombre comme 0,1 n'est pas représenté exactement en machine (cours [C3C3](../C3/C3C3.md)) : `0.1 * 3` donne `0.30000000000000004`, en JavaScript comme en Python. Avec des centimes, on calcule sur des entiers. La division par 100 et `toFixed(2)`, qui écrit deux chiffres après la virgule, ne servent qu'à l'affichage.

!!! question "À faire"
    **Q5.** Modifier `penalite` pour respecter l'exigence E3. Ouvrir la console (++f12++), et vérifier que `penalite(3, 2)` donne 60.

    **Q6.** Ajouter une conditionnelle pour respecter l'exigence E4. Quelle est la valeur du plafond, en centimes ?

    **Q7.** Vérifier dans la page les quatre cas de la question 2. Noter ceux qui échouent, corriger, recommencer.

??? tip "Coup de pouce 1 : l'idée"
    On range d'abord le résultat du calcul dans une variable `somme`. Puis on regarde si cette somme dépasse le plafond. Si oui, on la remplace par le plafond. Enfin, on la renvoie.

??? tip "Coup de pouce 2 : le code à compléter"
    ```javascript
    function penalite(jours, livres) {
        let somme = 10 * …;
        if (…) {
            somme = …;
        }
        return somme;
    }
    ```

## 4. 🛡️ Prévoir les saisies incorrectes (E5)

!!! question "À faire"
    **Q8.** Saisir −3 jours et 2 livres. Qu'affiche la page ? Pourquoi est-ce gênant ?

    **Q9.** Modifier `calculer` pour respecter l'exigence E5. En JavaScript, « ou » s'écrit `||`.

    **Q10.** Que se passe-t-il quand les deux champs sont vides ? Est-ce prévu par le cahier des charges ? Que proposeriez-vous à la médiathèque ? Répondre par une ou deux phrases.

??? tip "Coup de pouce 1 : l'idée"
    La fonction a déjà lu `jours` et `livres`. Avant d'afficher la somme, on teste si l'un des deux est négatif. Selon la réponse, on écrit l'un ou l'autre texte dans l'élément `resultat`.

??? tip "Coup de pouce 2 : le code à compléter"
    ```javascript
    let resultat = document.getElementById("resultat");
    if (jours < 0 || …) {
        resultat.textContent = …;
    } else {
        let centimes = penalite(jours, livres);
        resultat.textContent = "À payer : " + (centimes / 100).toFixed(2) + " €";
    }
    ```

## 5. 🧹 Effacer (E6)

!!! question "À faire"
    **Q11.** Ajouter le bouton « Effacer » et écrire la fonction `effacer`. Pour vider un champ, on lui donne la valeur `""` : `document.getElementById("jours").value = "";`.

## ⭐ Pour aller plus loin

L'étoile signale un prolongement.

- Afficher la somme en rouge quand le plafond est atteint.
- Faire le calcul dès que l'on modifie un nombre, sans bouton « Calculer ».
