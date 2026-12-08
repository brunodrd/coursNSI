#!/usr/bin/env python3
import sys
import locale
from datetime import datetime
from pathlib import Path

# --- Configuration de la locale pour le français ---
try:
    locale.setlocale(locale.LC_TIME, 'fr_FR.UTF-8')
except locale.Error:
    try:
        locale.setlocale(locale.LC_TIME, 'fr_FR')  # fallback possible
    except locale.Error:
        print("⚠️ Impossible de définir la locale en français (fr_FR).")
        print("   Vérifie que la locale française est installée sur ta machine.")
        print("   Sinon, le mois sera affiché en anglais.")
        # On ne fait pas sys.exit ici : le script peut encore tourner

# --- Vérification des arguments ---
if len(sys.argv) < 2:
    print("Usage : python maj_index.py \"Message de mise à jour\"")
    sys.exit(1)

message = sys.argv[1]
index_path = Path("docs/index.md")

if not index_path.exists():
    print(f"❌ Fichier {index_path} introuvable.")
    sys.exit(1)

# --- Lecture du contenu actuel ---
with index_path.open(encoding="utf-8") as f:
    contenu = f.read()

# --- Format de la date (ex: 7 octobre 2025) ---
aujourdhui = datetime.now().strftime("__%-d %B %Y__")  # Linux / Mac
# Sous Windows, utilisez :
# aujourdhui = datetime.now().strftime("__%#d %B %Y__")

# --- Bloc à insérer ---
bloc = f"""\n---\n{aujourdhui}  \n{message}\n"""

# --- Insertion après la 2e occurrence de '---' ---
first_sep = contenu.find('---', contenu.find('---') + 1)
if first_sep == -1:
    print("⚠️ Impossible de trouver l'endroit où insérer. Vérifie la structure de index.md")
    sys.exit(1)

nouveau_contenu = contenu[:first_sep] + bloc + contenu[first_sep:]

# --- Écriture ---
with index_path.open("w", encoding="utf-8") as f:
    f.write(nouveau_contenu)

print(f"✅ Entrée ajoutée dans {index_path} avec la date en français : {aujourdhui}")
