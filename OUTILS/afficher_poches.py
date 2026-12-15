"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import poches_libres
"""


def afficher_poches(gameState: dict) -> None:
    print(f"Vos poches : Poche 1 --> {gameState['poches'][0]} et Poche 2 --> {gameState['poches'][1]}")