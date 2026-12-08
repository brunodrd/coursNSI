
#!/usr/bin/env bash

# Répertoire d'archivage
ARCHIVES="../monsite_extrabackup"

# Vérifier que le répertoire existe
if [[ ! -d "$ARCHIVES" ]]; then
    echo "Erreur : répertoire d'archives introuvable."
    exit 1
fi

# Recherche des fichiers archivés
find "$ARCHIVES" -type f -name '*.old*' -print0 |
while IFS= read -r -d '' fichier
do
    # Chemin relatif à l'intérieur des archives
    relatif="${fichier#"$ARCHIVES"/}"

    # Destination dans le site
    destination="./$relatif"

    # Ne jamais écraser un fichier existant
    if [[ -e "$destination" ]]; then
        echo "CONFLIT : $destination existe déjà"
        continue
    fi

    # Recréer les répertoires si nécessaire
    mkdir -p -- "$(dirname -- "$destination")"

    # Restaurer le fichier
    mv -- "$fichier" "$destination"

    echo "RESTAURÉ : $relatif"
done
