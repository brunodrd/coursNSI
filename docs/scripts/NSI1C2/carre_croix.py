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
    
    figure = ... + '\n' # 1re ligne
    for i in range(c-2):
        if i != ((c-3) // 2):
            figure = ...
        else:
            figure = ...
    figure = ... # dernière ligne
    return figure