"""Données d'un trail imaginaire : inscrits et passages aux points de contrôle.

La course compte trois points de contrôle : le premier ravitaillement,
le second ravitaillement et l'arrivée.
"""

NB_POINTS = 3

# (dossard, nom)
inscrits = [
    (12, "Hoarau"),
    (7, "Payet"),
    (31, "Grondin"),
    (4, "Técher"),
    (25, "Boyer"),
    (18, "Fontaine"),
    (9, "Maillot"),
    (40, "Rivière"),
]

# (dossard, minute) : passage du coureur à son point de contrôle suivant,
# en minutes depuis le départ. Les passages sont dans l'ordre du temps.
passages = [
    (7, 52), (4, 55), (31, 58), (25, 61), (12, 63), (18, 70), (9, 74), (40, 81),
    (4, 118), (7, 121), (31, 127), (12, 133), (25, 140), (9, 158), (18, 163),
    (4, 187), (31, 196), (7, 203), (12, 205), (25, 224), (9, 241),
]
