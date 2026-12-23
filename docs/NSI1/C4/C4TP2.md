---
pdf: true
---

# 🧪 TP Faire tourner un programme pas à pas

!!! abstract "À la fin de ce TP, je sais…"

    1. **Repérer** dans un simulateur la mémoire, les registres, le compteur de programme, l'unité de commande et l'UAL.
    2. **Dérouler** à la main un programme en langage d'assemblage, puis **vérifier** ma prévision avec le simulateur.
    3. **Traduire** en langage d'assemblage un test et une boucle simples écrits en Python.

Durée indicative : 1 h 30 (partie A : 15 min ; partie B : 40 min ; partie C : 35 min). Les exercices marqués ⭐ sont des prolongements.

Prérequis : cours [C4C2](C4C2.md), sections 1 à 5. Les tableaux sont à compléter sur la fiche papier, **avant** de lancer le simulateur.

!!! tip "Méthode : utiliser le simulateur"

    Le simulateur AQA de Peter Higginson s'ouvre dans le navigateur : [peterhigginson.co.uk/AQA](https://www.peterhigginson.co.uk/AQA/). Il reproduit une machine de von Neumann : à gauche la zone d'édition, au centre le processeur, à droite la mémoire vive.

    | Terme affiché | Signification |
    |---|---|
    | Assembly Language | zone où l'on écrit le programme en langage d'assemblage |
    | Main Memory | mémoire vive ; chaque case a une adresse, de 000 à 199 |
    | Registers | registres R0 à R12 |
    | PC (*Program Counter*) | compteur de programme |
    | Control Unit | unité de commande ; elle affiche l'instruction en cours (registre d'instruction) |
    | Arithmetic and Logic Unit | unité arithmétique et logique (UAL) |
    | SUBMIT | assembler le programme et le ranger en mémoire à partir de l'adresse 000 |
    | RUN / STEP | exécuter tout le programme / exécuter une seule instruction (pas à pas) |
    | RESET | remettre les registres et PC à 0 (la mémoire n'est pas effacée) |
    | OPTIONS | choisir l'affichage : signed (décimal), binary (binaire), hex (hexadécimal) |

!!! note "Rappel : jeu d'instructions du simulateur"

    | Instruction | Effet |
    |---|---|
    | `MOV Rd,#n` | place la valeur `n` dans le registre `Rd` |
    | `MOV Rd,Rm` | copie le contenu de `Rm` dans `Rd` |
    | `LDR Rd,adr` | copie dans `Rd` le contenu de la case d'adresse `adr` |
    | `STR Rd,adr` | copie le contenu de `Rd` dans la case d'adresse `adr` |
    | `ADD Rd,Rn,#n` ou `ADD Rd,Rn,Rm` | place dans `Rd` la somme `Rn + n` ou `Rn + Rm` |
    | `SUB Rd,Rn,#n` ou `SUB Rd,Rn,Rm` | place dans `Rd` la différence `Rn - n` ou `Rn - Rm` |
    | `CMP Rn,#n` ou `CMP Rn,Rm` | compare `Rn` à `n` (ou à `Rm`) ; le résultat sert au saut suivant |
    | `B etiq` | saute à l'instruction qui suit l'étiquette `etiq:` |
    | `BEQ etiq` | saute à `etiq` si la dernière comparaison a donné « égal » |
    | `BNE etiq` | saute à `etiq` si elle a donné « différent » |
    | `BGT etiq` | saute à `etiq` si elle a donné « strictement plus grand » |
    | `BLT etiq` | saute à `etiq` si elle a donné « strictement plus petit » |
    | `HALT` | arrête le programme |

    Une **étiquette** (`sinon:`, `boucle:`…) repère une position dans le programme. Ce n'est pas une instruction : elle n'occupe aucune case mémoire. Si le saut n'a pas lieu, le programme continue à l'instruction suivante.

## 1. 💾 Partie A : le programme est dans la mémoire

Saisissez le programme suivant dans la zone d'édition, puis cliquez sur SUBMIT.

```nasm
MOV R0,#42
STR R0,150
HALT
```

!!! question "À faire"

    **1.** Des nombres sont apparus dans les cases 000, 001 et 002 de la mémoire. Que représentent-ils ? Quelle phrase du cours [C4C2](C4C2.md) (section 1.1) cela illustre-t-il ?

    **2.** Passez l'affichage en binaire (OPTIONS, puis binary). Retrouvez la valeur 42 dans le mot rangé à l'adresse 000. Revenez ensuite à l'affichage signed.

    **3.** **Avant d'exécuter**, écrivez quels registres et quelles cases mémoire vont changer, et quelles valeurs ils vont prendre. Exécutez ensuite le programme avec STEP, une instruction à la fois, en notant la valeur de PC après chaque instruction.

    **4.** Quelle règle suit la valeur de PC ? Complétez la phrase : « PC contient l'adresse de … ».

!!! warning "Attention : une case de 32 bits"

    Dans ce simulateur, chaque case mémoire contient un mot de 32 bits, pour qu'une instruction tienne dans une case. Dans un ordinateur réel, chaque adresse désigne un **octet**, et une instruction occupe en général plusieurs adresses consécutives.

## 2. 🔀 Partie B : dérouler, puis vérifier

### 2.1 Une séquence d'instructions

```nasm
MOV R0,#7
MOV R1,#5
ADD R2,R0,R1
SUB R3,R0,R1
STR R2,20
STR R3,21
HALT
```

!!! question "À faire"

    **5.** Complétez le tableau à la main. Une case vide signifie « inchangé ». Vérifiez ensuite avec le simulateur (RESET si nécessaire, SUBMIT, puis STEP).

    | Instruction exécutée | R0 | R1 | R2 | R3 | case 20 | case 21 |
    |---|---|---|---|---|---|---|
    | `MOV R0,#7` | | | | | | |
    | `MOV R1,#5` | | | | | | |
    | `ADD R2,R0,R1` | | | | | | |
    | `SUB R3,R0,R1` | | | | | | |
    | `STR R2,20` | | | | | | |
    | `STR R3,21` | | | | | | |

### 2.2 Un test : le saut conditionnel

```nasm
   MOV R0,#4
   STR R0,30
   MOV R0,#8
   STR R0,75
   LDR R0,30
   CMP R0,#10
   BNE sinon
   MOV R0,#9
   STR R0,75
   B finsi
sinon:
   LDR R0,30
   ADD R0,R0,#1
   STR R0,30
finsi:
   MOV R0,#6
   STR R0,23
   HALT
```

!!! question "À faire"

    **6.** Les étiquettes n'occupent pas de case mémoire. À quelle adresse sera rangée l'instruction `LDR R0,30` qui suit `sinon:` ? Vous le vérifierez à la question 8.

    **7.** Déroulez le programme à la main en complétant le tableau, ligne par ligne, jusqu'à `HALT`. Quelles instructions ne sont jamais exécutées ?

    | PC avant | Instruction exécutée | R0 | case 23 | case 30 | case 75 | PC après |
    |---|---|---|---|---|---|---|
    | 0 | `MOV R0,#4` | | | | | |
    | | | | | | | |
    | | | | | | | |
    | | | | | | | |
    | | | | | | | |
    | | | | | | | |
    | | | | | | | |
    | | | | | | | |
    | | | | | | | |
    | | | | | | | |
    | | | | | | | |
    | | | | | | | |
    | | | | | | | |

    **8.** Vérifiez avec STEP. Que se passe-t-il pour PC au moment où `BNE sinon` est exécutée ?

    **9.** On remplace la première ligne par `MOV R0,#10`. Prévoyez le contenu final des cases 23, 30 et 75, puis vérifiez.

    **10.** Écrivez un programme Python qui fait le même travail. On appellera `a`, `b` et `c` les valeurs des cases 30, 75 et 23.

## 3. 🔁 Partie C : une boucle

```nasm
   MOV R0,#0
   STR R0,42
boucle:
   LDR R0,42
   CMP R0,#2
   BGT finboucle
   ADD R0,R0,#1
   STR R0,42
   B boucle
finboucle:
   HALT
```

!!! question "À faire"

    **11.** Déroulez ce programme à la main jusqu'à `HALT`, dans un tableau dont les colonnes sont : PC avant, instruction exécutée, R0, case 42, PC après. Combien de fois l'instruction `ADD R0,R0,#1` est-elle exécutée ? Que contient la case 42 à la fin ? Vérifiez avec le simulateur.

    **12.** Écrivez un programme Python équivalent, en appelant `x` le contenu de la case 42.

    **13.** Écrivez en langage d'assemblage un programme équivalent au programme Python ci-dessous, en rangeant `x` dans la case 50. Vérifiez avec le simulateur que la case 50 contient bien 3 à la fin.

    ```python
    x = 0
    while x < 3:
        x = x + 1
    ```

## ⭐ Prolongements

L'UAL du simulateur sait additionner et soustraire, mais elle ne sait pas multiplier.

!!! question "À faire"

    **14.** Écrivez un programme qui calcule $6 \times 4$ par additions successives et range le résultat dans la case 70.

    **15.** Écrivez un programme qui calcule $1 + 2 + 3 + 4 + 5$ et range le résultat dans la case 60. Combien d'instructions sont exécutées en tout ? Comparez avec la longueur du programme Python correspondant.

## 4. 🧠 Bilan

!!! abstract "À retenir"

    - Le programme est rangé en mémoire, à partir de l'adresse 0, sous forme de mots binaires.
    - Après le chargement d'une instruction, PC contient l'adresse de l'instruction suivante.
    - Un saut (`B`, `BEQ`, `BNE`, `BGT`, `BLT`) remplace la valeur de PC : c'est ainsi que sont réalisés les tests et les boucles.
    - Pour dérouler un programme, on note après chaque instruction l'état de PC, des registres et des cases mémoire modifiées.
    - Une ligne de Python correspond à plusieurs instructions machine.
