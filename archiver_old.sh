
#!/usr/bin/env bash

# Répertoire d'archivage
ARCHIVES="../monsite_extrabackup"

# Recherche et déplacement des fichiers .old
find . -type f -name '*.old*' -print0 |
while IFS= read -r -d '' fichier
do
    # Chemin relatif sans le préfixe ./
    relatif="${fichier#./}"

    # Chemin de destination
    destination="$ARCHIVES/$relatif"

    # Vérifier qu'un fichier archivé n'existe pas déjà
    if [[ -e "$destination" ]]; then
        echo "CONFLIT : $destination existe déjà"
        continue
    fi

    # Créer les répertoires nécessaires
    mkdir -p -- "$(dirname -- "$destination")"

    # Déplacer le fichier
    mv -- "$fichier" "$destination"

    echo "ARCHIVÉ : $relatif"
done
