import time
from OUTILS.empocher import empocher


def page5(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu
    print(
        "Tu dors profondément... Tu es soudainement pris d'un malaise profond..."
        "Tu te jettes sur ton réveil :"
    )
    time.sleep(3)
    print("7h07 !!!!!!")
    time.sleep(2)

    ancienne_fatigue = gameState["fatigue"]
    gameState["fatigue"] -= 2
    print(
        "Tu soupires... Tu te lèves et... ''hhhaaa'' Tu te sens beaucoup mieux !!!",
        f"Bonne nouvelle : ta fatigue a baissé de {ancienne_fatigue} à {gameState['fatigue']}",
        "Tu descends dans la cuisine en vitesse et tu te souviens que tu as des plats dans le congélateur que ton père t'avait cuisiné avant de partir.\nQuel homme attentionné !",
    )

    choix: str = input("En emmener un au travail ? \n 1) Oui, 2) Non ")
    while choix not in ("1", "2", "1)", "2)"):
        print("Choix invalide")
        choix = input("En emmener un au travail ? \n 1) Oui, 2) Non ")

    if choix == "1":
        print(
            "Tu dois donc emporter une cuillère dans ta poche..",
            f"Vos poches : Poche 1 --> {gameState['poches'][0]} et Poche 2 --> {gameState['poches'][1]}",
        )
        place = empocher(gameState)

        if place != 0:
            choix_continuer: str = input(
                "Veux-tu continuer ou partir sans le plat ? 1) Continuer, 2) Partir "
            )
            while choix_continuer not in ("1", "2", "1)", "2)"):
                print("Choix invalide")
                choix_continuer = input(
                    "Veux-tu continuer ou partir sans le plat ? 1) Continuer, 2) Partir "
                )

            if choix_continuer == "1" and place == 1:
                gameState["poches"][0] = "une cuillère"
                print(f"Votre poche gauche contient {gameState['poches'][0]}.")
                print("Tu prends la route du travail..")
                res = 8
            elif choix_continuer == "1" and place == 2:
                gameState["poches"][1] = "une cuillère"
                print(f"Votre poche droite contient {gameState['poches'][1]}.")
                print("Tu prends la route du travail..")
                res = 8
            elif choix_continuer == "2":
                print("Tu prends la route du travail..")
                res = 8

    elif choix == "2":
        print("Tu prends la route du travail..")
        res = 8

    return res
        
      
                
                
            
                
                
