import time
def page8(gameState: dict) -> int:
    res: int = -2        # par défaut : cas non prévu
    print("Tu dors profondément... Tu es soudainement pris d'un malaise profond..."
          "Tu te jettes sur ton réveil :")
    time.sleep(3)
    print("7h07 !!!!!!")
    gameState("fatigue") == 0
    print("Tu soupires... Tu te lèves et... ''hhhaaa'' Tu te sens beaucoup mieux !!!"
          f"Bonne nouvelle : ta fatigue a baissé de 5 à {gameState['fatigue']}")