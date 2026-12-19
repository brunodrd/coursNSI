#!/usr/bin/env bash
# sauvegarder.sh — copie la chaîne d'impression (dossier personnel de pandoc)
# dans chaine/pandoc/, pour qu'elle parte avec les sources au prochain push.
# Appelé par deploy.sh ; peut aussi se lancer seul :  bash chaine/sauvegarder.sh
set -euo pipefail

ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE="${XDG_DATA_HOME:-$HOME/.local/share}/pandoc"
COPIE="$ICI/pandoc"

# Garde-fou : sur un poste neuf, le dossier de pandoc est vide. Sans ce test,
# la sauvegarde serait remplacée par... rien.
for f in custom/mkdocs.lua custom/fiche.lua custom/fiche.tex defaults/fiche.yaml; do
  if [ ! -s "$SOURCE/$f" ]; then
    echo "❌ Sauvegarde annulée : $SOURCE/$f est absent ou vide." >&2
    echo "   Sur un poste neuf, lancer d'abord : bash chaine/installer.sh" >&2
    exit 1
  fi
done

mkdir -p "$COPIE"
rsync -a --delete --exclude='*~' --exclude='*.bak' --exclude='*.old' "$SOURCE/" "$COPIE/"

# Versions des outils : utiles si un document ne compile plus ailleurs
{
  pandoc --version | head -n 1
  lualatex --version | head -n 1
  rsvg-convert --version 2>/dev/null || echo "rsvg-convert : absent"
} > "$ICI/versions.txt"

echo "💾 Chaîne d'impression sauvegardée : $(find "$COPIE" -type f | wc -l) fichiers dans chaine/pandoc/"

# Le .gitignore du dépôt écarte certains noms (*corrige*, *.old…) : le signaler
IGNORES="$(cd "$ICI" && find pandoc -type f -print0 | git check-ignore -z --stdin 2>/dev/null | tr '\0' '\n' || true)"
if [ -n "$IGNORES" ]; then
  echo "⚠️ Ces fichiers ne partiront pas sur GitHub, à cause du .gitignore :"
  echo "$IGNORES"
fi
