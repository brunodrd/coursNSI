"""Extrait du réseau Alternéo autour de Bois d'Olives (Saint-Pierre).

D'après les guides horaires des lignes 3, 13 et 13a (novembre 2025) et 4 (mars 2026) :
les lignes ont pu changer depuis.
Chaque liste donne les arrêts dans l'ordre où le bus les dessert.
"""

# Portions de lignes desservies dans les deux sens.
LIGNES = {
    "3": ["Église Ravine des Cabris", "Maison Familiale et Rurale", "Ligne Cambrai",
          "Rue de l'Église", "Cimetière Ravine des Cabris", "École Isnelle Amelin",
          "Rue du Gal de Gaulle", "Ch. Clain", "Imp. Oliva", "Ch. Dambreville",
          "Lycée Bois d'Olives", "ZAC N°2", "ZAC N°1", "Av. Laurent Verges",
          "Palma", "Badamier", "Ch. Emmanuel Hoareau", "Bordier"],
    "4": ["Église Ravine des Cabris", "Mamosa", "Manguiers", "Bougainvilliers", "Agglos",
          "Ch. Bœuf", "Ligne d'Equerre", "Toby les Hauts", "Assises", "Menuiserie",
          "SABRAP Bois d'Olives", "Poivriers", "Bancoule", "Allée des Bois Noirs",
          "Pharmacie Bois d'Olives", "École Bois d'Olives", "Foyer Albert Barbot",
          "Palma", "Badamier", "Ch. Emmanuel Hoareau", "Bordier"],
    "13a": ["Église Ravine des Cabris", "Mamosa", "Manguiers", "Bougainvilliers", "Agglos",
            "Ch. Bœuf", "Lycée Bois d'Olives", "ZAC N°2", "ZAC N°1", "Av. Laurent Verges",
            "Foyer Albert Barbot", "École Bois d'Olives", "Pharmacie Bois d'Olives",
            "Imp. Gobrian", "72 Chemin Trois Mares", "Ferme Solaire"],
}

# Ligne 13 : elle ne suit pas les mêmes rues dans les deux sens.
LIGNE_13_DESCENTE = ["Ch. Bœuf", "Ligne d'Equerre", "Toby les Hauts", "Ch. Vinh San",
                     "Ch. Paul Dussac", "Ch. Francis Rivière", "Ch. Calogine",
                     "Pharmacie Bois d'Olives"]
LIGNE_13_MONTEE = ["Pharmacie Bois d'Olives", "École Bois d'Olives", "55 Ch. Toby les Hauts",
                   "94 Ch. Toby les Hauts", "116 Ch. Toby les Hauts",
                   "Ligne d'Equerre", "Ch. Bœuf"]
