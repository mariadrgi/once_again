from OUTILS.poches_libres import poches_libres
from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from ASCII.ascii_reveil import jouer_reveil_7h07
from ASCII.ascii_horloge_matin import ascii_horloge

# Réveil après s'être rendormi.

def page5(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu
    input(
        "Tu dors profondément... Tu es soudainement pris d'un malaise profond..."
        "Tu te jettes sur ton réveil :"
    )
    jouer_reveil_7h07()

    ancienne_fatigue: int = gameState["fatigue"]
    gameState["fatigue"] -= 10
    print(
        "Tu soupires... Tu te lèves et... ''hhhaaa'' Tu te sens beaucoup mieux !!!",
        f"\nBonne nouvelle : ta fatigue a baissé de {ancienne_fatigue}% à {gameState['fatigue']}%",
        "\nTu descends dans la cuisine en vitesse et \ntu te souviens que tu as des plats dans le congélateur qui t'ont été livrés par erreur la semaine dernière !",
    )

    choix: str = input("En emmener un au travail ? \n1) Oui \n2) Non \nChoix : ")
    choix = choix_invalide(choix, 2)

    if choix == "1":
        input("Tu dois donc emporter une cuillère dans ta poche..")
        afficher_poches(gameState)
        place: int = poches_libres(gameState)

        if place != 0:
            res=8
            choix_continuer: str = input(
                "Veux-tu continuer ou partir sans le plat ? " \
                "\n1) Continuer " \
                "\n2) Partir" \
                "\nChoix : "
            )
            choix_continuer = choix_invalide(choix_continuer, 2)

            if choix_continuer == "1" and place == 1:
                gameState["poches"][0] = "une cuillère"
                input(f"Votre poche gauche contient {gameState['poches'][0]}.")
                input("Tu dois également emporter tes clés de voiture.")
                place_cles: int = poches_libres(gameState)
                if place_cles != 0:
                    gameState["poches"][place_cles - 1] = "les clés de voiture"
                input("Tu prends tes clés de voiture et direction le travail..")
                
            elif choix_continuer == "1" and place == 2:
                gameState["poches"][1] = "une cuillère"
                input(f"Votre poche droite contient {gameState['poches'][1]}.")
                input("Tu dois également emporter tes clés de voiture.")
                place_cles = poches_libres(gameState)
                if place_cles != 0:
                    gameState["poches"][place_cles - 1] = "les clés de voiture"
                input("Tu prends tes clés de voiture et direction le travail..")
                
            elif choix_continuer == "2":
                input("Tu prends tes clés de voiture et direction le travail..")
                
            ascii_horloge()

    elif choix == "2":
        input("Tu prends tes clés de voiture et direction le travail..")
        place_cles = poches_libres(gameState)
        if place_cles != 0:
            gameState["poches"][place_cles - 1] = "les clés de voiture"
        res = 9

    return res