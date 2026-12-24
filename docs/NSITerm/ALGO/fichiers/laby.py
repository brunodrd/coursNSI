"""Labyrinthes sur une grille, pour le TP Labyrinthe (chapitre X).

Une case est un couple (i, j) : i est le numéro de ligne, j le numéro de colonne.
"""


class Labyrinthe:
    """Labyrinthe de p lignes et q colonnes. À sa création, toutes les cases sont fermées."""

    def __init__(self, p, q):
        """p, q : nombre de lignes et nombre de colonnes."""
        self.p = p
        self.q = q
        self.depart = (0, 0)
        self.arrivee = (p - 1, q - 1)
        self._ouvertures = {(i, j): [] for i in range(p) for j in range(q)}

    def cases(self):
        """Renvoie la liste de toutes les cases."""
        return list(self._ouvertures)

    def cases_autour(self, case):
        """case : un couple (i, j). Renvoie les cases qui la touchent, avec ou sans mur."""
        i, j = case
        autour = [(i - 1, j), (i, j + 1), (i + 1, j), (i, j - 1)]
        return [c for c in autour if c in self._ouvertures]

    def ouvrir(self, case1, case2):
        """case1, case2 : deux cases qui se touchent. Abat le mur qui les sépare."""
        assert case2 in self.cases_autour(case1), "ces deux cases ne se touchent pas"
        if case2 not in self._ouvertures[case1]:
            self._ouvertures[case1].append(case2)
            self._ouvertures[case2].append(case1)

    def voisins(self, case):
        """case : un couple (i, j). Renvoie les cases où l'on peut aller sans traverser de mur,
        dans l'ordre : haut, droite, bas, gauche."""
        return [c for c in self.cases_autour(case) if c in self._ouvertures[case]]

    def afficher(self, chemin=[]):
        """chemin : liste de cases (facultative), marquées par un point noir.
        Affiche le labyrinthe ; D est le départ, A l'arrivée."""
        for i in range(self.p):
            haut, milieu = "+", "|"
            for j in range(self.q):
                case = (i, j)
                if (i - 1, j) in self._ouvertures[case]:
                    haut += "   +"
                else:
                    haut += "---+"
                if case == self.depart:
                    marque = "D"
                elif case == self.arrivee:
                    marque = "A"
                elif case in chemin:
                    marque = "●"
                else:
                    marque = " "
                if (i, j + 1) in self._ouvertures[case]:
                    milieu += " " + marque + "  "
                else:
                    milieu += " " + marque + " |"
            print(haut)
            print(milieu)
        print("+" + "---+" * self.q)


def _depuis_dessin(p, q, passages):
    lab = Labyrinthe(p, q)
    for case1, case2 in passages:
        lab.ouvrir(case1, case2)
    return lab


_PASSAGES = [
    ((0, 0), (0, 1)), ((0, 1), (0, 2)), ((0, 1), (1, 1)), ((0, 2), (0, 3)),
    ((0, 3), (0, 4)), ((0, 0), (1, 0)), ((1, 0), (2, 0)), ((2, 0), (3, 0)),
    ((3, 0), (3, 1)), ((3, 1), (2, 1)), ((2, 1), (2, 2)), ((2, 2), (1, 2)),
    ((2, 2), (2, 3)), ((1, 2), (1, 3)), ((2, 3), (3, 3)), ((3, 3), (3, 2)),
    ((3, 3), (3, 4)), ((0, 4), (1, 4)), ((1, 4), (2, 4)),
]


def labyrinthe_exemple():
    """Renvoie le labyrinthe dessiné dans l'énoncé du TP (4 lignes, 5 colonnes)."""
    return _depuis_dessin(4, 5, _PASSAGES)


def labyrinthe_boucles():
    """Renvoie le même labyrinthe, avec deux murs de moins."""
    return _depuis_dessin(4, 5, _PASSAGES + [((1, 1), (2, 1)), ((1, 3), (1, 4))])
