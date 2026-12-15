from OUTILS.choix_invalide import choix_invalide
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import time

# Trajet aéroport avec voiture bêlier


def page22(gameState: dict) -> int:
    res: int = -2
    input("Tu roules depuis une trentaine de minutes mais..")
    input("Cela fais bien aussi une vingtaine de minutes qu'un pickup rouge te colle le pare-choc arrière..")
    input("Avec toute cette histoire tu commences à devenir très parano.. Surtout quand tu es incapable de voir le conducteur à cause du pare-brise teinté..")
    input("N'est-ce pas illégal ??")
    input("Bref, au moment où tu commences à paniquer, le pickup ralentit enfin et te laisse de l'espace !")
    input("Oufff ! Tu peux enfin souffler !")
    input("La route est, à ce moment, bordée de maison avec de grandes haies les séparant.")
    input("Quand, au moment où tu t'y attends le moins, une voiture déboulle à toute vitesse en venant de derrière une de ces haies à droite !")
    if gameState["fatigue"] > 70:
        input("Tout va si vite ! Tu n'es pas au top de ta forme et tu n'arrives pas à esquiver le véhicule !")
        input("Tu as à peine le temps de remarquer que le voiture ne possède pas de conducteur que ton crâne s'écrase contre l'air bag..")
        input("Tout est noir. Tu es dans le gaz complet.")
        input("Tu entends ta vitre se briser..")
        input("Tu sens une douleur vive sous ta gorge..")
        if gameState["jours"] > 0:
            ascii_dead()
            ascii_remonter_temps()
        res = 1
    else:
        input("Tu es en forme et tu perviens à esquiver le vehicule de justesse !!")
        input("Dans ton rétroviseur central tu regardes la voiture finir sa course dans la maison de l'autre côté de la route.")
        input("Tu remarques que le pickup rouge est déjà à l'arret 50 mètres avant l' ''accident''.")
        input("Quelqu'un en a décidément après toi !")
        input("Tu enfonces ton pied droit direction l'aéroport !")
        res = 25
    return res