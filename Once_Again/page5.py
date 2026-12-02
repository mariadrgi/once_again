import time
from OUTILS.combat import empocher
def page5(gameState: dict) -> int:
    res: int = -2        # par défaut : cas non prévu
    print("Tu dors profondément... Tu es soudainement pris d'un malaise profond..."
          "Tu te jettes sur ton réveil :")
    time.sleep(3)
    print("7h07 !!!!!!")
    gameState("fatigue") == 0
    time.sleep(2)
    print("Tu soupires... Tu te lèves et... ''hhhaaa'' Tu te sens beaucoup mieux !!!"
          f"Bonne nouvelle : ta fatigue a baissé de 5 à {gameState['fatigue']}"
          "Tu descends dans la cuisine en vitesse et tu te souviens que tu as des plats que ton père t'avait cuisiné avant de partir.")
    choix : str = input("En emmener un au travail ? "
                        "1) Oui, 2) Non ")
    continuer=True
    if choix == "1":
        print("Tu dois donc emporter une cuillère dans ta poche.."
              f"Vos poches : Poche 1 --> {gameState['poches'[1]]} et Poche 2 --> {gameState['poches'[2]]}")
        empocher(gameState)
        if empocher(gameState) != 0  :
            choix_continuer : str =input("Voulez vous continer ou partir sans le plat ? 1) Continuer, 2) Partir")
            if choix_continuer == "1" and empocher(gameState) == 1 :
                gameState['poches'[1]] = "une cuillère"
                print(f"Votre poche gauche contient {gameState['poches'[1]]}.")
            elif choix_continuer == "1" and empocher(gameState) == 2 :
                gameState['poches'[2]] = "une cuillère"
                print(f"Votre poche gauche contient {gameState['poches'[1]]}.")
            elif choix_continuer == "2":
                
            
                
                
