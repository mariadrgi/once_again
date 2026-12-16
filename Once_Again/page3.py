from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
from ASCII.ascii_camion import jouer_face_a_face

# Tuto : mort accident de la route 

def page3(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu

    input(
        "Tu sors de chez toi rapidement et démarres en trombe pour oser espérer arriver à l'heure au travail, \nmais tu es fatigué.e, si fatigué.e..."
        "Tu roules largement au-delà de la vitesse autorisée, mais tant pis !!"
    )
    input("Et ce camion, pourquoi ne reste-t-il pas dans sa voie ??")
    input("Mais que faire, tu dois accélérer ? Freiner ? Pourquoi ne ralentit-il pas..")
    jouer_face_a_face()
    ascii_dead()
    ascii_remonter_temps()
    res = 1

    return res