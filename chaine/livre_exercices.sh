#!/usr/bin/env bash
# livre_exercices.sh — assemble les feuilles d'exercices d'un niveau en un livre PDF
#
# Usage, depuis le dossier monsite :
#     bash chaine/livre_exercices.sh                     livre de Première (NSI1)
#     bash chaine/livre_exercices.sh --coups-de-pouce    idem, coups de pouce imprimés
#     bash chaine/livre_exercices.sh -o ~/livre.pdf      autre fichier de sortie
#     bash chaine/livre_exercices.sh --couverture img.jpg   autre image de couverture
#
# Couverture : chaine/livre/couverture_NSI1.pdf (image + textes vectoriels, source .tex),
# à défaut couverture_NSI1.jpg ou .png, en pleine page sans déformation ; sinon une
# page de titre composée. --sans-couverture l'ignore ; l'ancienne couverture image :
#     --couverture chaine/livre/couverture_NSI1.jpg
#
# Feuilles retenues : les fichiers CnEk.md (C3E2, C3E3a…) cités dans la section
# NSI1 de la navigation de mkdocs.yml, dans l'ordre de la navigation. Ni TP, ni
# activité, ni cours. Le script relit la navigation à chaque lancement : une
# feuille ajoutée, retirée ou réécrite est prise en compte au lancement suivant.
#
# VERSION ÉLÈVE UNIQUEMENT : CORRECTIONS=non est imposé, et le livre n'est écrit
# que si mkdocs.lua confirme le mode élève pour chaque feuille et si aucun titre
# d'encadré de correction ne se retrouve dans le texte du PDF.
# Sortie par défaut : ~/Téléchargements/livre_exercices_NSI1.pdf (rien dans docs/).
set -euo pipefail

# Feuilles marquées « provisoire » dans le livre (chapitres en cours de réécriture).
# Vider la liste quand le chapitre VI aura été réécrit.
PROVISOIRES="C6E2"

SECTION="NSI1"
NIVEAU="NSI – Première"
CDP=non
SORTIE=""
COUVERTURE=""; SANS_COUV=0
while [ $# -gt 0 ]; do
  case "$1" in
    --coups-de-pouce) CDP=oui ;;
    --couverture) COUVERTURE="${2:?--couverture demande une image}"; shift ;;
    --sans-couverture) SANS_COUV=1 ;;
    -o) SORTIE="${2:?-o demande un nom de fichier}"; shift ;;
    -h|--help) sed -n '4,8p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "❌ Option inconnue : $1" >&2; exit 1 ;;
  esac
  shift
done

[ -f mkdocs.yml ] && [ -d docs ] || { echo "❌ Lancer depuis le dossier monsite" >&2; exit 1; }
for outil in pandoc lualatex pdftotext pdfinfo; do
  command -v "$outil" > /dev/null || { echo "❌ Programme absent : $outil" >&2; exit 1; }
done
DONNEES="${XDG_DATA_HOME:-$HOME/.local/share}/pandoc"
for f in defaults/livre.yaml custom/livre.lua custom/livre.tex custom/mkdocs.lua; do
  [ -s "$DONNEES/$f" ] || { echo "❌ $DONNEES/$f absent : lancer bash chaine/installer.sh" >&2; exit 1; }
done

if [ -z "$SORTIE" ]; then
  TELE="$(xdg-user-dir DOWNLOAD 2> /dev/null || true)"
  [ -n "$TELE" ] && [ "$TELE" != "$HOME" ] || TELE="$HOME/Téléchargements"
  SORTIE="$TELE/livre_exercices_${SECTION}.pdf"
fi
mkdir -p "$(dirname "$SORTIE")"

RACINE="$(pwd)"
TRAVAIL="$(mktemp -d)"; trap 'rm -rf "$TRAVAIL"' EXIT
PLAN="$TRAVAIL/plan.tsv"; : > "$PLAN"

# --- 1. Lecture de la navigation : chapitre (romain) et feuilles CnEk ---------
# Une ligne par feuille : n° de chapitre <TAB> titre du chapitre <TAB> chemin
awk -v section="$SECTION" '
  function romain(s,   v, i, c, n, p) {
    v["I"]=1; v["V"]=5; v["X"]=10; v["L"]=50; n=0; p=0
    for (i = length(s); i >= 1; i--) { c = v[substr(s, i, 1)]; if (c < p) n -= c; else { n += c; p = c } }
    return n
  }
  $0 ~ "^    - \"" section "\":[[:space:]]*$" { dans = 1; next }
  dans && /^    - / { dans = 0 }
  !dans { next }
  /^        - "Chap\./ {
    t = $0; sub(/^        - "Chap\.[[:space:]]*/, "", t); sub(/":[[:space:]]*$/, "", t)
    r = t; sub(/[^IVXL].*$/, "", r); num = romain(r)
    sub(/^[IVXL]+[[:space:]]*:?[[:space:]]*/, "", t); titre = t; next
  }
  /^[[:space:]]+- ".*":[[:space:]]*[^[:space:]]+\.md/ && num {
    p = $0; sub(/^.*":[[:space:]]*/, "", p); sub(/[[:space:]].*$/, "", p)
    b = p; sub(/^.*\//, "", b); sub(/\.md$/, "", b)
    if (b ~ /^C[0-9]+E[0-9]+[a-z]?$/) printf "%d\t%s\t%s\n", num, titre, p
  }
' mkdocs.yml > "$TRAVAIL/nav.tsv"

[ -s "$TRAVAIL/nav.tsv" ] || { echo "❌ Aucune feuille CnEk dans la section $SECTION de la navigation" >&2; exit 1; }

# --- 2. Chaque feuille, lue par mkdocs.lua en version élève -------------------
MOTIFS="$TRAVAIL/motifs"
printf '%s\n' 'Éléments de correction' 'Réponse attendue' 'Corrigé' 'CORRIGÉ' > "$MOTIFS"
[ "$CDP" = oui ] || echo 'Coup de pouce' >> "$MOTIFS"
k=0; ECHECS=0; CHAP=""
while IFS=$'\t' read -r num titre chemin; do
  md="docs/$chemin"; nom="$(basename "$chemin" .md)"; dossier="$RACINE/$(dirname "$md")"
  [ "$num" = "$CHAP" ] || { CHAP="$num"; echo "Chapitre $num – $titre"; }
  case "$nom" in *orrige*|*_COR*|*orrection*)
    echo "   ⛔ $nom : nom de corrigé, ignoré"; continue ;;
  esac
  [ -f "$md" ] || { echo "   ❌ $md introuvable"; ECHECS=$((ECHECS+1)); continue; }
  k=$((k+1)); json="$TRAVAIL/$(printf '%02d' $k)-$nom.json"; log="$json.log"
  if ! (cd "$dossier" && CORRECTIONS=non COUPS_DE_POUCE=$CDP \
        pandoc -f mkdocs.lua -t json "$nom.md" -o "$json") 2> "$log"; then
    echo "   ❌ $nom : échec de pandoc"; sed 's/^/      /' "$log" | tail -5; ECHECS=$((ECHECS+1)); continue
  fi
  if ! grep -q 'version élève, corrections retirées' "$log" || grep -q 'CORRIGÉ' "$log"; then
    echo "   ❌ $nom : mode élève non confirmé par mkdocs.lua"; ECHECS=$((ECHECS+1)); continue
  fi
  # titres réels des encadrés success du source : ils ne doivent pas apparaître dans le PDF
  sed -nE 's/^[[:space:]]*(\?\?\?\+?|!!!)[[:space:]]*success[[:space:]]+"([^"]+)".*/\2/p' "$md" >> "$MOTIFS"
  prov=0; for p in $PROVISOIRES; do [ "$p" = "$nom" ] && prov=1; done
  cdp="$(sed -nE 's/^mkdocs\.lua : ([0-9]+) coup.*/\1/p' "$log")"
  echo "   ✓ $nom${cdp:+ ($cdp coup(s) de pouce retiré(s))}$([ $prov = 1 ] && echo ' [provisoire]')"
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$num" "$titre" "$nom" "$dossier" "$json" "$prov" >> "$PLAN"
done < "$TRAVAIL/nav.tsv"

[ "$ECHECS" -eq 0 ] || { echo "❌ $ECHECS feuille(s) en échec : livre non écrit" >&2; exit 1; }

# --- 3. Assemblage ------------------------------------------------------------
mois=$(date +%-m); an=$(date +%Y)
if [ "$mois" -ge 8 ]; then ANNEE="$an-$((an+1))"; else ANNEE="$((an-1))-$an"; fi
VERSION="$(date +%d/%m/%Y)"
if git rev-parse --git-dir > /dev/null 2>&1; then
  VERSION="$VERSION · $(git rev-parse --abbrev-ref HEAD) $(git rev-parse --short HEAD)"
  [ -z "$(git status --porcelain -- "docs/$SECTION")" ] || VERSION="$VERSION (modifié)"
fi

COUV_OPT=()
if [ "$SANS_COUV" -eq 0 ]; then
  if [ -z "$COUVERTURE" ]; then
    for c in chaine/livre/couverture_${SECTION}.{pdf,jpg,png}; do
      [ -f "$c" ] && { COUVERTURE="$c"; break; }
    done
  fi
  if [ -n "$COUVERTURE" ]; then
    [ -f "$COUVERTURE" ] || { echo "❌ Couverture introuvable : $COUVERTURE" >&2; exit 1; }
    ext="${COUVERTURE##*.}"; ext="${ext,,}"
    case "$ext" in jpg|jpeg|png|pdf) ;; *) echo "❌ Couverture : jpg, png ou pdf" >&2; exit 1 ;; esac
    cp "$COUVERTURE" "$TRAVAIL/couverture.$ext"      # nom sans espace ni accent pour LaTeX
    COUV_OPT=(-M livre-couverture="$TRAVAIL/couverture.$ext")
    echo "Couverture : $COUVERTURE"
  fi
fi

: > "$TRAVAIL/vide.md"
essai="$TRAVAIL/livre.pdf"
echo "Assemblage de $k feuille(s)…"
if ! CORRECTIONS=non pandoc -d livre "$TRAVAIL/vide.md" \
      -M livre-plan="$PLAN" -M livre-niveau="$NIVEAU" -M livre-annee="Année $ANNEE" \
      -M livre-version="$VERSION" "${COUV_OPT[@]}" -o "$essai" 2> "$TRAVAIL/livre.log"; then
  echo "❌ échec de l'assemblage :"; grep -v '^\[WARNING\] Missing character' "$TRAVAIL/livre.log" | tail -20
  exit 1
fi

# --- 4. Contrôle : aucune correction dans le texte du PDF ---------------------
trouve="$(pdftotext "$essai" - | grep -n -F -f "$MOTIFS" | head -5 || true)"
if [ -n "$trouve" ]; then
  echo "❌ correction (ou coup de pouce) détectée dans le PDF, livre non écrit :"
  echo "$trouve" | sed 's/^/   /'; exit 1
fi

cp "$essai" "$SORTIE"
echo "✅ $SORTIE ($(pdfinfo "$SORTIE" | sed -n 's/^Pages: *//p') p., $k feuilles, version élève, $VERSION)"
