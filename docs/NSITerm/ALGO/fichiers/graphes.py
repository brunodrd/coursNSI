"""Deux classes pour les graphes, implémentées avec un dictionnaire de listes d'adjacence."""


class Graphe:
    """Graphe non orienté."""

    def __init__(self, sommets):
        """sommets : liste des sommets du graphe (nombres ou chaînes de caractères)."""
        self._adjacence = {s: [] for s in sommets}

    def ajouter_arete(self, s1, s2):
        """s1, s2 : deux sommets du graphe. Ajoute l'arête qui les relie."""
        assert s1 in self._adjacence and s2 in self._adjacence, "sommet inconnu"
        if s2 not in self._adjacence[s1]:
            self._adjacence[s1].append(s2)
            self._adjacence[s2].append(s1)

    def sommets(self):
        """Renvoie la liste des sommets."""
        return list(self._adjacence)

    def voisins(self, s):
        """s : un sommet. Renvoie la liste de ses voisins."""
        return self._adjacence[s]


class GrapheOriente:
    """Graphe orienté."""

    def __init__(self, sommets):
        """sommets : liste des sommets du graphe (nombres ou chaînes de caractères)."""
        self._adjacence = {s: [] for s in sommets}

    def ajouter_arc(self, s1, s2):
        """s1, s2 : deux sommets du graphe. Ajoute l'arc qui va de s1 à s2."""
        assert s1 in self._adjacence and s2 in self._adjacence, "sommet inconnu"
        if s2 not in self._adjacence[s1]:
            self._adjacence[s1].append(s2)

    def sommets(self):
        """Renvoie la liste des sommets."""
        return list(self._adjacence)

    def voisins(self, s):
        """s : un sommet. Renvoie la liste de ses successeurs."""
        return self._adjacence[s]
