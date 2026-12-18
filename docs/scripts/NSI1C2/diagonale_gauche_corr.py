def ligne_pleine(n):
    """ Renvoie une ligne de n cases pleines. Précondition : n >= 1 """
    assert n >= 1
    return 'X ' * n

def ligne_creuse(n):
    """ Renvoie une ligne de n cases, pleines aux deux extrémités. Précondition : n >= 2 """
    assert n >= 2
    return 'X ' + '  ' * (n-2) + 'X '

def ligne_bord_droit(n):
    """ Renvoie une ligne de n cases vides, sauf la dernière. Précondition : n >= 1"""
    assert n >= 1
    return '  '*(n-1) + 'X '

def diagonale_gauche(c):
    """ Renvoie une chaîne correspondant à un carré et sa diagonale gauche
    Précondition : c >= 2
    """
    figure = ligne_pleine(c) + '\n' # ligne 0
    for i in range(1, c-1): # lignes 1 à c-2 inclus
        figure = figure + ligne_creuse(i+1) + ligne_bord_droit(c-i-1) + '\n'
    figure = figure + ligne_pleine(c) # ligne c-1
    return figure