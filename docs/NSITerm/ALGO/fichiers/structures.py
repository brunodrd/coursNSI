"""Pile et file du chapitre V (programmation objet)."""


class Pile:
    """Pile non bornée, implémentée avec une liste Python."""

    def __init__(self):
        self._contenu = []

    def est_vide(self):
        return len(self._contenu) == 0

    def empiler(self, x):
        self._contenu.append(x)

    def depiler(self):
        assert not self.est_vide(), "Erreur pile vide"
        return self._contenu.pop()

    def sommet(self):
        assert not self.est_vide(), "Erreur pile vide"
        return self._contenu[-1]


class File:
    """File non bornée, implémentée avec deux piles."""

    def __init__(self):
        self._entree = Pile()
        self._sortie = Pile()

    def est_vide(self):
        return self._entree.est_vide() and self._sortie.est_vide()

    def enfiler(self, x):
        self._entree.empiler(x)

    def defiler(self):
        if self._sortie.est_vide():
            while not self._entree.est_vide():
                self._sortie.empiler(self._entree.depiler())
        assert not self._sortie.est_vide(), "Erreur file vide"
        return self._sortie.depiler()
