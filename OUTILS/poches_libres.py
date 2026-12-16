"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import poches_libres
"""


def poches_libres(gameState: dict) -> int:
    res=1
    if gameState ['poches'][0] != "vide" and  gameState ['poches'][1] != "vide" :
        res=0
        print("Tes poches sont pleines !!")
    elif gameState ['poches'][0] != "vide" and  gameState ['poches'][1] == "vide" :
        res=2
        print("Tu as de la place pour cet objet dans la poche droite !")
    else :
        print("Tu as de la place pour cette objet dans la poche gauche !")
    return res
# 0 = aucune poche de libre
# 1 = au moins la poche gauche de libre 
# 2 = au moins la poche droite de libre
   