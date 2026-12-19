#!/usr/bin/env bash

set -e  # stoppe le script en cas d'erreur

MSG=${1:-"Mise à jour automatique"}  # message de commit par défaut si aucun n'est fourni

echo "🏗  Construction du site..."
mkdocs build -c --no-directory-urls

echo "📂 Synchronisation des fichiers vers nsiboisdo/..."
rsync -a --checksum site/ nsiboisdo/

echo "📡 Commit & push du site (dépôt nsiboisdo)..."
cd nsiboisdo
git add .
git commit -m "$MSG" || echo "⚠️ Aucun changement à valider."
git push --set-upstream origin main
cd ..

echo "💾 Sauvegarde de la chaîne d'impression..."
bash chaine/sauvegarder.sh || echo "⚠️ Chaîne non sauvegardée : voir le message ci-dessus."

echo "📝 Commit & push des sources (dépôt coursNSI)..."
git add -A
git commit -m "$MSG" || echo "⚠️ Aucune modification des sources."
git push origin main

echo "✅ Déploiement terminé !"
