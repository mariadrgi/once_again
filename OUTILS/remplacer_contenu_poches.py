from OUTILS.afficher_poches import afficher_poches
from OUTILS.choix_invalide import choix_invalide

def remplacer_contenu_poches(gameState : dict, objet : str, ):
    afficher_poches(gameState)
    print(
        "\nRemplacer le contenu d'une des poches ?"
        "\n1)Oui"
        "\n2)Non "
    )
    choix: str = input("Choix : ")
    choix = choix_invalide(choix, 2)
    if choix == "1":
        choix_2 : str = input("\nLaquelle ?" \
        "\n1) Gauche " \
        "\n2) Droite " \
        "\nChoix : ")
        choix_2 = choix_invalide(choix_2,2)
        if choix_2 == "1" :
            gameState['poches'][0] = objet
            afficher_poches(gameState)
            input("")
        elif choix_2 == "2" :
            gameState['poches'][1] = objet
            afficher_poches(gameState)
            input("")
    elif choix == "2" :
        input(f"Tu n'emporte pas {objet}.")