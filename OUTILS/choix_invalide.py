"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import poches_libres
"""


def choix_invalide(choix: str, nombre_de_rep_poss: int) -> str:
    valides = {str(i) for i in range(1, nombre_de_rep_poss + 1)}
    while choix not in valides:
        print("Choix invalide")
        choix = input("Nouveau choix : ")
    return choix