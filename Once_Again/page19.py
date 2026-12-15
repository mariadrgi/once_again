from OUTILS.choix_invalide import choix_invalide
from OUTILS.empocher_clés_maison import empocher_clés_maison
from ASCII.ascii_horloge_aprem import ascii_horloge
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps

# Recherche de la clé


def page19(gameState: dict) -> int:
    res: int = -2
    ascii_horloge()
    ancienne_fatigue: str = str(gameState["fatigue"])
    ancienne_energie: str = str(gameState["energie"])
    gameState["fatigue"] += 20
    gameState["energie"] -= 20
    input(
        "Cela fait maintenant 1h que tu cherches dans relâche et tu commences à fatiguer.. "
        "Quand tu te souviens que ton père laissait toujours une échelle derrière la maison pour passer par la fenêtre de l'étage qui ne ferme pas, au cas où.."
    )
    input(
        "Tu te sens ainsi :"
        f"\n\nFatigue : {ancienne_fatigue}% --> {gameState['fatigue']}%"
        f"\nEnergie : {ancienne_energie}% --> {gameState['energie']}%"
    )
    print(
        "Veux-tu :"
        "\n1) Continuer à chercher la clé ?"
        "\n2) Rentrer en prenant l'échelle ?"
    )
    choix: str = input("Choix : ")
    choix = choix_invalide(choix, 2)
    if choix == "1":
        input("Au bout de 5 minutes tu soulèves enfin un pot de fleur et trouves enfin ces grosses clés !!")
        empocher_clés_maison(gameState)
        ancienne_fatigue = str(gameState["fatigue"])
        ancienne_energie = str(gameState["energie"])
        gameState["fatigue"] += 10
        gameState["energie"] -= 10
        input(
            "Tu as perdu beaucoup d'énergie et tu te sens ainsi :"
            f"\n\nFatigue : {ancienne_fatigue}% --> {gameState['fatigue']}%"
            f"\nEnergie : {ancienne_energie}% --> {gameState['energie']}%"
        )
        res = 18
    elif choix == "2":
        res = 24
    return res