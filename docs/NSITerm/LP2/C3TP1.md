# TP - Modularité et mise au point de programmes
## Thématique : Conception et utilisation d'un module de gestion du temps

**Durée:** 2h

**Compétences du programme NSI mobilisées :**

* Spécifier une interface et la séparer de son implémentation.
* Utiliser des API ou des bibliothèques, exploiter leur documentation.
* Créer des modules simples et les documenter.
* Documenter un programme et rédiger des préconditions à l'aide d'assertions `assert`.

**Pratiques complémentaires abordées dans ce TP** *(conventions Python utiles, mais non exigibles) :*

* Gérer l'espace de noms lors d'un import (`import ... as ...` plutôt que `from ... import *`).
* Protéger le code de test d'un module avec la clause `if __name__ == "__main__":`.

## Contextualisation

> Lors du développement d'un projet informatique complexe, réécrire les mêmes fonctions de calcul de durées ou de conversion de temps dans chaque fichier est inefficace et source d'erreurs.
>
> L'objectif de ce TP est de découvrir, puis d'étendre, un module réutilisable nommé `horloge`, qui fournit des services de conversion et de calcul sur les durées exprimées en secondes, minutes et heures.

**Un fichier zippé contenant le notebook jupyter ainsi que les modules (_compilés_) sera fourni**.

## Avant de commencer: trois mots à ne pas confondre

Ce TP emploie constamment trois mots — **interface**, **implémentation**, **API** — . Il faut prendre le temps de les distinguer maintenant, car l'intégralité du TP y fait référence.

* **Interface** : ce que l'on voit et utilise *de l'extérieur* d'une fonction, d'un module ou
  d'une structure de données — son nom, ses paramètres, ce qu'elle fait (en langage naturel,
  dans sa docstring), et ses préconditions. C'est un **contrat** entre celui qui écrit le code
  et celui qui l'utilise: tant que le contrat est respecté, peu importe comment il est tenu!
* **Implémentation** : le code qui réalise *réellement* ce que l'interface promet — les lignes
  à l'intérieur du corps de la fonction. Deux implémentations différentes peuvent respecter
  exactement la même interface (produire le même résultat par un chemin interne différent) sans
  que l'utilisateur du module ne s'en aperçoive ni n'ait besoin de le savoir.
* **API** (*Application Programming Interface* ou **interface de programmation**) : ce terme désigne l'**ensemble** des interfaces (fonctions, classes, constantes...) qu'un module ou une bibliothèque met à disposition.

Une API et une interface, c'est la même idée ; on parle d'API quand on désigne l'ensemble des services offerts par tout un module, plutôt qu'une seule   fonction isolée.  Le mot est aussi très employé pour désigner des services web — _l'API du réseau X, par exemple_ — mais c'est exactement le même principe : une façade documentée, derrière laquelle l'implémentation reste cachée et peut changer.

**Analogie.** Un four à micro-ondes a une interface : les boutons _puissance_, _durée_, _marche_.
Vous n'avez pas besoin de savoir comment fonctionne le magnétron à l'intérieur (l'implémentation)
pour faire chauffer votre plat : connaître l'interface suffit. Un fabricant peut changer
entièrement l'électronique interne d'un nouveau modèle (nouvelle implémentation) sans toucher aux
boutons (même interface) : vous continueriez à vous en servir exactement de la même façon.

Dans ce TP :

* en **partie 1**, le rôle d'utilisateur est privilégié: on ne voit que l'**API** de `horloge` (le tableau ci-dessous), jamais son implémentation ;
* en **partie 2**, c'est le rôle de développeur qui est visé: on **implémente** une extension (le corps des fonctions), en respectant une **interface**;
* la **partie 3** est réservée au test de la robustesse du module.

**Auto-vérification** — sans remonter au texte ci-dessus, associez chaque définition au bon mot
(*interface*, *implémentation*, *API*) :

1. Ensemble des fonctions et de leur documentation qu'un module met à disposition, sans exposer
   le code interne. → ..............?
2. Le code réel, à l'intérieur du corps des fonctions, qui réalise le travail. → ............?
3. Terme le plus souvent utilisé pour désigner l'interface de tout un module ou d'une
   bibliothèque, plutôt que d'une seule fonction isolée. → ...............?


## Partie 1 : Découverte et utilisation d'un module

Dans cette première partie, on joue le rôle du **client (l'utilisateur du module)**. On ne connait pas l'implémentation interne du module `horloge.py`, mais on dispose de sa spécification:

**Spécification de l'API** `horloge`

| Fonction | Signature | Description | Preconditions |
| :--- | :--- | :--- | :--- |
| `en_secondes` | `(h: int, m: int, s: int) -> int` | Convertit une durée (heures, minutes, secondes) en un nombre total de secondes. | `h >= 0`, `0 <= m < 60`, `0 <= s < 60` |
| `en_hms` | `(secondes: int) -> tuple` | Convertit un nombre total de secondes en un triplet `(h, m, s)`. | `secondes >= 0` |
| `formater_duree` | `(secondes: int) -> str` | Renvoie une chaîne au format `"HH:MM:SS"`. | `secondes >= 0` |

### Exploitation du module

Compléter la cellule suivante pour:

1. Importer le module `horloge` sous l'alias `hor`.
2. Calculer la durée totale en secondes d'une tâche d'une durée de 2h 45min et 30s.
3. Afficher cette durée sous le format `HH:MM:SS` grâce à la fonction de l'API.


```python
# À compléter par l'élève
import ...

# 1. Calculer la durée en secondes
# sec = ...

# 2. Afficher la durée formatée
# print(...)
```

### Réflexion sur l'espace de noms

On souhaiterait mener une réflexion sur _l'espace de noms_ en s'intéressant aux questions suivantes (**ne pas répondre tout de suite**):

1. Pourquoi privilégie-t-on `import horloge as hor` plutôt que `from horloge import *` ?
2. Que se passerait-il si le script principal contenait déjà une fonction nommée `en_secondes` ?

#### Démonstration d'un conflit d'espace de noms

>Avant de répondre aux deux questions ci-dessus, exécuter la cellule de code suivante.  
Elle définit *localement*, dans ce notebook, une fonction `en_secondes` qui n'a rien à voir avec celle du module `horloge`, puis importe le module avec `from horloge import *`.


```python
def en_secondes(nombre_de_jours):
    """Fonction locale, sans rapport avec le module horloge : convertit des jours en secondes."""
    return nombre_de_jours * 86400
    
print("Avant l'import :")
print("en_secondes(2) =", en_secondes(2), "(le nombre de secondes dans 2 jours)")

from horloge import *   # déconseillé : voir la suite


print("Après 'from horloge import *")
print("en_secondes(2) =", end=" ")
try:
    print(en_secondes(2))
except Exception as e:
    print("erreur :", e)
```

La fonction locale `en_secondes` définie dans cette cellule a été **remplacée** par celle du module `horloge`.  L'erreur obtenue (`en_secondes() takes exactly 3 positional arguments (1 given)`) provient de la signature `en_secondes(h, m, s)` **du module**, pas de la fonction locale à un seul paramètre. 

On remarque qu'aucun message n'a prévenu ce remplacement au moment de l'import. C'est exactement le risque de `from ... import *`, qui importe tous les noms du module dans l'espace de noms courant et qui peut donc **écraser silencieusement des noms déjà utilisés**. 

Avec `import horloge as hor`, ce risque disparaît: on accède toujours à la fonction du module via `hor.en_secondes`, qui ne peut jamais entrer en
conflit avec une fonction locale nommée `en_secondes`.

**Répondre maintenant aux deux questions ci-dessus, en s'appuyant sur cette observation.**

## Partie 2 : Extension et mise au point d'un module

Il s'agit désormais de se placer dans le rôle de **concepteur / développeur**.

On n'a pas accès au code source de `horloge`, on ne dispose que de son API, comme en partie 1. On ne peut donc pas modifier `horloge`. Il s'agit d'écrire un **nouveau module** `horloge_ext.py`, qui sera une extension de `horloge`. Les fonctions du nouveau module appelleront les fonctions de `horloge` sans avoir besoin de savoir comment elles sont écrites. C'est exactement l'intérêt d'une interface.

### Description du module `horloge_ext.py`

Le nouveau module `horloge_ext.py` commence par `import horloge as hor` et fournit deux nouvelles fonctionnalités :

1. **`difference_durees(t1: tuple[int, int, int], t2: tuple[int, int, int]) -> int`** :
    * prend deux tuples au format `(h, m, s)` représentant deux instants;
    * renvoie l'écart absolu en secondes entre ces deux instants (toujours positif ou nul);
    * utilise la fonction `en_secondes` du module `horloge` (c'est-à-dire `hor.en_secondes`).

2. **`additionner_durees(duree1_sec: int, duree2_sec: int) -> tuple[int, int, int]`** :
    * calcule la somme de deux durées exprimées en secondes et renvoie le résultat sous forme de tuple `(h, m, s)` en réutilisant `hor.en_hms`.

### Exigences de qualité et de mise au point - Interface à compléter
- **Documentation:** chaque fonction doit contenir une docstring décrivant le rôle, **chaque paramètre** et la valeur de retour, sur le modèle des docstrings de `en_secondes`, `en_hms` et `formater_duree` qu'on peut consulter avec `help(hor.en_secondes)` (rôle, puis une ligne par paramètre, puis "renvoie ...").
- **Assertions (`assert`) :** chaque fonction doit valider la conformité de ses arguments d'entrée (type et domaines de valeurs). Les fonctions de `horloge` contrôlent déjà leurs propres arguments, il s'agira de vérifier cette conformité pour les deux fonctions à écrire.
- **Clause** `if __name__ == '__main__'`: ajouter des tests unitaires validant les nouvelles fonctions lors de l'exécution directe du fichier.
- **Table d'interface :** comme pour l'API d'origine (tableau de la partie 1), compléter la table Markdown ci-dessous en spécifiant l'interface des deux nouvelles fonctions, **avant** de les implémenter.

| Fonction | Signature | Description | Préconditions |
| :--- | :--- | :--- | :--- |
| `difference_durees` | | | |
| `additionner_durees` | | | |

### Implémentation des deux fonctions

Compléter la cellule ci-dessous **directement** (docstrings, assertions, calculs, tests). 

Sa première ligne, `%%writefile horloge_ext.py`, demande à Jupyter d'écrire le contenu de la cellule dans le fichier `horloge_ext.py` quand on l'exécute. On peut donc la ré-exécuter autant de fois que nécessaire: elle réécrit simplement le fichier avec la version actuelle de la cellule.


```python
%%writefile horloge_ext.py
"""
Module horloge_ext : extension du module horloge.
"""
import horloge as hor

def difference_durees(t1: tuple[int, int, int], t2: tuple[int, int, int]) -> int:
    """Renvoie l'écart absolu en secondes entre deux tuples (h, m, s)."""
    # Écrire ici une docstring complète (paramètres + retour), puis les
    # assertions de précondition, puis le calcul (avec hor.en_secondes) et le retour.
    pass

def additionner_durees(duree1_sec: int, duree2_sec: int) -> tuple[int, int, int]:
    """Additionne deux durées en secondes et renvoie un tuple (h, m, s)."""
    # Écrire ici une docstring complète (paramètres + retour), puis les
    # assertions de précondition, puis le calcul (avec hor.en_hms) et le retour.
    pass

if __name__ == "__main__":
    # Placer vos assertions de test ici (au moins trois par fonction)
    print("Fin des tests de horloge_ext (aucune assertion n'a échoué).")
```

### Les tests du nouveau module

La commande magique `%run` lance un fichier comme un **script**. La clause `if __name__ == '__main__':` s'exécute donc et les tests unitaires aussi. Exécuter la cellule suivante après avoir complété la zone de tests de la cellule précédente.


```python
%run horloge_ext.py
```

#### ⚠️ À lire avant de continuer : Python ne recharge pas un module modifié, tout seul!

> Le nouveau module `horloge_ext.py` a été écrit sur le disque. Dès qu'on l'importe une première fois, Python en garde **une copie en mémoire**. 
> Si on corrige ensuite le code et ré-exécute la cellule, **un nouvel** `import horloge_ext` **ne relira pas le fichier: Python considère que le module est déjà chargé et réutilise la version qu'il a en cache**.

> C'est un point essentiel de la notion de module en Python, pas un simple détail technique: **chaque fois qu'on modifie** `horloge_ext.py`, **il faut 
> exécuter la cellule suivante pour recharger explicitement le module** avec `importlib.reload`, afin que la suite du TP utilise bien la dernière 
> version. (Le module `horloge`, lui, ne change pas : il n'y a aucune raison de le recharger.)


```python
import importlib
import horloge_ext
importlib.reload(horloge_ext)
print("Module horloge rechargé : difference_durees disponible ?",
      hasattr(horloge_ext, "difference_durees"))
print("Module horloge rechargé : additionner_durees disponible ?",
      hasattr(horloge_ext, "additionner_durees"))
```

### Vérifier le travail avec une référence cachée

Comment savoir si les fonctions écrites sont correctes, sans que l'énoncé ne donne la solution ? 

Le module `verif_horloge` (fourni, sans son code) contient sa **propre implémentation** de `difference_durees` et de `additionner_durees`. Il appelle *les fonctions écrites plus haut* sur de nombreux cas, compare leurs résultats à sa référence.  Puis il affiche un rapport:

* d'abord les résultats;
* ensuite le contrôle des préconditions (`assert`).

Si un ❌ apparaît, corriger la cellule d'écriture de `horloge_ext.py`, exécuter-la, puis la cellule de rechargement, puis la cellule ci-dessous.


```python
import verif_horloge as vh
import horloge_ext as ext

vh.verifier_difference_durees(ext.difference_durees)
vh.verifier_additionner_durees(ext.additionner_durees)
```

## Partie 3 : Test de robustesse & gestion des erreurs

Dans cette section, on vérifie le comportement du module face à des utilisations incorrectes.

#### Détection d'erreurs
Exécuter la cellule suivante. Expliquer quelle assertion a échoué et pourquoi.


```python
import horloge as hor

try:
    # Test avec un nombre de minutes invalide (65 min)
    duree = hor.en_secondes(1, 65, 0)
except AssertionError as e:
    print("Assertion déclenchée:", e)
```

#### Application pratique

Écrire un programme client qui simule un journal de bord de coureur à pied:

1. L'utilisateur enregistre 3 séances de course données en secondes : `3600`, `2750` et `4120`.
2. Utiliser le module `horloge` pour calculer la durée totale d'entraînement de la semaine.
3. Afficher la durée totale au format rédigé : `"X heures, Y minutes et Z secondes"`.


```python
# Code du le journal de bord

```
