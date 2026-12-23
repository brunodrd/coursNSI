# Chaîne d'impression

Copie de sauvegarde du dossier personnel de pandoc (`~/.local/share/pandoc/`).
Ce dossier est hors de `docs/` : il n'apparaît pas sur le site.

| Fichier | Rôle |
|---|---|
| `pandoc/` | la copie ; ne pas la modifier à la main |
| `sauvegarder.sh` | poste → dépôt ; lancé par `deploy.sh` |
| `installer.sh` | dépôt → poste ; à lancer sur un poste neuf |
| `versions.txt` | versions des outils lors de la dernière sauvegarde |
| `pdf_chapitre.sh` | PDF élève des cours et TP d'un chapitre, publiés avec un bouton sur le site |
| `pdf_site.lua` | filtre de `pdf_chapitre.sh` : liens vers le site, simulateurs, éditeurs Python |
| `livre_exercices.sh` | livre d'exercices de Première (PDF élève), hors du site |

On modifie toujours les fichiers dans `~/.local/share/pandoc/`, jamais ici :
la sauvegarde suivante écraserait la modification.

## Publier les PDF élève d'un chapitre

```bash
bash chaine/pdf_chapitre.sh NSI1/C5            # tous les CxCy.md du dossier
bash chaine/pdf_chapitre.sh NSITerm/SD C6C1    # un seul cours
bash chaine/pdf_chapitre.sh -t NSI1/C5         # les cours et les TP (CxTPy.md)
bash chaine/pdf_chapitre.sh NSI1/C8 C8TP1      # un seul TP
```

Le script ajoute `pdf: true` à l'en-tête du cours (bouton « Télécharger le cours
en PDF » sous le titre), produit `CxCy.pdf` à côté du `.md` en version élève, et
refuse d'écrire un PDF où subsiste une correction. `pdf: false` dans l'en-tête
exclut un cours. Vérifier avec `mkdocs serve`, puis lancer `deploy.sh`.

## Livre d'exercices de Première

```bash
bash chaine/livre_exercices.sh                    # ~/Téléchargements/livre_exercices_NSI1.pdf
bash chaine/livre_exercices.sh --coups-de-pouce   # avec les coups de pouce
```

Le script relit la navigation de `mkdocs.yml` à chaque lancement et prend les
feuilles `CnEk.md` de la section NSI1, dans l'ordre (ni TP, ni activité). Un
chapitre = un chapitre du livre, au numéro du site ; une feuille = une section
(III.2) ; les exercices gardent leur numéro. Version élève imposée : le livre
n'est pas écrit si une correction subsiste. Les feuilles « provisoires »
(chapitre en réécriture) se règlent en tête du script (`PROVISOIRES`).
Couverture : `chaine/livre/couverture_NSI1.pdf`, produite par `couverture_NSI1.tex`
(lualatex, deux passes) : l'illustration `couverture_NSI1_fond.jpg` et, par-dessus,
trois fenêtres en texte vectoriel tirées de captures (Network, `cp2`, `ls -l /usr`).
`--couverture chaine/livre/couverture_NSI1.jpg` reprend l'ancienne image,
`--sans-couverture` la page de titre composée.
Profil pandoc : `defaults/livre.yaml`, `custom/livre.lua`, `custom/livre.tex`.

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
