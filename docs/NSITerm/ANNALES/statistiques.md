# Analyse statistique des annales du baccalauréat NSI

*Étude thématique des épreuves écrites — Sessions 2021 à 2026*

## Introduction

L'analyse des annales du baccalauréat de spécialité Numérique et
Sciences Informatiques (NSI) permet d'étudier la représentation
des différentes parties du programme dans les épreuves écrites.

Cette étude porte sur **77 sujets et 281 exercices**, répartis
sur les sessions 2021 à 2026. Les exercices ont été classés selon
un référentiel de **30 thèmes**, en distinguant les notions
dominantes des notions associées.

Trois aspects sont examinés :

- la fréquence d'apparition des thèmes ;
- leur évolution au cours des sessions ;
- les associations de notions au sein des exercices.

## 1. Corpus et méthode

### Période étudiée

Les comparaisons statistiques portent principalement sur les
sessions **2023 à 2026**, représentant **52 sujets et 156 exercices**.

Les sessions 2021 et 2022 présentent deux particularités :

- les sujets comportaient cinq exercices, contre trois à partir de 2023 ;
- certains contenus du programme étaient exclus de l'évaluation écrite.

Ces exclusions concernaient notamment les graphes, leurs algorithmes,
la programmation dynamique, la recherche textuelle et la sécurisation
des communications.

Les données de 2021 et 2022 sont conservées dans le corpus historique,
mais ne sont pas intégrées aux principales comparaisons statistiques.

### Classification des exercices

Chaque exercice peut mobiliser plusieurs thèmes du programme.

Deux statuts sont distingués :

- **Dominant** : le thème constitue un objet central de l'exercice.
- **Associé** : le thème intervient dans la résolution de l'exercice
  sans en constituer nécessairement l'objet principal.

Un même exercice peut comporter plusieurs thèmes dominants et
plusieurs thèmes associés.

La classification a été réalisée avec l'assistance d'un modèle
de langage (LLM). Elle repose sur une interprétation du contenu
des exercices et comporte donc une part d'incertitude.

## 2. Fréquence des thèmes dominants

La figure suivante présente, pour chaque session de 2023 à 2026,
la proportion de sujets dans lesquels un thème apparaît comme
dominant dans au moins un exercice.

![Présence annuelle des thèmes dominants](img/presence_themes_2023_2026.svg)

Une valeur de 75 % signifie qu'un thème apparaît comme dominant
dans trois sujets sur quatre pour l'année considérée.

### Principaux résultats

Les **requêtes SQL (E02)** apparaissent comme thème dominant
dans l'ensemble des 52 sujets étudiés.

La **programmation orientée objet (D02)** occupe également
une place importante, avec une présence variable selon les années.

Le **routage (F04)** présente des variations plus marquées :
sa fréquence de présence dominante passe notamment de 75 % en 2023
à 33,3 % en 2025, puis retrouve 75 % en 2026.

Ces résultats mettent en évidence des différences de représentation
entre les thèmes, sans permettre de déduire une périodicité
dans leur apparition.

## 3. Thèmes dominants et thèmes associés

La seule étude des thèmes dominants ne rend pas compte de
l'ensemble des connaissances mobilisées dans les exercices.

La figure suivante prend également en considération les thèmes
associés.

![Présence des thèmes dominants et associés](img/dominants_associes_2023_2026.svg)

Pour chaque thème, la partie bleue représente la proportion
de sujets dans lesquels il apparaît comme dominant.

La partie orange correspond aux sujets supplémentaires dans
lesquels il apparaît uniquement comme associé.

La longueur totale représente ainsi la proportion de sujets
dans lesquels le thème intervient, quel que soit son statut.

### Interprétation

Certains thèmes présentent un écart important entre leur
fréquence dominante et leur fréquence totale.

C'est notamment le cas :

- de la **complexité des algorithmes (C09)** ;
- de la **spécification, des tests et de la mise au point (D04)** ;
- des **tableaux, p-uplets et dictionnaires (A03)** ;
- de la **programmation impérative et des fonctions (D01)**.

Ces résultats montrent que certaines connaissances jouent
un rôle transversal : elles sont fréquemment nécessaires
à la résolution d'exercices portant principalement sur
d'autres notions du programme.

## 4. Associations entre les thèmes

L'analyse des exercices permet également d'identifier
les thèmes qui apparaissent fréquemment ensemble.

Les associations les plus marquées comprennent :

| Thèmes associés | Exercices communs |
|---|---:|
| Modèle relationnel et SQL (E01–E02) | 47 |
| Arbres et algorithmes sur les arbres (B02–C04) | 21 |
| Graphes et algorithmes sur les graphes (B03–C05) | 19 |
| Réseaux et routage (F03–F04) | 21 |

Ces effectifs concernent les **156 exercices de 2023 à 2026**
et prennent en compte les thèmes dominants comme associés.

Les associations ont également été étudiées au moyen
de l'indice de Jaccard, qui mesure la proportion d'exercices
communs à deux thèmes parmi les exercices où apparaît
au moins l'un des deux.

Par exemple, l'association E01–E02 présente un indice
de Jaccard de **0,904**, traduisant une cooccurrence
particulièrement forte dans le corpus étudié.

Ces rapprochements sont cohérents avec les relations
entre certaines notions du programme. Ils peuvent également
être influencés par les choix effectués lors de la classification.

## 5. Discussion

Plusieurs observations se dégagent de cette étude.

La représentation des thèmes dans les épreuves est inégale.
Certains occupent régulièrement une place centrale, tandis
que d'autres apparaissent principalement en complément.

La distinction entre thèmes dominants et associés est donc
essentielle pour apprécier la place réelle d'une notion
dans les exercices.

L'analyse des associations souligne également le caractère
transversal de nombreuses compétences de NSI : la résolution
d'un exercice peut nécessiter la mobilisation simultanée
de plusieurs parties du programme.

Ces observations présentent un intérêt pour l'organisation
des révisions et la sélection d'exercices d'entraînement.
Elles ne justifient cependant aucune exclusion de thèmes
du programme.

Le [catalogue interactif](catalogue.md) permet de retrouver
les exercices correspondant aux différents thèmes étudiés.

## 6. Limites de l'étude

Les résultats doivent être interprétés en tenant compte
de plusieurs limites :

- Le corpus est limité aux sujets collectés entre 2021 et 2026.
- La classification assistée par LLM comporte une part
  d'interprétation.
- La présence d'un thème ne renseigne pas sur le nombre
  de questions ou de points qui lui sont consacrés.
- Les associations statistiques ne démontrent pas
  de relation causale entre les thèmes.
- Les fréquences historiques ne permettent pas de prévoir
  de manière fiable le contenu des sessions futures.

Cette étude constitue ainsi une **analyse descriptive des annales**,
et non un modèle de prévision des sujets du baccalauréat.
