---
title: Corrigé du DS 2 — Terminale NSI
hide:
  - toc
---

<div class="admonition success" style="border-left-color: var(--md-typeset-color); padding: 1em 1.5em; margin-bottom: 2em;">
  <div style="text-align: center; font-weight: bold; font-size: 1.2em; letter-spacing: 1px;">
    CORRIGÉ — DEVOIR SURVEILLÉ N°2
  </div>
  <div style="text-align: center; font-style: italic; margin-top: 0.3em;">
    Spécialité Numérique et Sciences Informatiques &bull; Session 2027 (Réf: LBO-DS2-102026)
  </div>
  <hr style="margin: 0.8em 0; border: 0; border-top: 1px solid var(--md-default-fg-color--lightest);">
  <div style="display: flex; justify-content: space-between; flex-wrap: wrap; font-size: 0.9em; gap: 0.5em;">
    <span><strong>Durée :</strong> 2h00</span>
    <span><strong>Total :</strong> 20 points</span>
    <span><strong>Exercices :</strong> Ex 1 (6 pts), Ex 2 (8 pts), Ex 3 (6 pts)</span>
  </div>
</div>

<div style="display: flex; gap: 10px; margin-bottom: 2em;" markdown>

[ :material-file-document-outline: Revoir le sujet du DS 2 ](DS-2_NSI_2026.md){ .md-button }

[ :material-file-pdf-box: Version PDF du sujet ](DS-2_NSI_2026.pdf){ .md-button target="_blank" }

</div>

---

# Exercice 1 : Récursivité (6 points)

??? success "Afficher la correction complète de l'Exercice 1"

    ### Question 1 (1 pt)

    ```text
    APPELS (descente)                              VALEURS RENVOYÉES (remontée)

    mystere(4027) → 7 + mystere(402)               7 + 6 = 13
    mystere(402)  → 2 + mystere(40)                2 + 4 = 6
    mystere(40)   → 0 + mystere(4)                 0 + 4 = 4
    mystere(4)    → cas de base                    renvoie 4
    ```

    L'appel `mystere(4027)` renvoie la valeur **13**.

    ---

    ### Question 2 (0,5 pt)

    La fonction renvoie la **somme des chiffres** de l'écriture décimale de l'entier `n`.

    ---

    ### Question 3 (0,5 pt)

    * **Cas de base :** `n < 10` (la fonction renvoie directement `n`).
    * **Terminaison :** Pour $n \geq 10$, l'appel récursif est effectué sur `n // 10`, qui est un entier positif strictement inférieur à `n`. La suite des arguments décroît strictement à chaque étape et atteint nécessairement une valeur strictement inférieure à 10 : le cas de base est donc toujours atteint.

    ---

    ### Question 4 (1 pt)

    L'appel `mystere_bis(-5)` appelle `mystere_bis(-1)` (car `-5 // 10` vaut `-1`), qui réappelle `mystere_bis(-1)` indéfiniment. Le paramètre reste bloqué à `-1` et **n'atteint jamais 0**. 

    Cela provoque une récursion infinie menant à l'erreur `RecursionError` (*maximum recursion depth exceeded*).

    *Correction recommandée avec précondition :*

    ```python
    def mystere_bis(n):
        assert n >= 0, "n doit être positif ou nul"
        if n == 0:
            return 0
        return n % 10 + mystere_bis(n // 10)
    ```

    ---

    ### Question 5 (1,5 pt)

    * **a.** Les entiers $n \in [0, 9]$ n'ont qu'un seul chiffre. La condition du cas de base est donc `n < 10`.
    * **b.** « 4027 a **1** chiffre de plus que 402 ».  
      Pour $n \geq 10$ : `nb_chiffres(n) = 1 + nb_chiffres(n // 10)`.
    * **c.** Code complété :

      ```python
      def nb_chiffres(n):
          if n < 10:
              return 1
          return 1 + nb_chiffres(n // 10)
      ```

    ---

    ### Question 6 (1,5 pt)

    ```python
    def est_palindrome(mot):
        if len(mot) <= 1:
            return True
        if mot[0] != mot[-1]:
            return False
        return est_palindrome(mot[1:-1])
    ```

    !!! tip "Barème et points clés"
        * **0,5 pt** : Cas de base (chaine vide ou à 1 caractère).
        * **0,5 pt** : Comparaison des caractères d'extrémités (`mot[0]` et `mot[-1]`).
        * **0,5 pt** : Appel récursif sur le sous-mot central (`mot[1:-1]`).

---

# Exercice 2 : POO, Piles et Files, Modularité (8 points)

??? success "Afficher la correction complète de l'Exercice 2"

    ## Partie A – Vocabulaire et utilisation d'un module

    ### Question 1 (1 pt)
    * **Classe :** `Pile`
    * **Attribut :** `contenu`
    * **Méthodes :** `__init__`, `est_vide`, `empiler`, `depiler`
    * **Objet (instance) :** `p`

    ### Question 2 (1 pt)
    
    *Affichage obtenu :*
    ```text
    I
    X S
    ```

    *Explication :* Les lettres N, S, I sont empilées séquentiellement. 'I' se retrouve au sommet et est dépilé en premier (structure LIFO). On empile ensuite 'X', qui devient le nouveau sommet. Les deux dépilages suivants renvoient donc 'X' puis 'S'.

    ### Question 3 (0,5 pt)
    * **a.** La suppression de la ligne d'import lève une erreur `NameError: name 'Pile' is not defined`, car l'interpréteur ne connaît pas cette classe dans son espace de noms local.
    * **b.** 
        * **Précondition :** La pile ne doit pas être vide.
        * **Méthode de vérification :** `p.est_vide()` (doit renvoyer `False`).
        * **Erreur levée :** `AssertionError` avec le message `"pile vide"`.

    ---

    ## Partie B – Deux implémentations d'une file

    ### Question 4 (1 pt)
    * **FIFO** (*First In, First Out*) : le premier élément entré est le premier à sortir (structure de **File**).
    * **LIFO** (*Last In, First Out*) : le dernier élément entré est le premier à sortir (structure de **Pile**).

    *Applications :*
    1. File d'attente d'imprimante : **File** (équité du traitement dans l'ordre d'arrivée).
    2. Fonction "Annuler" (`Ctrl+Z`) : **Pile** (on annule la dernière action effectuée).
    3. Bouton "Page précédente" : **Pile** (on revient sur la dernière page visitée).

    ### Question 5 (1 pt)

    ```python
    class File:
        def __init__(self):
            self.contenu = []

        def est_vide(self):
            return len(self.contenu) == 0

        def enfiler(self, x):
            self.contenu.append(x)

        def defiler(self):
            assert not self.est_vide(), "file vide"
            return self.contenu.pop(0)
    ```

    ### Question 6 (1,5 pt)

    ```python
    from pile import Pile

    class File:
        def __init__(self):
            self.entree = Pile()
            self.sortie = Pile()

        def est_vide(self):
            return self.entree.est_vide() and self.sortie.est_vide()

        def enfiler(self, x):
            self.entree.empiler(x)

        def defiler(self):
            assert not self.est_vide(), "file vide"
            if self.sortie.est_vide():
                while not self.entree.est_vide():
                    self.sortie.empiler(self.entree.depiler())
            return self.sortie.depiler()
    ```

    ### Question 7 (0,5 pt)

    * Après `enfiler(1)`, `enfiler(2)`, `enfiler(3)` :  
      `entree` = `[1, 2, 3]` (sommet: 3), `sortie` est vide.
    * Lors du premier `defiler()` : `sortie` étant vide, on transvase tous les éléments de `entree` vers `sortie`.  
      `sortie` devient `[3, 2, 1]` (sommet: 1). On dépile 1.
    * Après `enfiler(4)` : 4 est empilé sur `entree`.

    *État final des structures :*
    ```text
    entree : [4]       (sommet : 4)
    sortie : [3, 2]    (sommet : 2)
    ```

    ### Question 8 (0,5 pt)

    !!! quote "Complétion de texte"
        « Le programme fonctionne toujours car il n'utilise que **l'interface** de la classe `File`, qui est la même dans les deux versions. Seule **l'implémentation** a changé, c'est-à-dire la manière dont les éléments sont stockés : **dans une liste Python** dans la première version, **dans deux piles** dans la seconde. »

    ---

    ## Partie C – Utilisation des structures

    ### Question 9 (1 pt)

    ```python
    def inverser(f):
        p = Pile()
        while not f.est_vide():
            p.empiler(f.defiler())
        resultat = File()
        while not p.est_vide():
            resultat.enfiler(p.depiler())
        return resultat
    ```

    !!! note "Remarque sur les effets de bord"
        La file d'origine `f` se retrouve vide à la fin de la fonction : cet effet de bord est explicitement prévu par la spécification.

---

# Exercice 3 : Mise au point des programmes (6 points)

??? success "Afficher la correction complète de l'Exercice 3"

    ### Question 1 (1 pt)

    La boucle `for i in range(1, len(l))` commence à l'indice 1, ignorant ainsi la toute première note.  
    L'appel `moyenne([12, 8, 10])` renvoie `(8 + 10) / 3` = **6.0** au lieu de 10.0.

    ```python
    def moyenne(notes):
        total = 0
        for note in notes:
            total = total + note
        return total / len(notes)
    ```

    *Nommage :* Le nom `l` est déconseillé car il s'assimile visuellement au chiffre `1` ou à la lettre `I`, et ne renseigne pas sur le contenu. `notes` est un nom explicite.

    ---

    ### Question 2 (1 pt)

    L'instruction `range(len(l) + 1)` tente d'accéder à l'indice `len(l)`, qui dépasse le dernier indice valide (`len(l) - 1`), provoquant une erreur `IndexError`.

    ```python
    def maximum(notes):
        m = notes[0]
        for i in range(len(notes)):
            if notes[i] > m:
                m = notes[i]
        return m
    ```

    ---

    ### Question 3 (1 pt)

    Les appels `mention(12)` et `mention(9)` renvoient tous deux `None`.

    * **Erreur 1 :** L'inégalité stricte `moy > 12` exclut la valeur 12.
    * **Erreur 2 :** L'absence d'une clause `else` finale pour gérer le cas des moyennes inférieures à 12 ("Passable").

    ```python
    def mention(moy):
        if moy >= 16:
            return "TB"
        elif moy >= 14:
            return "B"
        elif moy >= 12:
            return "AB"
        else:
            return "Passable"
    ```

    ---

    ### Question 4 (1 pt)

    L'instruction `print(notes_t1)` affiche **`[11, 16, 9]`**.

    Il s'agit d'un **effet de bord non désiré** : les listes étant des objets mutables passés par référence, la modification effectuée dans la fonction alterne directement la liste d'origine.

    *Fonction réécrite sans effet de bord (création d'une nouvelle liste) :*

    ```python
    def ajouter_bonus(notes, bonus):
        return [note + bonus for note in notes]
    ```

    ---

    ### Question 5 (0,5 pt)

    La fonction native `input()` renvoie une chaîne de caractères (`str`). L'addition entre un entier/flottant et un `str` provoque une erreur de type (`TypeError`).

    *Correction :*
    ```python
    note = float(input("Note : "))
    ```

    ---

    ### Question 6 (1,5 pt)

    ```python
    def moyenne(notes):
        """Renvoie la moyenne des nombres de la liste notes.
        
        Paramètres :
            notes (list) : Liste de nombres (int ou float).
            
        Précondition :
            notes ne doit pas être vide (len(notes) > 0).
            
        Valeur renvoyée :
            float : La moyenne calculée.
        """
        assert len(notes) > 0, "La liste de notes ne doit pas être vide"
        total = 0
        for note in notes:
            total += note
        return total / len(notes)

    # --- Tests unitaires ---
    assert moyenne([12, 8, 10]) == 10.0
    assert moyenne([15]) == 15.0

    # Test avec tolérance pour les nombres flottants
    assert abs(moyenne([0.1, 0.2]) - 0.15) < 1e-9
    ```

    !!! warning "Arithmétique des flottants"
        En binaire, $0.1$ et $0.2$ ne possèdent pas de représentation exacte en valeur finie. L'opération `0.1 + 0.2` renvoie environ `0.30000000000000004`, ce qui fait échouer l'égalité stricte `==`. Il convient donc de tester si la valeur absolue de la différence est inférieure à une tolérance $\epsilon$ donnée (ex. $10^{-9}$).
