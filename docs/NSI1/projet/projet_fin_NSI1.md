Puissance 4
===========

<p><a href="https://commons.wikimedia.org/wiki/File:Puissance4_01.svg#/media/Fichier:Puissance4_01.svg"><img src="https://upload.wikimedia.org/wikipedia/commons/d/dc/Puissance4_01.svg" alt="Puissance4 01.svg" height="480" width="554"></a><br>Par User <a href="https://fr.wikipedia.org/wiki/UTilisateur:Fran%C3%A7ois_Haffner" class="extiw" title="fr:UTilisateur:François Haffner">François Haffner</a> on <a class="external text" href="https://fr.wikipedia.org">fr.wikipedia</a>, Domaine public, <a href="https://commons.wikimedia.org/w/index.php?curid=497215">Lien</a></p>

Présentation
------------

Puissance 4 (appelé aussi parfois 4 en ligne) est un jeu de stratégie combinatoire abstrait, commercialisé pour la première fois en 1974 par la Milton Bradley Company, plus connue sous le nom de MB et détenue depuis 1984 par la société Hasbro. [Voir la page Wikipedia associée](https://fr.wikipedia.org/wiki/Puissance_4).

Règles du jeu
-------------

Le but du jeu est d'aligner une suite de 4 pions de même couleur sur une grille comptant 6 rangées et 7 colonnes.  

Chaque joueur dispose de 21 pions d'une couleur (par convention, en général jaune ou rouge). Tour à tour, les deux joueurs placent un pion dans la colonne de leur choix, le pion coulisse alors jusqu'à la position la plus basse possible dans ladite colonne à la suite de quoi c'est à l'adversaire de jouer.  

Le vainqueur est le joueur qui réalise le premier un alignement (horizontal, vertical ou diagonal) consécutif d'au moins quatre pions de sa couleur.  

Si, alors que toutes les cases de la grille de jeu sont remplies, aucun des deux joueurs n'a réalisé un tel alignement, la partie est déclarée nulle.

Travail à réaliser
-----------------

Il s'agit de programmer un jeu de puissance 4 __en ligne de commande__.

La grille est modélisée, par un tableau de tableaux de taille 6 X 7. On choisit le codage (_totalement arbitraire_) suivant:

* 0 : case vide;
* 1 : pion rouge;
* 2 : pion jaune;

Ainsi, la grille de présentation ci-dessus, est modélisée par:

```python
grille = [[0, 0, 0, 0, 0, 0, 0], 
          [0, 0, 0, 0, 0, 0, 0],
          [0, 0, 2, 0, 0, 0, 0],
          [0, 0, 1, 2, 1, 0, 0],
          [0, 2, 1, 1, 2, 0, 0],
          [1, 2, 2, 2, 1, 1, 0]
          ]
```

C'est un projet complexe que l'on peut décomposer en différentes parties correspondant à des fonctions Python réalisant chacune une action. 
Une spécification, peu détaillée, de ces fonctions est fournie ci-dessous. 

* `grille_init()`: fontion qui renvoie un tableau de 6 lignes et 7 colonnes remplies de zéros ;
* `affiche_grille(tab)`: fonction qui affiche la grille du jeu dans la console de la façon la plus esthétique possible;
* `colonne_libre(tab, colonne)`: fonction qui renvoie un booléen indiquant s'il est possible de mettre un jeton dans la colonne (indique si la colonne n'est pas pleine);
* `place_jeton(tab, colonne, joueur)`: fonction qui place un jeton du joueur (1 ou 2) dans la colonne. Elle renvoie rien, la grille modifiée en place;
* `horizontale(tab, joueur)`: fonction qui renvoie `True` si le joueur a au moins 4 jetons alignés dans une ligne;
* `verticale(tab, joueur)`: fonction qui renvoie `True` si le joueur a au moins 4 jetons alignés dans une colonne;
* `diagonale(tab, joueur)` : fonction qui renvoie `True` si le joueur a au moins 4 jetons alignés dans une diagonale;
* `gagne(tab, joueur)`: fonction qui renvoie `True` si le joueur a gagné;
* `tour_joueur(tab, joueur)`: fonction qui permet au joueur de placer un jeton dans la colonne choisie. Elle indique si la colonne est pleine et permet alors au joueur de choisir une autre colonne;
*  `egalite(tab)` : fonction qui renvoie `True`s'il y a égalité et `False` sinon;
*  `jouer(tab)` : fonction qui permet aux deux joueurs de jouer chacun leur tour. Elle vérifie que les joueurs n'ont pas gagné à la fin de leur tour. Si l'un des deux à gagné ou s'il y a égalité, elle donne le résultat;
