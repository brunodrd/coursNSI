---
pdf: true
---

# 🧪 TP Lire une image octet par octet (séance 1)

!!! abstract "Programme"

    | Contenus | Capacités attendues | Commentaires |
    | --- | --- | --- |
    | Écriture d'un entier positif dans une base $b \geqslant 2$ | Passer de la représentation d'une base dans une autre. | Les bases 2, 10 et 16 sont privilégiées. |
    | Représentation binaire d'un entier relatif | Évaluer le nombre de bits nécessaires à l'écriture en base 2 d'un entier. | |
    | Systèmes d'exploitation | Utiliser les commandes de base en ligne de commande. | Les élèves utilisent un système d'exploitation libre. |

!!! abstract "À la fin de ce TP, je sais…"

    1. **lire** les octets d'un fichier avec la commande `xxd` ;
    2. **convertir** un octet de l'hexadécimal vers le décimal ;
    3. **calculer** le nombre de bits nécessaires pour coder un nombre donné de valeurs.

**Durée** : 1 h 30. **Prérequis** : cours [C3C1](C3C1.md), sections 4 (convertir vers la base 10) et 7 (combien de bits faut-il ?).

**Fichiers** : l'image [`logo.bmp`](logo.bmp) et le programme [`bmp_tp1.py`](code/bmp_tp1.py), à enregistrer dans un même dossier.

## 0. 🔎 Activité d'amorce

Tout fichier, quel que soit son type, est une suite d'octets. Pour les lire, on les écrit en hexadécimal : un octet de 8 bits s'écrit avec exactement 2 chiffres hexadécimaux.

!!! question "À faire : premier regard sur le fichier"

    1. Ouvrez un terminal, placez-vous dans le dossier qui contient `logo.bmp`, puis affichez la taille du fichier, en octets, avec la commande `ls -l logo.bmp`.
    2. Affichez les 64 premiers octets du fichier avec la commande :

        ```text
        xxd -g 1 -l 64 logo.bmp
        ```

        Chaque ligne affichée comporte trois colonnes. Combien d'octets la colonne centrale contient-elle par ligne ?

    3. La première colonne donne la **position** du premier octet de la ligne, en hexadécimal, en comptant à partir de 0. Convertissez en décimal les positions `00000010`, `00000020` et `00000030`. Est-ce cohérent avec la question 2 ?

!!! tip "Méthode : afficher seulement une partie du fichier"

    La commande suivante affiche `nombre` octets, à partir de la position `position` :

    ```text
    xxd -g 1 -s position -l nombre logo.bmp
    ```

    * `-s` donne la position de départ (*seek* en anglais, « se placer ») ;
    * `-l` donne le nombre d'octets à afficher (*length*, « longueur ») ;
    * `-g 1` affiche les octets un par un.

    La position peut s'écrire en décimal (`-s 28`) ou en hexadécimal, précédée de `0x` (`-s 0x1C`).

## 1. 🏷️ La signature du fichier

Le format BMP est documenté : le début du fichier, appelé **en-tête**, contient des informations rangées à des positions fixes. Voici celles dont on a besoin aujourd'hui.

| Position (hexadécimal) | Position (décimal) | Nombre d'octets | Contenu |
| --- | --- | --- | --- |
| `0x00` | 0 | 2 | signature : codes des lettres `B` et `M` |
| `0x0A` | 10 | 4 | position du premier octet des pixels |
| `0x1C` | 28 | 2 | nombre de bits par pixel |

!!! question "À faire : la signature"

    1. Affichez les 2 premiers octets du fichier et convertissez-les en décimal.
    2. Ces deux nombres sont les codes des lettres `B` et `M`. Dans quelle colonne `xxd` affiche-t-il ces lettres ?

## 2. 🎨 Les couleurs des pixels

!!! tip "Méthode : lire un nombre écrit sur plusieurs octets"

    Dans un fichier BMP, un nombre écrit sur plusieurs octets est rangé en commençant par son octet de **poids faible** : on lit donc ses octets **du dernier au premier**. Par exemple, `18 00` se lit `0018`, c'est-à-dire `0x18`.

    Dans cette séance, les nombres à lire n'ont qu'un seul octet non nul, le premier : leur valeur est celle de cet octet.

!!! question "À faire : comment les pixels sont-ils codés ?"

    1. Affichez les 2 octets du nombre de bits par pixel, puis donnez ce nombre en décimal (voir la méthode ci-dessus). Combien d'octets cela fait-il par pixel ?
    2. Affichez les 4 octets de la position du premier octet des pixels, puis donnez cette position en décimal.

Chaque pixel est donc codé sur 3 octets. Ils donnent les intensités de **bleu**, de **vert** et de **rouge**, dans cet ordre, chacune entre 0 et 255.

!!! warning "Attention : les lignes sont rangées de bas en haut"

    La première ligne de pixels rangée dans le fichier est la ligne **du bas** de l'image. Dans chaque ligne, les pixels sont rangés de gauche à droite. Le premier pixel du fichier est donc celui **en bas à gauche** de l'image.

!!! question "À faire : le premier pixel"

    1. Affichez les 3 octets du premier pixel, à partir de la position trouvée à la question précédente.
    2. Donnez les intensités de rouge, de vert et de bleu de ce pixel, en décimal.
    3. Sur un site web, une couleur s'écrit `#RRVVBB` : rouge, vert puis bleu, chacun sur 2 chiffres hexadécimaux. Écrivez la couleur du premier pixel sous cette forme. À quelle partie de l'image correspond-elle ?

## 3. 🔢 Combien de couleurs ?

!!! question "À faire : couleurs possibles et couleurs présentes"

    1. Combien de couleurs différentes peut-on coder avec 24 bits par pixel ? Donnez le résultat sous la forme d'une puissance de 2, puis en décimal.
    2. Exécutez le fichier `bmp_tp1.py` : il compte les couleurs réellement présentes dans l'image. Combien en trouve-t-on ?
    3. Combien de bits par pixel suffiraient pour distinguer ces couleurs ? Justifiez avec une puissance de 2.
    4. L'image mesure 788 pixels sur 788. Avec ce nombre de bits par pixel, combien d'octets occuperaient les pixels ? Combien de fois moins qu'avec 24 bits par pixel ?

## 4. ⭐ Prolongement : le pixel en haut à gauche

Cette partie est réservée aux élèves qui ont terminé.

!!! question "À faire : retrouver un pixel"

    1. Une ligne de l'image compte 788 pixels de 3 octets. Combien d'octets occupe une ligne dans le fichier ?
    2. Le pixel en haut à gauche est le premier pixel de la **dernière** ligne rangée. Calculez sa position, puis affichez ses 3 octets avec `xxd`. Quelle est sa couleur ?

## 5. 🧠 Synthèse

!!! abstract "À retenir"

    * Un fichier est une suite d'octets ; on les lit en hexadécimal, à raison de 2 chiffres par octet.
    * La documentation d'un format indique la position, la taille et la signification de chaque information.
    * Avec $n$ bits, on code $2^n$ valeurs : 24 bits par pixel permettent $2^{24}$ couleurs, mais 2 bits suffisent pour 4 couleurs.
