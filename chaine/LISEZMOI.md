# Chaîne d'impression

Copie de sauvegarde du dossier personnel de pandoc (`~/.local/share/pandoc/`).
Ce dossier est hors de `docs/` : il n'apparaît pas sur le site.

| Fichier | Rôle |
|---|---|
| `pandoc/` | la copie ; ne pas la modifier à la main |
| `sauvegarder.sh` | poste → dépôt ; lancé par `deploy.sh` |
| `installer.sh` | dépôt → poste ; à lancer sur un poste neuf |
| `versions.txt` | versions des outils lors de la dernière sauvegarde |

On modifie toujours les fichiers dans `~/.local/share/pandoc/`, jamais ici :
la sauvegarde suivante écraserait la modification.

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
