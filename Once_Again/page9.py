from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from ASCII.ascii_horloge import ascii_horloge
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import time

def page9(gameState: dict) -> int:
    res : int = -2
    ascii_horloge()
    print("Tu as travaillé toute la matinée... Ton ventre te harcèle." \
    "Tu devrais regarder tes mails mais tu dois aussi rendre visite à ta mère au cimetière avant qu'il ferme alors avant tu hésites entre : \n1) aller t'acheter à manger, \n2) aller à la pharmacie pour racheter des anti-staminiques\n\n(En tapant 3, tu peux mettre tes mains dans tes poches pour savoir ce qu'il y a dedans !)")
    time.sleep(3)
    print("Pour rappel tu te sens ainsi :")
    time.sleep(1)
    print(f"Fatigue --> {gameState['fatigue']}%\nEnergie --> {gameState['energie']}%")
    choix=input("Choix : ")
    choix_invalide(choix,3)
    while choix not in ("1","2") :
        afficher_poches(gameState)
        choix=input("Choix : ")
        choix_invalide(choix,3)
    if choix =="1" :
        if gameState['fatigue'] > 40 :
            print("Tu te rends au Caribou City")
            time.sleep(1)
            print("Tu te sens que tu as du mal à te concentrer.\nTu aurais peut être dû prendre tes vitamines ce matin..")
            time.sleep(2)
            print("Ces sushis ont l'air vraiment bons !!")
            time.sleep(2)
            print("Tu passes à la caisse et ne perds pas plus de remonter_temps !")
            time.sleep(1.5)
            print("Miaaaammmm !")
            print("Tu sens ta gorge gonfler, l'air commence à te manquer... " )
            res = 1
            ascii_dead()
            ascii_remonter_temps()
        else : 
            print("Tu te rends au Caribou City")
            time.sleep(1)
            print("Tu te sens en forme ! Tu as bien fait de prendre tes vitamines !")
            time.sleep(1)
            print("Tu arrives au rayon des sandwichs et tu hésites entre deux sandwichs poulets crudités:\n1) l'un avec des noix et donc plus de calories\n2) l'autre sans")
            choix : str = input("Choix : ")
            choix_invalide(choix,2)
            if choix == "1" :
                print("Tu passes à la caisse et ne perds pas plus de temps !")
                time.sleep(0.5)
                print("Miaaaammmm !")
                res = 1
                ascii_dead()
                ascii_remonter_temps()
            elif choix== "2" :
                print("Tu passes à la caisse et ne perds pas plus de temps !")
                time.sleep(0.5)
                print("Miaaaammmm !")
                time.sleep(0.5)
                gameState['energie'] += 20
                print(f"Ça fait du bien !!\nEnergie --> {gameState['energie']}%")
                time.sleep(2)
                print("Rendons nous maintenant au cimetière...")
                res=10
    elif choix == "2" :
        print("Sur la route pour la pharmacie tu te rends compte que tu manques d'argent...")
        time.sleep(1)
        print("Et tes anti-staminiques ne sont pas remboursés par la Sécurité Sociale !")
        time.sleep(1)
        print("Il va falloir négocier...")
        res = 12
    return res





        





    


    