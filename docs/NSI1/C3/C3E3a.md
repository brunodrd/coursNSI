# ✏️ Exercices Nombres à virgule et flottants (Série 1)

!!! abstract "Repères"

    Cours associé : [Coder un nombre réel : les flottants](C3C3.md).

    Exercices 1 à 3 : automatismes, pour tous. Exercices 4 à 6 : raisonner. Exercices 7 à 9 : programmer. Les exercices marqués d'une ⭐ sont des prolongements, pour ceux qui ont terminé.

    Durée : deux heures. Les exercices 1 à 5 se font **d'abord à la main**, puis on vérifie sur machine. Les exercices 6 à 11 se font sur machine, avec le fichier [`flottants_tp.py`](code/flottants_tp.py).

    Rappel : dans le texte, on écrit $0{,}1$ ; en Python, on écrit `0.1`.

## Exercice 1 – Du binaire au décimal

Donnez la valeur décimale de chacun des nombres suivants, en faisant apparaître les puissances de 2.

* $11{,}01_2$
* $0{,}101_2$
* $1010{,}0011_2$

## Exercice 2 – Du décimal au binaire

Écrivez en binaire les nombres suivants. Présentez les calculs de la partie fractionnaire dans un tableau, comme dans le cours (section 1.2), puis vérifiez votre résultat en le reconvertissant en décimal.

* $0{,}375$
* $12{,}8125$
* $5{,}0625$

## Exercice 3 – Une écriture qui ne s'arrête pas

1. Appliquez la méthode du cours à $0{,}6$. Au bout de combien d'étapes retrouve-t-on une partie fractionnaire déjà rencontrée ? Écrivez $0{,}6$ en binaire en faisant apparaître le bloc qui se répète.
2. Même question pour $\dfrac{2}{3}$ (calculez avec des fractions : $2 \times \dfrac{2}{3} = \dfrac{4}{3}$, etc.).
3. On ne garde que les 8 premiers chiffres après la virgule de l'écriture binaire de $\dfrac{2}{3}$. Quelle valeur décimale obtient-on ? Calculez l'erreur commise.
4. Vérifiez les questions 1 et 2 avec la fonction `bits_fraction` du fichier `flottants_tp.py`.

## Exercice 4 – Finie ou infinie ?

Sans poser la méthode du cours, dites si chaque nombre a une écriture binaire finie ou infinie. Justifiez avec la propriété du cours (section 1.3), en écrivant le nombre sous forme de fraction.

* $0{,}75$
* $0{,}2$
* $\dfrac{3}{8}$
* $\dfrac{7}{12}$
* $0{,}0625$
* $1{,}5$
* $0{,}3$

## Exercice 5 – Vrai ou faux ?

Justifiez chaque réponse, au besoin par un contre-exemple.

1. Un nombre qui a une écriture décimale finie a aussi une écriture binaire finie.
2. Un nombre qui a une écriture binaire finie a aussi une écriture décimale finie. *Indication : $\dfrac{1}{2} = \dfrac{5}{10}$ et $\dfrac{1}{4} = \dfrac{25}{100}$.*
3. Le flottant `0.5` est exactement égal à $\dfrac{1}{2}$.
4. Quand on garde davantage de chiffres après la virgule, l'erreur commise en coupant l'écriture binaire n'augmente jamais.
5. Pour trois flottants `a`, `b` et `c`, `(a + b) + c` et `a + (b + c)` donnent toujours le même résultat.

## Exercice 6 – Prévoir, puis vérifier

1. **Sans machine**, prévoyez si chaque test vaut `True` ou `False`. Aidez-vous de l'exercice 4 : quels nombres sont représentés exactement ?

    ```python
    0.5 + 0.25 == 0.75
    0.1 + 0.1 + 0.1 == 0.3
    1/4 + 1/4 == 0.5
    0.75 - 0.5 == 0.25
    0.3 - 0.1 == 0.2
    ```

2. Vérifiez dans la console. Énoncez une règle qui explique vos résultats.

## Exercice 7 – Programmer la conversion binaire vers décimal

Dans le fichier `flottants_tp.py`, complétez la fonction `valeur_binaire(ecriture)` en respectant sa spécification (docstring). Elle renvoie la valeur d'une écriture binaire avec une virgule éventuelle : `valeur_binaire("101,1101")` renvoie `5.8125`.

1. Écrivez la fonction sans utiliser `int(chaine, 2)`.
2. Complétez `test_valeur_binaire` avec les nombres de l'exercice 1, puis lancez les tests.

??? tip "Coup de pouce pour `valeur_binaire`"

    La méthode `split(",")` coupe une chaîne au niveau de la virgule : `"101,1101".split(",")` renvoie `['101', '1101']`. Pour la partie fractionnaire, partez d'un poids égal à `0.5` et divisez-le par 2 à chaque chiffre.

## Exercice 8 – Une boucle qui ne s'arrête pas

Un élève veut afficher $0{,}1$ ; $0{,}2$ ; … ; $1$. Il écrit :

```python
x = 0
while x != 1:
    x = x + 0.1
    print(x)
```

**N'exécutez pas ce programme tel quel.**

1. Exécutez la fonction `boucle_protegee` du fichier, qui fait la même chose mais s'arrête après 15 tours. Quelles valeurs prend `x` ? Expliquez pourquoi la boucle de l'élève ne s'arrêterait jamais.
2. Chaque addition est arrondie, et les erreurs s'accumulent. On s'intéresse aux dix premiers tours. À partir de quel tour les valeurs affichées s'écartent-elles toutes des valeurs attendues ?
3. Complétez la fonction `boucle_corrigee`, qui affiche les dix valeurs attendues puis s'arrête. Proposez une solution sans test d'égalité entre flottants.

## Exercice 9 – Comparer avec une tolérance

1. Complétez la fonction `presque_egal(a, b, tolerance)`, qui renvoie `True` si l'écart entre `a` et `b` est strictement inférieur à `tolerance`. La valeur par défaut de `tolerance` est `1e-9`. Lancez les tests.
2. Pour aller plus loin : calculez `presque_egal(1e20, 1e20 + 1e5)` et `presque_egal(1e-12, 2e-12)`. Ces résultats sont-ils raisonnables ? Comparez avec `math.isclose`, qui tient compte de la taille des nombres comparés. Pourquoi une tolérance fixe ne convient-elle pas à tous les nombres ?

## ⭐ Exercice 10 – Reconnaître une écriture finie

Complétez la fonction `ecriture_finie(p, q)`, qui renvoie `True` si le nombre $\dfrac{p}{q}$ a une écriture binaire finie.

1. Rendez d'abord la fraction irréductible : la fonction `math.gcd(p, q)` renvoie le plus grand diviseur commun de `p` et `q`.
2. Appliquez ensuite la propriété du cours : que doit-on vérifier sur le dénominateur ?
3. Complétez `test_ecriture_finie` avec les nombres de l'exercice 4, puis lancez les tests.

## ⭐ Exercice 11 – Compter de l'argent

Une caisse enregistre un million de ventes à $0{,}10$ €.

1. Exécutez `total_euros(1_000_000)`. Quel total obtient-on ? Quel total devrait-on obtenir ?
2. Complétez `total_centimes(n)`, qui fait le même calcul en centimes, avec des entiers. Comparez.
3. Expliquez pourquoi les logiciels de comptabilité calculent en centimes plutôt qu'en euros.

Pour aller plus loin, le [problème du système Patriot](C3E3.md) montre les conséquences réelles d'une erreur d'arrondi sur $0{,}1$.
