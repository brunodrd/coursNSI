# 📜 Programmes officiels et épreuve du baccalauréat

Cette page répond à trois questions : que faut-il savoir faire en NSI, dans quel chapitre le travaille-t-on, et comment se passe l'épreuve du baccalauréat ?

!!! info "Les textes officiels, en version intégrale"
    [Programme de Première (PDF)](officiel/spe633_annexe_1063268.pdf){ .md-button .md-button--primary } [Programme de Terminale (PDF)](officiel/spe247_annexe_1158933.pdf){ .md-button .md-button--primary } [Épreuve du baccalauréat (BO)](https://www.education.gouv.fr/bo/2026/Special4/MENE2622643N){ .md-button }

## 1. 🧭 Lire un programme officiel

Un **programme officiel** est un texte publié par le ministère de l'Éducation nationale dans le *Bulletin officiel* (BO). Il est le même dans tous les lycées et fixe ce qui doit être enseigné. Il se présente sous la forme d'un tableau à trois colonnes :

- **Contenus** : les notions étudiées ;
- **Capacités attendues** : ce que l'élève doit **savoir faire**. C'est la colonne la plus utile pour réviser ;
- **Commentaires** : des précisions pour le professeur, en particulier sur ce qui n'est **pas** exigé.

Dans les tableaux de cette page, les deux premières colonnes sont recopiées **mot pour mot** du programme. La troisième n'est pas officielle : elle indique où la capacité est travaillée sur ce site. Les commentaires se lisent dans le texte intégral, seul texte de référence.

!!! tip "Méthode : réviser avec le programme"
    1. Lire une capacité et se demander : « Est-ce que je sais le faire, là, maintenant, sans aide ? »
    2. En cas de doute, ouvrir le cours indiqué et refaire un exercice.
    3. Noter les capacités encore fragiles, et y revenir une semaine plus tard.

## 2. 📘 Le programme de Première

**Références** : arrêté du 17 janvier 2019, [BO spécial n° 1 du 22 janvier 2019](https://www.education.gouv.fr/bo/19/Special1/MENE1901633A.htm). **Horaire** : 4 h par semaine, dont au moins un quart consacré à des projets.

### Histoire de l'informatique

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Événements clés de l'histoire de l'informatique | Situer dans le temps les principaux événements de l'histoire de l'informatique et leurs protagonistes. | [I, cours 1](NSI1/C1/C1C1.md), [II, cours 1](NSI1/C2/C2C1.md), [IV, cours 2](NSI1/C4/C4C2.md), au fil des chapitres |

### Représentation des données : types et valeurs de base

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Écriture d'un entier positif dans une base b ⩾ 2 | Passer de la représentation d'une base dans une autre. | [III, cours 1](NSI1/C3/C3C1.md) |
| Représentation binaire d'un entier relatif | Évaluer le nombre de bits nécessaires à l'écriture en base 2 d'un entier, de la somme ou du produit de deux nombres entiers. | [III, cours 1](NSI1/C3/C3C1.md), [III, cours 2](NSI1/C3/C3C2.md) |
|  | Utiliser le complément à 2. | [III, cours 2](NSI1/C3/C3C2.md) |
| Représentation approximative des nombres réels : notion de nombre flottant | Calculer sur quelques exemples la représentation de nombres réels : 0.1, 0.25 ou 1/3. | [III, cours 3](NSI1/C3/C3C3.md) |
| Valeurs booléennes : 0, 1. Opérateurs booléens : and, or, not. Expressions booléennes | Dresser la table d'une expression booléenne. | [IV, cours 1](NSI1/C4/C4C1.md) |
| Représentation d'un texte en machine. Exemples des encodages ASCII, ISO-8859-1, Unicode | Identifier l'intérêt des différents systèmes d'encodage. | [III, cours 4](NSI1/C3/C3C4.md) |
|  | Convertir un fichier texte dans différents formats d'encodage. | [III, cours 4](NSI1/C3/C3C4.md) |

### Représentation des données : types construits

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| p-uplets. p-uplets nommés | Écrire une fonction renvoyant un p-uplet de valeurs. | [V, cours 2](NSI1/C5/C5C2.md) |
| Tableau indexé, tableau donné en compréhension | Lire et modifier les éléments d'un tableau grâce à leurs index. | [V, cours 1](NSI1/C5/C5C1.md) |
|  | Construire un tableau par compréhension. | [V, cours 1](NSI1/C5/C5C1.md) |
|  | Utiliser des tableaux de tableaux pour représenter des matrices : notation `a [i] [j]`. | [V, cours 3](NSI1/C5/C5C3.md) |
|  | Itérer sur les éléments d'un tableau. | [V, cours 1](NSI1/C5/C5C1.md) |
| Dictionnaires par clés et valeurs | Construire une entrée de dictionnaire. | [V, cours 2](NSI1/C5/C5C2.md) |
|  | Itérer sur les éléments d'un dictionnaire. | [V, cours 2](NSI1/C5/C5C2.md) |

### Traitement de données en tables

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Indexation de tables | Importer une table depuis un fichier texte tabulé ou un fichier CSV. | [V, cours 4](NSI1/C5/C5C4.md) |
| Recherche dans une table | Rechercher les lignes d'une table vérifiant des critères exprimés en logique propositionnelle. | [V, cours 5](NSI1/C5/C5C5.md) |
| Tri d'une table | Trier une table suivant une colonne. | [V, cours 6](NSI1/C5/C5C6.md) |
| Fusion de tables | Construire une nouvelle table en combinant les données de deux tables. | [V, cours 6](NSI1/C5/C5C6.md) |

### Interactions entre l'homme et la machine sur le Web

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Modalités de l'interaction entre l'homme et la machine. Événements | Identifier les différents composants graphiques permettant d'interagir avec une application Web. | [VI, cours 1](NSI1/C6/C6C1.md) |
|  | Identifier les événements que les fonctions associées aux différents composants graphiques sont capables de traiter. | [VI, cours 2](NSI1/C6/C6C2.md) |
| Interaction avec l'utilisateur dans une page Web | Analyser et modifier les méthodes exécutées lors d'un clic sur un bouton d'une page Web. | [VI, cours 2](NSI1/C6/C6C2.md) |
| Interaction client-serveur. Requêtes HTTP, réponses du serveur | Distinguer ce qui est exécuté sur le client ou sur le serveur et dans quel ordre. | [VI, cours 3](NSI1/C6/C6C3.md) |
|  | Distinguer ce qui est mémorisé dans le client et retransmis au serveur. | [VI, cours 3](NSI1/C6/C6C3.md) |
|  | Reconnaître quand et pourquoi la transmission est chiffrée. | [VI, cours 4](NSI1/C6/C6C4.md) |
| Formulaire d'une page Web | Analyser le fonctionnement d'un formulaire simple. | [VI, cours 4](NSI1/C6/C6C4.md) |
|  | Distinguer les transmissions de paramètres par les requêtes POST ou GET. | [VI, cours 4](NSI1/C6/C6C4.md) |

### Architectures matérielles et systèmes d'exploitation

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Modèle d'architecture séquentielle (von Neumann) | Distinguer les rôles et les caractéristiques des différents constituants d'une machine. | [IV, cours 2](NSI1/C4/C4C2.md) |
|  | Dérouler l'exécution d'une séquence d'instructions simples du type langage machine. | [IV, cours 2](NSI1/C4/C4C2.md) |
| Transmission de données dans un réseau. Protocoles de communication. Architecture d'un réseau | Mettre en évidence l'intérêt du découpage des données en paquets et de leur encapsulation. | [VIII, cours 2](NSI1/C8/C8C2.md), [exercices 2](NSI1/C8/C8E2.md) |
|  | Dérouler le fonctionnement d'un protocole simple de récupération de perte de paquets (bit alterné). | [VIII, cours 3](NSI1/C8/C8C3.md), [exercices 3](NSI1/C8/C8E3.md) |
|  | Simuler ou mettre en œuvre un réseau. | [VIII, cours 1](NSI1/C8/C8C1.md), [TP 1](NSI1/C8/C8TP1.md), [TP 2](NSI1/C8/C8TP2.md) |
| Systèmes d'exploitation | Identifier les fonctions d'un système d'exploitation. | [I, cours 1](NSI1/C1/C1C1.md) |
|  | Utiliser les commandes de base en ligne de commande. | [I, cours 2](NSI1/C1/C1C2.md) |
|  | Gérer les droits et permissions d'accès aux fichiers. | [I, cours 3](NSI1/C1/C1C3.md) |
| Périphériques d'entrée et de sortie. Interface Homme-Machine (IHM) | Identifier le rôle des capteurs et actionneurs. | [IV, cours 2](NSI1/C4/C4C2.md) |
|  | Réaliser par programmation une IHM répondant à un cahier des charges donné. | [VI, TP 1](NSI1/C6/C6TP1.md) |

### Langages et programmation

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Constructions élémentaires | Mettre en évidence un corpus de constructions élémentaires. | [II, cours 1](NSI1/C2/C2C1.md) |
| Diversité et unité des langages de programmation | Repérer, dans un nouveau langage de programmation, les traits communs et les traits particuliers à ce langage. | [II, cours 1](NSI1/C2/C2C1.md) |
| Spécification | Prototyper une fonction. | [II, cours 2](NSI1/C2/C2C2.md) |
|  | Décrire les préconditions sur les arguments. | [II, cours 2](NSI1/C2/C2C2.md) |
|  | Décrire des postconditions sur les résultats. | [II, cours 2](NSI1/C2/C2C2.md) |
| Mise au point de programmes | Utiliser des jeux de tests. | [II, cours 2](NSI1/C2/C2C2.md) |
| Utilisation de bibliothèques | Utiliser la documentation d'une bibliothèque. | [II, cours 2](NSI1/C2/C2C2.md) |

### Algorithmique

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Parcours séquentiel d'un tableau | Écrire un algorithme de recherche d'une occurrence sur des valeurs de type quelconque. | [VII, cours 1](NSI1/C7/C7C1.md) |
|  | Écrire un algorithme de recherche d'un extremum, de calcul d'une moyenne. | [VII, cours 1](NSI1/C7/C7C1.md) |
| Tris par insertion, par sélection | Écrire un algorithme de tri. | [VII, cours 3](NSI1/C7/C7C3.md), [VII, cours 4](NSI1/C7/C7C4.md) |
|  | Décrire un invariant de boucle qui prouve la correction des tris par insertion, par sélection. | [VII, cours 3](NSI1/C7/C7C3.md), [VII, cours 4](NSI1/C7/C7C4.md) |
| Algorithme des k plus proches voisins | Écrire un algorithme qui prédit la classe d'un élément en fonction de la classe majoritaire de ses k plus proches voisins. | [VII, cours 6](NSI1/C7/C7C6.md) |
| Recherche dichotomique dans un tableau trié | Montrer la terminaison de la recherche dichotomique à l'aide d'un variant de boucle. | [VII, cours 5](NSI1/C7/C7C5.md) |
| Algorithmes gloutons | Résoudre un problème grâce à un algorithme glouton. | [VII, cours 2](NSI1/C7/C7C2.md) |

## 3. 📗 Le programme de Terminale

**Références** : arrêté du 19 juillet 2019, [BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921247A.htm). **Horaire** : 6 h par semaine, dont au moins un quart consacré à des projets.

### Histoire de l'informatique

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Événements clés de l'histoire de l'informatique. | Situer dans le temps les principaux événements de l'histoire de l'informatique et leurs protagonistes. | [XVI, cours](NSITerm/ALGO/C16C1.md), [XIV, cours](NSITerm/ARSE/C14C1.md), au fil des chapitres |
|  | Identifier l'évolution des rôles relatifs des logiciels et des matériels. | [XV, cours](NSITerm/ARSE/C15C1.md), au fil des chapitres |

### Structures de données

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Structures de données, interface et implémentation. | Spécifier une structure de données par son interface. | [IV, cours](NSITerm/SD/C2C1.md), [VI, listes](NSITerm/SD/C6C1.md) |
|  | Distinguer interface et implémentation. | [IV, cours](NSITerm/SD/C2C1.md), [VI, listes](NSITerm/SD/C6C1.md), [III, TP](NSITerm/LP2/C3TP1.md) |
|  | Écrire plusieurs implémentations d'une même structure de données. | [IV, cours](NSITerm/SD/C2C1.md), [VI, listes](NSITerm/SD/C6C1.md), [VI, dictionnaires](NSITerm/SD/C6C2b.md) |
| Vocabulaire de la programmation objet : classes, attributs, méthodes, objets. | Écrire la définition d'une classe. | [V, cours](NSITerm/SD/C3C1.md) |
|  | Accéder aux attributs et méthodes d'une classe. | [V, cours](NSITerm/SD/C3C1.md) |
| Listes, piles, files : structures linéaires. Dictionnaires, index et clé. | Distinguer des structures par le jeu des méthodes qui les caractérisent. | [IV, cours](NSITerm/SD/C2C1.md), [VI, listes](NSITerm/SD/C6C1.md) |
|  | Choisir une structure de données adaptée à la situation à modéliser. | [VI, listes](NSITerm/SD/C6C1.md), [VI, dictionnaires](NSITerm/SD/C6C2b.md) |
|  | Distinguer la recherche d'une valeur dans une liste et dans un dictionnaire. | [VI, dictionnaires](NSITerm/SD/C6C2b.md) |
| Arbres : structures hiérarchiques. Arbres binaires : nœuds, racines, feuilles, sous-arbres gauches, sous-arbres droits. | Identifier des situations nécessitant une structure de données arborescente. | [XI, cours 1](NSITerm/SD/C11C1.md) |
|  | Évaluer quelques mesures des arbres binaires (taille, encadrement de la hauteur, etc.). | [XI, cours 1](NSITerm/SD/C11C1.md) |
| Graphes : structures relationnelles. Sommets, arcs, arêtes, graphes orientés ou non orientés. | Modéliser des situations sous forme de graphes. | [XIII, cours](NSITerm/SD/C13C1.md) |
|  | Écrire les implémentations correspondantes d'un graphe : matrice d'adjacence, liste de successeurs/de prédécesseurs. | [XIII, cours](NSITerm/SD/C13C1.md) |
|  | Passer d'une représentation à une autre. | [XIII, cours](NSITerm/SD/C13C1.md) |

### Bases de données

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Modèle relationnel : relation, attribut, domaine, clef primaire, clef étrangère, schéma relationnel. | Identifier les concepts définissant le modèle relationnel. | [VIII, cours 1](NSITerm/BDD/C8C1.md) |
| Base de données relationnelle. | Savoir distinguer la structure d'une base de données de son contenu. | [VIII, cours 2](NSITerm/BDD/C8C2.md) |
|  | Repérer des anomalies dans le schéma d'une base de données. | [VIII, cours 2](NSITerm/BDD/C8C2.md) |
| Système de gestion de bases de données relationnelles. | Identifier les services rendus par un système de gestion de bases de données relationnelles : persistance des données, gestion des accès concurrents, efficacité de traitement des requêtes, sécurisation des accès. | [VIII, cours 4](NSITerm/BDD/C8C4.md) |
| Langage SQL : requêtes d'interrogation et de mise à jour d'une base de données. | Identifier les composants d'une requête. | [VIII, cours 3](NSITerm/BDD/C8C3.md) |
|  | Construire des requêtes d'interrogation à l'aide des clauses du langage SQL : SELECT, FROM, WHERE, JOIN. | [VIII, cours 3](NSITerm/BDD/C8C3.md) |
|  | Construire des requêtes d'insertion et de mise à jour à l'aide de : UPDATE, INSERT, DELETE. | [VIII, cours 3](NSITerm/BDD/C8C3.md) |

### Architectures matérielles, systèmes d'exploitation et réseaux

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Composants intégrés d'un système sur puce. | Identifier les principaux composants sur un schéma de circuit et les avantages de leur intégration en termes de vitesse et de consommation. | [XV, cours](NSITerm/ARSE/C15C1.md) |
| Gestion des processus et des ressources par un système d'exploitation. | Décrire la création d'un processus, l'ordonnancement de plusieurs processus par le système. | [VII, cours](NSITerm/ARSE/C7C1.md) |
|  | Mettre en évidence le risque de l'interblocage (deadlock). | [VII, cours](NSITerm/ARSE/C7C1.md) |
| Protocoles de routage. | Identifier, suivant le protocole de routage utilisé, la route empruntée par un paquet. | [IX, cours](NSITerm/ARSE/C9C1.md) |
| Sécurisation des communications. | Décrire les principes de chiffrement symétrique (clef partagée) et asymétrique (avec clef privée/clef publique). | [XIV, cours](NSITerm/ARSE/C14C1.md) |
|  | Décrire l'échange d'une clef symétrique en utilisant un protocole asymétrique pour sécuriser une communication HTTPS. | [XIV, cours](NSITerm/ARSE/C14C1.md) |

### Langages et programmation

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Notion de programme en tant que donnée. Calculabilité, décidabilité. | Comprendre que tout programme est aussi une donnée. | [XVI, cours](NSITerm/ALGO/C16C1.md) |
|  | Comprendre que la calculabilité ne dépend pas du langage de programmation utilisé. | [XVI, cours](NSITerm/ALGO/C16C1.md) |
|  | Montrer, sans formalisme théorique, que le problème de l'arrêt est indécidable. | [XVI, cours](NSITerm/ALGO/C16C1.md) |
| Récursivité. | Écrire un programme récursif. | [I, cours](NSITerm/LP2/C1C1.md) |
|  | Analyser le fonctionnement d'un programme récursif. | [I, cours](NSITerm/LP2/C1C1.md) |
| Modularité. | Utiliser des API (Application Programming Interface) ou des bibliothèques. | [III, TP](NSITerm/LP2/C3TP1.md) |
|  | Exploiter leur documentation. | [III, TP](NSITerm/LP2/C3TP1.md) |
|  | Créer des modules simples et les documenter. | [III, activité](NSITerm/LP2/C3A1.md), [III, TP](NSITerm/LP2/C3TP1.md) |
| Paradigmes de programmation. | Distinguer sur des exemples les paradigmes impératif, fonctionnel et objet. | [XII, cours](NSITerm/LP2/C12C1.md), [XII, TP](NSITerm/LP2/C12TP1.md) |
|  | Choisir le paradigme de programmation selon le champ d'application d'un programme. | [XII, cours](NSITerm/LP2/C12C1.md), [XII, TP](NSITerm/LP2/C12TP1.md) |
| Mise au point des programmes. Gestion des bugs. | Dans la pratique de la programmation, savoir répondre aux causes typiques de bugs : problèmes liés au typage, effets de bord non désirés, débordements dans les tableaux, instruction conditionnelle non exhaustive, choix des inégalités, comparaisons et calculs entre flottants, mauvais nommage des variables, etc. | [II, cours](NSITerm/LP2/C5C1.md) |

### Algorithmique

| Contenus | Capacités attendues | Dans le cours |
|:--|:--|:--|
| Algorithmes sur les arbres binaires et sur les arbres binaires de recherche. | Calculer la taille et la hauteur d'un arbre. | [XI, cours 1](NSITerm/SD/C11C1.md) |
|  | Parcourir un arbre de différentes façons (ordres infixe, préfixe ou suffixe ; ordre en largeur d'abord). | [XI, cours 1](NSITerm/SD/C11C1.md) |
|  | Rechercher une clé dans un arbre de recherche, insérer une clé. | [XI, cours 2](NSITerm/SD/C11C2.md) |
| Algorithmes sur les graphes. | Parcourir un graphe en profondeur d'abord, en largeur d'abord. | [X, Parcours de graphes](NSITerm/ALGO/C10C2.md) |
|  | Repérer la présence d'un cycle dans un graphe. | [X, Parcours de graphes](NSITerm/ALGO/C10C2.md) |
|  | Chercher un chemin dans un graphe. | [X, Parcours de graphes](NSITerm/ALGO/C10C2.md), [X, TP Labyrinthe](NSITerm/ALGO/C10TP3.md) |
| Méthode « diviser pour régner ». | Écrire un algorithme utilisant la méthode « diviser pour régner ». | [X, Diviser pour régner](NSITerm/ALGO/C10C1.md), [X, TP Tourner une image](NSITerm/ALGO/C10TP2.md) |
| Programmation dynamique. | Utiliser la programmation dynamique pour écrire un algorithme. | [X, Programmation dynamique](NSITerm/ALGO/C10C4.md) |
| Recherche textuelle. | Étudier l'algorithme de Boyer-Moore pour la recherche d'un motif dans un texte. | [X, Recherche textuelle](NSITerm/ALGO/C10C3.md) |

## 4. 🎓 L'épreuve du baccalauréat

Cette section résume la [note de service du 11 septembre 2026](https://www.education.gouv.fr/bo/2026/Special4/MENE2622643N), qui s'applique à partir de la **session 2027**.

| | Partie écrite | Partie pratique |
|:--|:--|:--|
| **Durée** | 3 h 30 | 1 h |
| **Contenu** | trois exercices indépendants | programmer une application sur ordinateur, à partir d'un document fourni, en dialoguant avec un examinateur |
| **Notation** | sur 20 | sur 20 |
| **Coefficient** | 0,75 | 0,25 |

La note finale est sur 20. Par exemple, avec 12 à l'écrit et 16 à la pratique, on obtient $12 \times 0{,}75 + 16 \times 0{,}25 = 13$.

!!! warning "Attention : trois points souvent oubliés"
    - **La langue compte.** À l'écrit, 2 points sur 20 évaluent l'orthographe, la syntaxe, le vocabulaire et la clarté du raisonnement.
    - **La Première compte aussi.** L'épreuve porte sur le programme de Terminale, mais les notions de Première doivent être connues et utilisables.
    - **L'examinateur de la partie pratique n'est pas le professeur de l'année.**

**L'oral de contrôle** (second groupe) dure 20 minutes, après 20 minutes de préparation. L'examinateur propose au moins deux questions, sur des parties différentes du programme.

Pour s'entraîner : le [catalogue des sujets d'annales](NSITerm/ANNALES/catalogue.md).
