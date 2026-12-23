---
pdf: true
---

# 🧪 TP Lire une image octet par octet (séance 2)

!!! abstract "Programme"

    | Contenus | Capacités attendues | Commentaires |
    | --- | --- | --- |
    | Écriture d'un entier positif dans une base $b \geqslant 2$ | Passer de la représentation d'une base dans une autre. | Les bases 2, 10 et 16 sont privilégiées. |
    | Spécification | Décrire les préconditions sur les arguments. | Des assertions peuvent être utilisées pour garantir des préconditions ou des postconditions. |
    | Mise au point de programmes | Utiliser des jeux de tests. | Le succès d'un jeu de tests ne garantit pas la correction d'un programme. |

!!! abstract "À la fin de ce TP, je sais…"

    1. **lire** un entier écrit sur plusieurs octets dans un fichier BMP ;
    2. **programmer** cette lecture dans une fonction qui vérifie sa précondition ;
    3. **tester** cette fonction avec un jeu de tests.

**Durée** : 1 h. **Prérequis** : la séance 1 de ce TP ; cours [C3C1](C3C1.md), section 4 (convertir vers la base 10).

**Fichiers** : l'image [`logo.bmp`](logo.bmp) et le programme [`bmp_tp2.py`](code/bmp_tp2.py), à enregistrer dans un même dossier.

## 0. 🔎 Activité d'amorce

En séance 1, on a lu les octets du dernier au premier, mais chaque nombre n'avait qu'un seul octet non nul. La taille du fichier, écrite sur 4 octets à partir de la position 2, en a trois. Pour voir pourquoi la règle compte, faisons d'abord comme si on l'oubliait.

!!! question "À faire : un nombre sur 4 octets"

    1. Affichez ces 4 octets avec la commande `xxd -g 1 -s 2 -l 4 logo.bmp`.
    2. Recopiez-les **dans l'ordre affiché** pour former un nombre hexadécimal de 8 chiffres, puis convertissez-le en décimal dans la console Python avec `int("…", 16)`. Comparez avec la taille donnée par `ls -l logo.bmp`. Que constatez-vous ?

## 1. 📚 Un entier écrit sur plusieurs octets

!!! note "Rappel : rangement petit-boutiste"

    Comme vu en séance 1, le format BMP range un nombre écrit sur plusieurs octets en commençant par l'octet de **poids faible** : on lit donc les octets **du dernier au premier**. Ce rangement s'appelle le rangement **petit-boutiste** (*little-endian* en anglais).

    Cette règle est **hors programme** : elle est fournie, elle n'est pas à retenir.

!!! example "Exemple : la taille du fichier"

    Les 4 octets de la taille sont `3a 6d 1c 00`.

    * Lus du dernier au premier, ils donnent le nombre hexadécimal `001C6D3A`.
    * Dans la console Python, `int("1C6D3A", 16)` renvoie `1862970` : c'est bien la taille donnée par `ls -l`.

    On peut aussi calculer directement : un octet a 256 valeurs possibles, donc le premier octet a pour poids $1$, le deuxième $256$, le troisième $256^2$, et ainsi de suite.

    $$58 + 109 \times 256 + 28 \times 256^2 + 0 \times 256^3 = 1\,862\,970$$

??? info "Pour aller plus loin : d'autres formats, un autre ordre"

    D'autres formats, comme le PNG, rangent les octets dans l'ordre inverse, de l'octet de poids fort à l'octet de poids faible : c'est le rangement **gros-boutiste** (*big-endian*). C'est toujours la documentation du format qui l'indique, quelle que soit la machine qui lit ou écrit le fichier.

Voici les champs de l'en-tête utilisés aujourd'hui.

| Position (hexadécimal) | Position (décimal) | Nombre d'octets | Contenu |
| --- | --- | --- | --- |
| `0x02` | 2 | 4 | taille du fichier, en octets |
| `0x0A` | 10 | 4 | position du premier octet des pixels |
| `0x12` | 18 | 4 | largeur de l'image, en pixels |
| `0x16` | 22 | 4 | hauteur de l'image, en pixels |
| `0x1C` | 28 | 2 | nombre de bits par pixel |

!!! question "À faire : les dimensions de l'image"

    1. Affichez les 4 octets de la largeur (commande `xxd -g 1 -s 0x12 -l 4 logo.bmp`). Lisez-les du dernier au premier, écrivez la largeur en hexadécimal, puis convertissez-la en décimal.
    2. Affichez les 4 octets de la hauteur. Quelle est la forme de l'image ?

## 2. 🐍 Lire l'en-tête en Python

En Python, `open("logo.bmp", "rb").read()` renvoie le contenu du fichier sous la forme d'un objet de type `bytes`. Chaque octet se lit avec son indice entre crochets, comme un caractère dans une chaîne (cours [C2C1](../C2/C2C1.md), section 2.4). Python l'affiche sous la forme d'un entier compris entre 0 et 255 :

```pycon
>>> donnees = open("logo.bmp", "rb").read()
>>> donnees[0]
66
>>> hex(donnees[0])
'0x42'
>>> donnees[2], donnees[3], donnees[4], donnees[5]
(58, 109, 28, 0)
```

La dernière ligne demande quatre valeurs à la fois : Python les affiche ensemble, entre parenthèses. Ce sont les 4 octets de la taille du fichier, `3a 6d 1c 00`, écrits en décimal.

!!! question "À faire : programmer la lecture"

    1. Dans `bmp_tp2.py`, complétez la fonction `entier_petit_boutiste(donnees, debut, nb_octets)` en respectant sa spécification. Vérifiez sa précondition avec `assert` : les octets demandés doivent se trouver dans `donnees`.
    2. Complétez `test_entier_petit_boutiste` avec au moins deux tests de votre choix, par exemple les octets de la largeur ou ceux du nombre de bits par pixel. Exécutez le fichier pour lancer les tests.

??? tip "Coup de pouce pour `entier_petit_boutiste`"

    L'octet situé à la position `debut + i` a pour poids $256^i$. On additionne, pour `i` allant de 0 à `nb_octets - 1`, chaque octet multiplié par son poids.

!!! note "Syntaxe : renvoyer plusieurs valeurs"

    Une fonction s'arrête au premier `return` exécuté. Pour renvoyer trois valeurs, on les écrit donc dans un seul `return`, séparées par des virgules : `return largeur, hauteur, bits`.

    On les récupère dans le même ordre : `largeur, hauteur, bits = informations("logo.bmp")`. Un tel groupe de valeurs s'appelle un **p-uplet** ; il sera étudié au chapitre V.

!!! question "À faire : les informations de l'image"

    1. Complétez la fonction `informations(nom_fichier)`, qui renvoie la largeur, la hauteur et le nombre de bits par pixel. Utilisez `entier_petit_boutiste` et le tableau de la section 1.
    2. Complétez `test_informations` : vérifiez les valeurs trouvées en section 1, puis que la taille du fichier est égale à la position du premier octet des pixels, augmentée du nombre d'octets des pixels (largeur multipliée par la hauteur et par 3).

## 3. ⭐ Prolongement : le négatif de l'image

Cette partie est réservée aux élèves qui ont terminé. Le négatif d'une image remplace chaque intensité $v$ par $255 - v$.

!!! question "À faire : calculer le négatif"

    1. Écrivez en binaire l'octet `E1` et l'octet $255 - 225$. Que constate-t-on ?
    2. Complétez la fonction `negatif(nom_source, nom_resultat)`. Elle ne doit modifier que les octets des pixels, pas l'en-tête : pourquoi ?
    3. Exécutez-la, puis ouvrez `logo_negatif.bmp` avec la visionneuse d'images.

## 4. 🧠 Synthèse

!!! abstract "À retenir"

    * Un nombre écrit sur plusieurs octets se lit selon le rangement imposé par le format : en BMP, l'octet de poids faible vient en premier. Ce rangement est toujours fourni.
    * L'octet n° $i$ d'un nombre petit-boutiste a pour poids $256^i$.
    * Une assertion vérifie la précondition d'une fonction ; un jeu de tests vérifie son résultat sur des cas choisis, sans garantir qu'elle est correcte dans tous les cas.
