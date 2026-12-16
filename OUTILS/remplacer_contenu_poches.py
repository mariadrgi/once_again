from OUTILS.afficher_poches import afficher_poches
from OUTILS.choix_invalide import choix_invalide

# Fonction qui gère le cas où les poches sont déjà pleines.

def remplacer_contenu_poches(gameState : dict, objet : str, ):
    afficher_poches(gameState)
    choix: str = input(
        "\nRemplacer le contenu d'une des poches ?"
        "\n1)Oui"
        "\n2)Non "
        "\nChoix : ")
    choix = choix_invalide(choix, 2)
    if choix == "1":
        choix_2 : str = input("\nLaquelle ?" \
        "\n1) Gauche " \
        "\n2) Droite " \
        "\nChoix : ")
        choix_2 = choix_invalide(choix_2,2)
        if choix_2 == "1" :
            if gameState['poches'][0]=="les clés de voiture" :
                input("C'est plus risqué mais tu laisseras tes clés dans la voiture..")
            gameState['poches'][0] = objet
            afficher_poches(gameState)
            input("")

        elif choix_2 == "2" :
            if gameState['poches'][1]=="les clés de voiture" :
                input("C'est plus risqué mais tu laisseras tes clés dans la voiture..")
            gameState['poches'][1] = objet
            afficher_poches(gameState)
            input("")
    elif choix == "2" :
        input(f"Tu n'emporte pas {objet}.")