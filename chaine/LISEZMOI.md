# Chaîne d'impression

Copie de sauvegarde du dossier personnel de pandoc (`~/.local/share/pandoc/`).
Ce dossier est hors de `docs/` : il n'apparaît pas sur le site.

| Fichier | Rôle |
|---|---|
| `pandoc/` | la copie ; ne pas la modifier à la main |
| `sauvegarder.sh` | poste → dépôt ; lancé par `deploy.sh` |
| `installer.sh` | dépôt → poste ; à lancer sur un poste neuf |
| `versions.txt` | versions des outils lors de la dernière sauvegarde |
| `pdf_chapitre.sh` | PDF élève des cours d'un chapitre, publiés avec un bouton sur le site |

On modifie toujours les fichiers dans `~/.local/share/pandoc/`, jamais ici :
la sauvegarde suivante écraserait la modification.

## Publier les PDF élève d'un chapitre

```bash
bash chaine/pdf_chapitre.sh NSI1/C5            # tous les CxCy.md du dossier
bash chaine/pdf_chapitre.sh NSITerm/SD C6C1    # un seul cours
```

Le script ajoute `pdf: true` à l'en-tête du cours (bouton « Télécharger le cours
en PDF » sous le titre), produit `CxCy.pdf` à côté du `.md` en version élève, et
refuse d'écrire un PDF où subsiste une correction. `pdf: false` dans l'en-tête
exclut un cours. Vérifier avec `mkdocs serve`, puis lancer `deploy.sh`.

## Réinstaller sur un poste neuf

```bash
git clone https://github.com/brunodrd/coursNSI.git monsite
cd monsite
bash chaine/installer.sh
```

## Retrouver une ancienne version d'un fichier

```bash
git log --oneline -- chaine/pandoc/custom/fiche.tex
git show 1a2b3c4:chaine/pandoc/custom/fiche.tex > /tmp/fiche.tex
```

`1a2b3c4` est à remplacer par l'identifiant affiché par `git log`.

## Crédit

Mise en page inspirée des polycopiés « Informatique en MP(2)I » de Marc de Falco.
Code LaTeX et Lua écrit indépendamment.
