from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from ASCII.ascii_horloge_matin import ascii_horloge
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
from ASCII.ascii_barre_cereales import jouer_derriere_les_yeux
import time

# Pause du midi sans avoir de plat.

def page9(gameState: dict) -> int:
    res: int = -2
    ascii_horloge()
    print(
        "Tu as travaillé toute la matinée.. Ton ventre te harcèle."
        "\nTu devrais regarder tes mails mais tu dois aussi rendre visite à ta mère au cimetière avant qu'il ferme. \nAlors avant tu hésites entre : \n1) aller t'acheter à manger, \n2) aller à la pharmacie pour racheter des anti-staminiques\n\n(En tapant 3, tu peux mettre tes mains dans tes poches pour savoir ce qu'il y a dedans !)"
    )
    time.sleep(2)
    print("Pour rappel tu te sens ainsi :")
    time.sleep(2)
    print(f"Fatigue --> {gameState['fatigue']}%\nEnergie --> {gameState['energie']}%")

    choix: str = input("Choix : ")
    choix = choix_invalide(choix, 3)

    while choix not in ("1", "2"):
        afficher_poches(gameState)
        choix = input("Choix : ")
        choix = choix_invalide(choix, 3)

    if choix == "1":
        if gameState["fatigue"] > 40:
            input("Tu te rends au Caribou City")
            input("Tu te sens que tu as du mal à te concentrer.\nTu aurais peut être dû prendre tes vitamines ce matin..")
            input("Ces sushis ont l'air vraiment bons !!")
            input("Tu passes à la caisse et ne perds pas plus de temps !")
            input("Miaaaammmm !")
            input("Tu sens ta gorge gonfler, l'air commence à te manquer... ")
            jouer_derriere_les_yeux()
            res = 1
            if gameState["jours"] > 0:
                ascii_dead()
                ascii_remonter_temps()
        else:
            input("Tu te rends au Caribou City")
            input("Tu te sens en forme ! Tu as bien fait de prendre tes vitamines !")
            print("Tu arrives au rayon des sandwichs et tu hésites entre deux sandwichs poulets crudités:\n1) l'un avec des noix et donc plus de calories\n2) l'autre sans")
            choix = input("Choix : ")
            choix = choix_invalide(choix, 2)
            if choix == "1":
                input("Tu passes à la caisse et ne perds pas plus de temps !")
                input("Miaaaammmm !")
                input("Tu sens ta gorge gonfler et tu manques d'air..")
                res = 1
                jouer_derriere_les_yeux()
                if gameState["jours"] > 0:
                    ascii_dead()
                    ascii_remonter_temps()
            elif choix == "2":
                input("Tu passes à la caisse et ne perds pas plus de temps !")
                input("Miaaaammmm !")
                gameState["energie"] += 20
                input(f"Ça fait du bien !!\nEnergie --> {gameState['energie']}%")
                input("Rendons nous maintenant au cimetière...")
                res = 10
    elif choix == "2":
        res = 12
    return res