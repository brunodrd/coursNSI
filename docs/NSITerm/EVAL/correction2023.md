Correction bac blanc
=================

# Exercice 1

1) La machine `M1` est un hôte sur le réseau `192.168.1.0`. L'adresse `192.168.2.3/24` indique que cette machine appartient au réseau `192.168.2.0`. La machine `M1`ne peut donc pas atteindre `192.168.2.3`.

2) `RAM`: **R**andom **A**ccess **M**emory

3) `Linux`: noyau libre du système d'exploitation GNU/Linux.

4) Un routeur permet de connecter au moins **deux** réseaux **différents**. Il doit donc avoir au minimum deux interfaces réseaux.

5) Il d'usage de donner aux routeurs comme adresse machine `.1` ou `.254` (*ce n'est pas une obligation*). Comme `.1` est déjà utilisée par une machine de ce réseau, on attribuera au routeur l'adresse `192.168.1.254`.

6) La route empruntée par un paquet depuis `N1`, à destination de `N2` sera: $R_1 \longrightarrow R_3 \longrightarrow R_4$ puis arrivée dans `N2`.

7) À la suite de la panne de $R_3$, on remarque que le réseau `N4` est injoignable. Une fois que l'algorithme aura convergé, la table de routage de $R_1$ devient:  

| destination | Interface | métrique |
|-------------|-----------|----------|
| N1          | eth0      | 0        |
| N2          | eth2      | 4        |
| N3          | eht2      | 3        |

8) Avec la formule proposée, on peut calculer le coût des trois liaisons:  

| Fibre | Fast Ethernet | Ethernet |
|-------|---------------|----------|
| 0,1   | 1             | 10       |

9) La topologie du réseau étant la suivante:  
![reseau](img/reseau.png)

!!! bug "Erreur sujet"
    Une erreur était présente dans le sujet original: le coût de la liaison $R_1$ vers le réseau `N3` en passant par `eth1` est de 11,1 et non 11,3.

La destination `N3` présente un coût de 0,3 en passant par `eth2`. Cela n'est possible que si la liaison $R_2-R_6$ a un coût de 0,1, soit une **liaison fibre**.

10) Toutes les liaisons sortant par `eth1` sont concernées. On modifiera donc les métriques des liaisons:  

* $R_1-N2$
* $R_1-N3$
* $R_2-N4$  
passant par l'interface `eth1`.

| destination | interface | métrique |
|-------------|-----------|----------|
| N1          | eth0      | 0        |
| N2          | eth1      | 0.2      |
| N2          | eth2      | 1.3      |
| N3          | eth1      | 1.2      |
| N3          | eth2      | 0.3      |
| N4          | eth1      | 0.1      |
| N4          | eth2      | 1.2      |

11) En tenant compte des métriques imposées, on propose la topologie suivante pour le réseau:

![reseau](img/topologie_reseau_2.png)

# Exercice 2

**1)** Écriture de la fonction `corrige`.


```python
def corrige(cop: list[int], corr: list[int]) -> list[bool]:
    return [cop[i] == corr[i] for i in range(len(cop))]
```


```python
corr0 = [4, 2, 1, 4, 3, 5, 3, 3, 2, 1, 1, 3, 3, 5, 4, 4, 5, 1, 3, 3]
copTM = [4, 1, 5, 4, 3, 3, 1, 4, 5, 3, 5, 1, 5, 5, 5, 1, 3, 3, 3, 3]

corrige(copTM, corr0)
```

**2)** Fonction `note`


```python
def note(cop, corr):
    points = 0
    for i in range(len(cop)):
        if cop[i] == corr[i]:
            points += 1
    return points
```


```python
note(copTM, corr0)
```




    6



**3)** Fonction `notes_paquet`


```python
def notes_paquet(p, corr):
    resultats = dict()
    for eleve in p.keys():
        resultats[eleve] = note(p[eleve], corr)
    return resultats
```


```python
p1 = {('Tom', 'Matt'): [4, 1, 5, 4, 3, 3, 1, 4, 5, 3, 5, 1, 5, 5, 5,
1, 3, 3, 3, 3], ('Lambert', 'Ginne'): [2, 4, 2, 2, 1, 2, 4, 2, 2, 5,
1, 2, 5, 5, 3, 1, 1, 1, 4, 4], ('Carl', 'Roth'): [5, 4, 4, 2, 1, 4,
5, 1, 5, 2, 2, 3, 2, 3, 3, 5, 2, 2, 3, 4], ('Kurt', 'Jett'): [2, 5,
5, 3, 4, 1, 5, 3, 2, 3, 1, 3, 4, 1, 3, 1, 3, 2, 4, 4], ('Ayet',
'Finzerb'): [4, 3, 5, 3, 2, 1, 2, 1, 2, 4, 5, 5, 1, 4, 1, 5, 4, 2,
3, 4]}
```


```python
notes_paquet(p1, corr0)
```




    {('Tom', 'Matt'): 6,
     ('Lambert', 'Ginne'): 4,
     ('Carl', 'Roth'): 2,
     ('Kurt', 'Jett'): 4,
     ('Ayet', 'Finzerb'): 3}



**4)** La clé d'un dictionnaire doit être un **type non mutable**. Par conséquent, on ne peut pas utiliser des listes de python.



**5)** On pourrait ajouter au tuple une composante qui serait un identifiant unique (entier) incrémenté à chaque nouvelle insertion.


```python
def enigme(notes) :
    a = None
    b = None
    c = None
    d = {}
    for nom in notes :
        tmp = c
        if a == None or notes[nom] > a[1] :
            c = b
            b = a
            a = (nom, notes[nom])
        elif b == None or notes[nom] > b[1] :
            c = b
            b = (nom, notes[nom])
        elif c == None or notes[nom] > c[1] :
            c = (nom, notes[nom])
        else :
            d[nom] = notes[nom]
        if tmp != c and tmp != None :
            d[tmp[0]] = tmp[1]
    return (a, b, c, d)
```


```python
notes = {
         ('Tom', 'Matt'): 6,
         ('Lambert', 'Ginne'): 4,
         ('Carl', 'Roth'): 2,
         ('Kurt', 'Jett'): 4,
         ('Ayet', 'Finzerb'): 3
        }
```

**6)** L'appel `enigme(notes)` renvoie:  

```python
((('Tom', 'Matt'), 6),
 (('Lambert', 'Ginne'), 4),
 (('Kurt', 'Jett'), 4),
 {('Carl', 'Roth'): 2, ('Ayet', 'Finzerb'): 3})
```

**7)** Cette fonction construit un tuple dont les composantes sont:  

* 3 tuples contenant les noms des trois élèves ayant eu les meilleurs notes ainsi que ... leur notes;
* un dictionnaire donnant les autres élèves avec leur note.


```python
enigme(notes)
```




    ((('Tom', 'Matt'), 6),
     (('Lambert', 'Ginne'), 4),
     (('Kurt', 'Jett'), 4),
     {('Carl', 'Roth'): 2, ('Ayet', 'Finzerb'): 3})



**8)** Si il y a moins de trois candidats (deux par exemple), le tuple renvoyé aura toujours 4 composantes dont le contenu serait le suivant:  

* deux tuples contenant les deux meilleurs résultats;
* `None`;
* `{}` (*dictionnaire vide*);

**9)** Une fonction `classement`

Commençons par une fonction d'assistance qui vérifie s'il y a encore des copies à classer:


```python
def tas_vide(c_1, c_2, c_3):
    """ Renvoie True si il n'y a plus de copie(s) à classer  """
    return c_1 is None and c_2 is None and c_3 is None

```

Ensuite on écrit la fonction `classement` en essayant au maximum d'utiliser des noms de variables explicites.


```python
def classement(dict_notes):
    # Initialisation des variables qui seront utilisées
    notes_classees = []
    no1, no2, no3, autres_candidats = enigme(dict_notes)
    
    # On boucle tant qu'il reste des copies à classer
    while  not tas_vide(no1, no2, no3):
        for candidat in (no1, no2, no3):
            if candidat is not None:
                notes_classees.append(candidat)
        # On prend les copie suivantes
        no1, no2, no3, autres_candidats = enigme(autres_candidats)
        
    return notes_classees
```

??? tip "Any (hors programme)"
    Il existe une fonction python qui réalise le même travail que la fonction `tas_vide`: il s'agit de `any`:
    
    ```python
    def classement_2(dict_notes):
    notes_classees = []
    no1, no2, no3, autres = enigme(dict_notes)
    while  any((no1, no2, no3)):
        for item in (no1, no2, no3):
            if item is not None:
                notes_classees.append(item)
        no1, no2, no3, autres = enigme(autres)
    return notes_classees
    ```


```python
classement({('Tom', 'Matt'): 6, ('Lambert',
'Ginne'): 4, ('Carl', 'Roth'): 2, ('Kurt', 'Jett'): 4, ('Ayet',
'Finzerb'): 3})
```




    [(('Tom', 'Matt'), 6),
     (('Lambert', 'Ginne'), 4),
     (('Kurt', 'Jett'), 4),
     (('Ayet', 'Finzerb'), 3),
     (('Carl', 'Roth'), 2)]



**10)** Il fallait voir ici une recherche dichotomique (*de la transition* `True` -> `False`) dans un tableau trié.


```python
def renote_express2(copcorr):
    gauche = 0
    droite = len(copcorr)
    while droite - gauche > 1 :
        milieu = (gauche + droite)//2
        if copcorr[milieu]:
            gauche = milieu # complété
        else:
            droite = milieu # complété
    if copcorr[gauche]:
        return droite # complété
    else :
        return gauche # complété
```

!!! info "Conseil"
    On gagne rapidement en compréhension en raisonnant *à la main*. Un schéma est vite fait ...


```python
renote_express2([True, True, True, False, False, False, False, False])
```




    3




```python
renote_express2([True, True, True, False])
```




    3




```python
renote_express2([False, False, False, False, False, False])
```




    0




```python
renote_express2([True, True, True, True, True, True])
```




    6



    **11)** Dans le pire des cas (*où Pau Tager devrait quand même être content) il faudra parcourir tout le tableau dans `renote_express`. Le coût en temps de cette fonction est linéaire (on dit aussi en $\mathcal{O}(n)$). 

Dans `renote_express2`, la zone de recherche dans le tableau est divisé par deux à chaque tour de boucle. Le coût en temps de cette fonction est logarithmique (on dit aussi en $\mathcal{O(\log(n))}$

**12)** Si on exclue la construction du tableau de booléen, on reprend l'idée présente dans la question 1: on passe en paramètre la copie et le corrigé.


```python
def renote_express3(cop, corr):
    gauche = 0
    droite = len(cop)
    while droite - gauche > 1 :
        milieu = (gauche + droite)//2
        if cop[milieu] == corr[milieu]:
            gauche = milieu
        else:
            droite = milieu
    if cop[gauche]:
        return droite
    else :
        return gauche
```
