**Commentaires**  

Le système est composé de pièces $\left[1,\cdots p_i, \cdots ,p_{max}\right]$.  

On part de l'hypothèse où on sait rendre de façon optimale toutes les valeurs strictement inférieures à `somme`. Pour rendre `somme`, il faut au moins une pièce, à prendre parmi les pièces disponibles du système monétaire. Une fois cette pièce choisie, la somme restante est inférieure (*strictement*) à `somme`, donc on sait la rendre de façon optimale. Il suffit d'essayer toutes possibilités parmi les pièces du système proposé:  

$nb\_ piece[somme]=1+min(nb\_piece[somme-p_i]$ pour $p_i\in \left[1\cdots p_{max}\right]$
