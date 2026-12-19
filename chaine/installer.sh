#!/usr/bin/env bash
# installer.sh — remet la chaîne d'impression en place sur un poste
# Usage, depuis le dossier monsite :  bash chaine/installer.sh
set -euo pipefail

ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COPIE="$ICI/pandoc"
CIBLE="${XDG_DATA_HOME:-$HOME/.local/share}/pandoc"

if [ ! -s "$COPIE/custom/mkdocs.lua" ]; then
  echo "❌ Aucune sauvegarde trouvée dans $COPIE" >&2
  exit 1
fi

# Ce qui est déjà en place est mis de côté, jamais effacé
if [ -d "$CIBLE" ] && [ -n "$(ls -A "$CIBLE")" ]; then
  ANCIEN="$CIBLE.avant-$(date +%Y%m%d-%H%M%S)"
  mv "$CIBLE" "$ANCIEN"
  echo "📦 Ancienne version mise de côté : $ANCIEN"
fi
mkdir -p "$CIBLE"
cp -R "$COPIE/." "$CIBLE/"
echo "✅ Chaîne installée dans $CIBLE"

# --- Contrôle du poste ---
MANQUE=0
for outil in pandoc lualatex rsvg-convert; do
  command -v "$outil" > /dev/null || { echo "⚠️  Programme absent : $outil"; MANQUE=1; }
done
for police in "Gentium Basic" "Noto Color Emoji" "DejaVu Sans Mono"; do
  [ -n "$(fc-list "$police")" ] || { echo "⚠️  Police absente : $police"; MANQUE=1; }
done
[ -n "$(fc-list "Source Code Pro")" ] || \
  echo "ℹ️  Police Source Code Pro absente : DejaVu Sans Mono la remplacera dans le code."

if [ "$MANQUE" -eq 1 ]; then
  echo
  echo "Sous Ubuntu ou Debian, pour installer ce qui manque :"
  echo "  sudo apt install pandoc rsync librsvg2-bin lmodern texlive-luatex \\"
  echo "    texlive-latex-extra texlive-fonts-recommended texlive-lang-french \\"
  echo "    fonts-sil-gentium-basic fonts-noto-color-emoji fonts-dejavu"
  echo "Puis relancer : bash chaine/installer.sh"
  exit 1
fi

# --- Essai réel ---
ESSAI="$(mktemp -d)"
printf '# Essai\n\n## 1. Section\n\n!!! question "À faire"\n    Un encadré.\n\n```python\nprint("ok")\n```\n' > "$ESSAI/essai.md"
for profil in fiche fiche-nb; do
  if (cd "$ESSAI" && pandoc -d "$profil" essai.md -o "$profil.pdf" 2> "$profil.log"); then
    echo "✅ Profil $profil : compilation réussie"
  else
    echo "❌ Profil $profil : échec, voir $ESSAI/$profil.log"; exit 1
  fi
done
rm -rf "$ESSAI"
