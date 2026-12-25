"""Arbres binaires du chapitre XI. Un arbre vide est représenté par None."""


class Noeud:
    """Un nœud : une valeur, un sous-arbre gauche et un sous-arbre droit."""

    def __init__(self, valeur, gauche=None, droit=None):
        self.valeur = valeur
        self.gauche = gauche
        self.droit = droit


def afficher(a, niveau=0):
    """a : arbre binaire (Noeud, ou None s'il est vide).
    niveau : décalage de l'affichage, laissé à 0 par l'utilisateur.
    Affiche l'arbre couché : la racine à gauche, le sous-arbre droit en haut."""
    if a is not None:
        afficher(a.droit, niveau + 1)
        print("    " * niveau + str(a.valeur))
        afficher(a.gauche, niveau + 1)
