Correction bac blanc - décembre 2024
====================================

Préambule
---------

L'exercice 1 est extrait du sujet d'Amérique du Nord - Jour 1. Les exercices 2 et 3 sont issus du sujet 0 (sujet B) paru avant la session 2024... première session _normale_ post-covid. 

Exercice 1
----------

**1.** L'expression `'[2*(i+1)-3) for i in range(3, 10)]'` n'est pas bien parenthésée. En effet, la deuxième parenthèse fermante dans `2*(i+1)-3)` ne correspond à aucune ouvrante. 

**2.** Fonction `compte_ouvrante`:


```python
def compte_ouvrante(txt: str) -> int:
    """
    Renvoie un entier correspondant au nombre de parenthèses ouvrantes.
    """
    
    OUVRANTES = "({["
    nb = 0
    for car in txt:
        if car in OUVRANTES:
            nb += 1
    return nb            
```


```python
# Test - non demandé -
compte_ouvrante('[2*(i+1)-3) for i in range(3, 10)]')
```






**3.** De manière analogue, on construit la fonction `compte_fermante`:


```python
def compte_fermante(txt: str) -> int:
    """
    Renvoie un entier correspondant au nombre de parenthèses fermantes.
    """
    
    FERMANTES = ")}]"
    nb = 0
    for car in txt:
        if car in FERMANTES:
            nb += 1
    return nb            
```


```python
# Test - non demandé -
compte_fermante('[2*(i+1)-3) for i in range(3, 10)]')
```






**4.** Fonction `bon_compte`:


```python
def bon_compte(txt: str) -> bool:
    """
    Renvoie un booléen correspondant au résultat de l'égalité nb_fermante == nb_ouvrante
    """
    return compte_fermante(txt) == compte_ouvrante(txt)
```


```python
# Test - non demandé -
bon_compte('[2*(i+1)-3) for i in range(3, 10)]')
```






**5.** Le soucis avec cette implémentation est qu'on ne fait que compter les parenthèses sans tenir compte du type. L'exemple suivant montre ce problème: 


```python
bon_compte("2+3*(1-7]")
```






---


```python
class Pile:
    def __init__(self):
        self.contenu = []
    
    def est_vide(self):
        return len(self.contenu) == 0

    def empiler(self, elt):
        self.contenu.append(elt)

    def depiler(self):
        if self.est_vide():
            return "La pile est vide" # /!\ ULTRA moche
        return self.contenu.pop()

```

**6.** Voir le code de la classe ci-dessus.

**7.** Soit l'entrée `'tab[2*(i+4)] - tab[3]'` (_qui est bien parenthésée et qui contient 21 caractères_).

* Pour chaque caractère qui n'est pas une parenthèse fermante, il y aura 2 comparaisons;
* Chaque parenthèse fermante nécessite (_dans le pire des cas si l'expression est bien parenthésée_) 4 comparaisons;
* Enfin, le test final de la pile demande 1 comparaison.

L'expression proposée possède __3 caractères qui ne sont pas des fermantes__ et donc __18 caractères qui sont des ouvrantes ou autres__. Au total, on aura: $18\times 2 + 3\times 4 + 1=49$ comparaisons.

Pour une chaîne de taille $n$. Le pire des cas se produit si l'expression est bien parenthésée. On a au maximum $\dfrac{n}{2}$ fermantes et $\dfrac{n}{2}$ autres caractères. Ce qui produit $\dfrac{n}{2}\times 4 + \dfrac{n}{2}\times 2 + 1=3n+1$ comparaisons.

!!! tip Précision
    En général, on donne la complexité asymptotique sans tenir compte des constantes. On 
    dira simplement que la complexité en temps est __linéaire__ ou en $\mathcal{O}(n)$.

**8.** Implémentation


```python
PARENTHESES = {
    '(':')',
    '{':'}',
    '[':']'
    }

def est_bien_parenthesee(txt: str) -> bool:
    p = Pile()
    for car in txt:
        if car in PARENTHESES.keys():
            p.empiler(car)
        elif car in PARENTHESES.values():
            derniere = p.depiler()
            if PARENTHESES[derniere] != car:
                return False
    return p.est_vide()
```

_Quelques tests (non demandés)_


```python
est_bien_parenthesee('[2*(i+1)-3) for i in range(3, 10)]')
```







```python
est_bien_parenthesee('tab[2*(i+4)] - tab[3]')
```







```python
est_bien_parenthesee('aaaaaaaaaaaaaaaaaaaaaaa(')
```







```python
est_bien_parenthesee('aaaaaaaaaaaaaaaaaaaaaaa)')
```


    ---------------------------------------------------------------------------

    KeyError                                  Traceback (most recent call last)

    Cell In[6], line 1
    ----> 1 est_bien_parenthesee('aaaaaaaaaaaaaaaaaaaaaaa)')


    Cell In[2], line 14, in est_bien_parenthesee(txt)
         12     elif car in PARENTHESES.values():
         13         derniere = p.depiler()
    ---> 14         if PARENTHESES[derniere] != car:
         15             return False
         16 return p.est_vide()


    KeyError: 'La pile est vide'



```python
est_bien_parenthesee('(((())))')
```






---

Exercice 2
----------

**1.** Les logiciels libres permettent de respecter les 4 libertés fondamentales (exécution, étude, copie, amélioration) contrairement aux logiciels propriétaires.

**2.** Le système d'exploitation sert d'intermédiaire entre les applications utilisateurs et les ressources de la machine.

**3.** Le chemin demandé est `/home/elsa/documents/boulot/rapport.odt`.

**4.** Le chemin relatif (_au répertoire courant_) est `./images/photos_vac/photo_1.jpg`.

**5.** Le répertoire `documents` contiendra:

* `fiche.ods` (_fichier ordinaire_);
* `boulot` (_répertoire_)

Le répertoire `boulot` contiendra:

* `fiche.ods` (_fichier ordinaire_);
* `rapport.odt` (_fichier ordinaire_);

**6.** Schéma complet:

![schéma](img/processus_complet.png)

**7.** Situation typique: un processus en exécution qui doit attendre des données provenant du réseau.

**8.** On peut citer l'exemple de la structure de donnée __pile__.

**9.** Algorithme _ordre de soumission_

![soumission](img/soumission_2.png)

**10.** Illustrtion de l'algorithme du tourniquet. La description de la file n'était pas demandée.

![tourniquet](img/tourniquet.png)

**11.** P1 mobilise R1 et est en attente de R2 mobilisé par P2. Il est par conséquent __bloqué__.  
Par ailleurs, P2 est en attente de R1, mobilisé par P1. il est __bloqué__. Cette situation est qualifié d'interblocage.

---

Exercice 3
----------


```python
dico_livres = {
    'id' : [1, 2, 14, 4, 5, 8, 7, 15, 9, 10],
    'titre' : ['1984', 'Dune', 'Fondation', 'Ubik', 'Blade Runner',
               'Les Robots', 'Ravage', 'Chroniques martiennes',
               'Dragon déchu', 'Fahrenheit 451'],
    'auteur' : ['Orwell', 'Herbert', 'Asimov',
                'K.Dick', 'K.Dick', 'Asimov', 'Barjavel',
                'Bradbury', 'Hamilton', 'Bradbury'],
    'ann_pub' : [1949, 1965, 1951, 1953,1968,
                 1950, 1943, 1950, 2003, 1953],
    'note' : [10, 8, 9, 9, 8, 10, 6, 7, 8, 8]
    }
```

**1.** Valeurs de variables


```python
a = dico_livres['note']
```


```python
a
```







```python
b = dico_livres['titre'][2]
```


```python
b
```






**2.** Fonction `titre_livre`


```python
def titre_livre(dico, id_livre):
    for i in range(len(dico['id'])):
        if dico['id'][i] == id_livre:
            return dico['titre'][i]
    return None
```


```python
# Test - non demandé
titre_livre(dico_livres, 15)
```






**3.** Fonction `note_maxi`


```python
def note_maxi(dico: dict) -> int:
    notemax = 0
    for note in dico['note']:
        if note > notemax:
            notemax = note
    return notemax
```


```python
# Test - non demandé
note_maxi(dico_livres)
```






**4.** Fonction `livres_note`


```python
def livres_note(dico: dict, n: int) -> list:
    liste_livres = []
    for i in range(len(dico['note'])):
        if dico['note'][i] == n:
            liste_livres.append(dico['titre'][i])
    return liste_livres
```


```python
# Test - non demandé
livres_note(dico_livres, 8)
```






**5.** Fonction `livre_note_maxi`


```python
def livre_note_maxi(dico: dict) -> list:
    note_maximale = note_maxi(dico)
    return livres_note(dico_livres, note_maximale)
```


```python
# Test - non demandé
livre_note_maxi(dico_livres)
```






---


```python
class Livre:
    def __init__(self, id_livre, titre, auteur, ann_pub, note):
        self.id = id_livre
        self.titre = titre
        self.auteur = auteur
        self.ann_pub = ann_pub
        self.note = note
            
    def get_id(self):
        return self.id
        
    def get_titre(self):
        return self.titre
        
    def get_auteur(self):
        return self.auteur
    
    def get_ann_pub(self):
        return self.ann_pub

    def get_note(self):
        return self.note
        
class Bibliotheque:
    def __init__(self):
        self.liste_livre = []
    
    def ajout_livre(self, livre):
        self.liste_livre.append(livre)
        
    def titre_livre(self, id_livre):
        for livre in self.liste_livre :
            if livre.id == id_livre :
                return livre.titre
        return None
```

**6.** Exemple d'attribut et de méthode:

* **attribut**: `note`;
* **méthode**: `get_auteur()`

**7.** Méthode `get_note`

```python
    def get_note(self):
        return self.note
```

**8.** Ajout d'un livre à une bibliothèque:


```python
bibliotheque = Bibliotheque()
bibliotheque.ajout_livre(Livre(5, 'Blade Runner', 'K.Dick', 1968, 8))
```

**9.** Méthode `titre_livre`: voir code au-dessus


```python
# Test - non demandé
bibliotheque.titre_livre(5)
```




    'Blade Runner'




```python

```
