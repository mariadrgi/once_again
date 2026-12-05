"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import empocher
"""


def choix_invalide(choix : str, nombre_de_rep_poss : int) ->None:
    i=0
    while choix not in (str(i) for i in range(1,nombre_de_rep_poss+1)):
        print("Choix invalide")
        choix=input("Nouveau choix :")