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


def carre_croix(c):
    """
    Renvoie une chaîne de caractères correspondant à un carré de côté c avec une 
    croix à l'intérieur.
    """
    assert c%2 == 1, "c doit être impair"
    
    figure = ligne_pleine(c) + '\n' # 1re ligne
    for i in range(c-2):
        if i != ((c-3) // 2):
            figure = figure + ligne_creuse((c+1) // 2) + ligne_bord_droit((c-1) // 2) + '\n'
        else:
            figure = figure + ligne_pleine(c) + '\n' # ligne du milieu particulière: que des'X'
    figure = figure + ligne_pleine(c) # dernière ligne
    return figure