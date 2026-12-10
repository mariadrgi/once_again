from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from ASCII.ascii_horloge_matin import ascii_horloge
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import time


def page9(gameState: dict) -> int:
    res: int = -2
    ascii_horloge()
    print(
        "Tu as travaillé toute la matinée... Ton ventre te harcèle."
        "\nTu devrais regarder tes mails mais tu dois aussi rendre visite à ta mère au cimetière avant qu'il ferme alors avant tu hésites entre : \n1) aller t'acheter à manger, \n2) aller à la pharmacie pour racheter des anti-staminiques\n\n(En tapant 3, tu peux mettre tes mains dans tes poches pour savoir ce qu'il y a dedans !)"
    )
    time.sleep(2)
    print("Pour rappel tu te sens ainsi :")
    time.sleep(2)
    print(f"Fatigue --> {gameState['fatigue']}%\nEnergie --> {gameState['energie']}%")

    choix = input("Choix : ")
    choix = choix_invalide(choix, 3)

    while choix not in ("1", "2"):
        afficher_poches(gameState)
        choix = input("Choix : ")
        choix = choix_invalide(choix, 3)

    if choix == "1":
        if gameState['fatigue'] > 40:
            print("Tu te rends au Caribou City")
            input("")
            print("Tu te sens que tu as du mal à te concentrer.\nTu aurais peut être dû prendre tes vitamines ce matin..")
            input("")
            print("Ces sushis ont l'air vraiment bons !!")
            input("")
            print("Tu passes à la caisse et ne perds pas plus de temps !")
            input("")
            print("Miaaaammmm !")
            input("")
            print("Tu sens ta gorge gonfler, l'air commence à te manquer... ")
            input("")
            res = 1
            if gameState['jours'] > 0:
                ascii_dead()
                ascii_remonter_temps()
        else:
            print("Tu te rends au Caribou City")
            input("")
            print("Tu te sens en forme ! Tu as bien fait de prendre tes vitamines !")
            input("")
            print("Tu arrives au rayon des sandwichs et tu hésites entre deux sandwichs poulets crudités:\n1) l'un avec des noix et donc plus de calories\n2) l'autre sans")
            choix: str = input("Choix : ")
            choix = choix_invalide(choix, 2)
            if choix == "1":
                print("Tu passes à la caisse et ne perds pas plus de temps !")
                input("")
                print("Miaaaammmm !")
                input("")
                print("Tu sens ta gorge gonfler et tu manques d'air..")
                res = 1
                if gameState['jours'] > 0:
                    ascii_dead()
                    ascii_remonter_temps()
            elif choix == "2":
                print("Tu passes à la caisse et ne perds pas plus de temps !")
                input("")
                print("Miaaaammmm !")
                input("")
                gameState['energie'] += 20
                print(f"Ça fait du bien !!\nEnergie --> {gameState['energie']}%")
                input("")
                print("Rendons nous maintenant au cimetière...")
                input("")
                res = 10
    elif choix == "2":
        res = 12
    return res