#!/usr/bin/env bash
# pdf_chapitre.sh — publie sur le site les PDF élève des cours et TP d'un chapitre
#
# Usage, depuis le dossier monsite :
#     bash chaine/pdf_chapitre.sh NSI1/C5                 tous les cours CxCy.md du dossier
#     bash chaine/pdf_chapitre.sh NSI1/C5 C5C1 C5C3       seulement ces cours
#     bash chaine/pdf_chapitre.sh -t NSI1/C8              les cours et les TP (CxTPy.md)
#     bash chaine/pdf_chapitre.sh NSI1/C8 C8TP1           un seul TP
#     bash chaine/pdf_chapitre.sh -f NSITerm/SD C6C1      force la régénération
#
# Pour chaque cours (fichier docs/<dossier>/CxCy.md) :
#   1. ajoute « pdf: true » dans l'en-tête YAML (le bouton PDF apparaît sur le site) ;
#   2. produit CxCy.pdf à côté du .md, en VERSION ÉLÈVE (CORRECTIONS=non, profil fiche),
#      bandeau « NSI – Première » (docs/NSI1/…) ou « NSI – Terminale » (docs/NSITerm/…) ;
#      les liens relatifs deviennent des adresses du site, les simulateurs un lien,
#      les éditeurs {{ IDE(…) }} le code à compléter (chaine/pdf_site.lua) ;
#   3. contrôle qu'aucune correction ne subsiste ; sinon le PDF n'est pas écrit.
#
# Relançable sans risque : un PDF plus récent que son .md est laissé tel quel
# (sauf -f), et un PDF qui ne vient pas de la chaîne pandoc (Chrome, xdvipdfmx…)
# n'est jamais écrasé.
# Rien n'est publié : vérifier avec « mkdocs serve », puis lancer deploy.sh.
set -euo pipefail

SITE_URL="https://brunodrd.github.io/nsiboisdo/"   # adresse publique, / final compris
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

FORCE=0; TP=0
while :; do
  case "${1:-}" in
    -f) FORCE=1; shift ;;
    -t) TP=1; shift ;;
    -*) echo "❌ Option inconnue : $1" >&2; exit 1 ;;
    *)  break ;;
  esac
done
if [ $# -lt 1 ]; then
  sed -n '4,9p' "$0" | sed 's/^# \{0,1\}//'
  exit 1
fi
[ -f mkdocs.yml ] && [ -d docs ] || { echo "❌ Lancer depuis le dossier monsite" >&2; exit 1; }
for outil in pandoc pdftotext pdfinfo; do
  command -v "$outil" > /dev/null || { echo "❌ Programme absent : $outil" >&2; exit 1; }
done

DOSSIER="docs/${1#docs/}"; DOSSIER="${DOSSIER%/}"; shift
[ -d "$DOSSIER" ] || { echo "❌ Dossier introuvable : $DOSSIER" >&2; exit 1; }
case "$DOSSIER" in
  docs/NSI1/*)    NIVEAU="NSI – Première" ;;
  docs/NSITerm/*) NIVEAU="NSI – Terminale" ;;
  *) echo "❌ $DOSSIER n'est ni dans NSI1 ni dans NSITerm" >&2; exit 1 ;;
esac

# Cours à traiter : ceux donnés, sinon les CxCy.md du dossier (C3C1, C11C2, C6C2b…)
COURS=()
if [ $# -gt 0 ]; then
  for c in "$@"; do COURS+=("${c%.md}"); done
else
  for f in "$DOSSIER"/*.md; do
    b="$(basename "$f" .md)"
    [[ "$b" =~ ^C[0-9]+C[0-9]+[a-z]?$ ]] && COURS+=("$b")
    [ "$TP" -eq 1 ] && [[ "$b" =~ ^C[0-9]+TP[0-9]+[a-z]?$ ]] && COURS+=("$b")
  done
fi
[ ${#COURS[@]} -gt 0 ] || { echo "❌ Aucun cours CxCy.md dans $DOSSIER" >&2; exit 1; }

# Ajoute « pdf: true » à l'en-tête YAML, ou crée l'en-tête (sans rien changer d'autre)
activer_bouton() {
  local md="$1" tmp
  if head -1 "$md" | grep -qx -- '---'; then
    # en-tête présent : on regarde seulement entre les deux lignes « --- »
    if awk 'NR>1 && /^---$/ {exit} NR>1 && /^pdf:[[:space:]]*true[[:space:]]*$/ {f=1} END {exit !f}' "$md"; then
      return 1                                   # déjà actif
    fi
    if awk 'NR>1 && /^---$/ {exit} NR>1 && /^pdf:/ {f=1} END {exit !f}' "$md"; then
      return 1                                   # « pdf: false » : voir plus bas
    fi
    tmp="$(mktemp)"; { echo '---'; echo 'pdf: true'; tail -n +2 "$md"; } > "$tmp"
  else
    tmp="$(mktemp)"; { printf -- '---\npdf: true\n---\n\n'; cat "$md"; } > "$tmp"
  fi
  cat "$tmp" > "$md"; rm -f "$tmp"                 # cat > : garde les droits du fichier
  return 0
}

RACINE="$PWD"
OK=0; ECHECS=0; SAUTES=0
TRAVAIL="$(mktemp -d)"; trap 'rm -rf "$TRAVAIL"' EXIT

for c in "${COURS[@]}"; do
  md="$DOSSIER/$c.md"; pdf="$DOSSIER/$c.pdf"
  echo "▶ $c"
  if [ ! -f "$md" ]; then echo "   ❌ $md introuvable"; ECHECS=$((ECHECS+1)); continue; fi
  case "$c" in *orrige*|*_COR*|*orrection*)
    echo "   ⛔ nom de corrigé : ignoré"; SAUTES=$((SAUTES+1)); continue ;;
  esac

  # Un PDF qui ne vient pas de la chaîne pandoc n'est jamais écrasé
  if [ -f "$pdf" ] && ! pdfinfo "$pdf" 2> /dev/null | grep -q '^Creator:.*LaTeX via pandoc'; then
    echo "   ⛔ $c.pdf existe et n'a pas été produit par la chaîne : laissé tel quel"
    SAUTES=$((SAUTES+1)); continue
  fi

  # « pdf: false » (ou autre valeur) dans l'en-tête : choix de l'auteur, respecté
  if head -1 "$md" | grep -qx -- '---' && \
     awk 'NR>1 && /^---$/ {exit} NR>1 && /^pdf:/ && !/^pdf:[[:space:]]*true[[:space:]]*$/ {f=1} END {exit !f}' "$md"; then
    echo "   ⛔ « pdf: » désactivé dans l'en-tête : ignoré"; SAUTES=$((SAUTES+1)); continue
  fi

  if [ "$FORCE" -eq 0 ] && [ -f "$pdf" ] && [ "$pdf" -nt "$md" ]; then
    activer_bouton "$md" && echo "   ✏️  pdf: true ajouté à l'en-tête"
    echo "   ✅ PDF à jour (-f pour régénérer)"; OK=$((OK+1)); continue
  fi

  grep -E '\{\{|\{%' "$md" | grep -qvE '^\{\{ *IDE' && echo "   ⚠️  macros {{ … }} dans le source : rendu à vérifier dans le PDF"

  essai="$TRAVAIL/$c.pdf"; log="$TRAVAIL/$c.log"
  if ! (cd "$DOSSIER" && CORRECTIONS=non pandoc -d fiche -M niveau="$NIVEAU" \
        -L "$ICI/pdf_site.lua" -M site-url="$SITE_URL" -M site-dossier="${DOSSIER#docs/}" \
        -M site-page="$c" -M site-docs="$RACINE/docs" -V graphics=true "$c.md" -o "$essai") 2> "$log"; then
    echo "   ❌ échec de pandoc :"; sed 's/^/      /' "$log" | tail -15; ECHECS=$((ECHECS+1)); continue
  fi

  # Contrôle 1 : le lecteur mkdocs.lua confirme le mode élève
  if ! grep -q 'version élève, corrections retirées' "$log"; then
    echo "   ❌ mode élève non confirmé par mkdocs.lua : PDF non écrit"; ECHECS=$((ECHECS+1)); continue
  fi
  # Contrôle 2 : aucun titre d'encadré de correction dans le texte du PDF
  # (titres usuels + titres réels des encadrés success du source)
  motifs="$TRAVAIL/$c.motifs"
  printf '%s\n' 'Éléments de correction' 'Corrigé' > "$motifs"
  sed -nE 's/^[[:space:]]*(\?\?\?\+?|!!!)[[:space:]]*success[[:space:]]+"([^"]+)".*/\2/p' "$md" >> "$motifs"
  trouve="$(pdftotext "$essai" - | grep -F -f "$motifs" | head -3 || true)"
  if [ -n "$trouve" ]; then
    echo "   ❌ correction détectée, PDF non écrit :"; echo "$trouve" | sed 's/^/      /'
    ECHECS=$((ECHECS+1)); continue
  fi

  cp "$essai" "$pdf"
  # Bouton activé seulement une fois le PDF en place (jamais de lien vers un PDF absent)
  activer_bouton "$md" && { echo "   ✏️  pdf: true ajouté à l'en-tête"; touch "$pdf"; }
  echo "   ✅ $c.pdf ($(pdfinfo "$pdf" | sed -n 's/^Pages: *//p') p., version élève, « $NIVEAU »)"
  OK=$((OK+1))
done

echo
echo "Bilan : $OK prêt(s), $SAUTES ignoré(s), $ECHECS échec(s)."
[ "$ECHECS" -eq 0 ] || exit 1
echo "Vérifier avec « mkdocs serve », puis publier avec deploy.sh."
