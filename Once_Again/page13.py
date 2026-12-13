from OUTILS.choix_invalide import choix_invalide
from OUTILS.poches_libres import poches_libres
from OUTILS.afficher_poches import afficher_poches
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
from OUTILS.cadenas import cadenas 
def page13(gameState: dict) -> int:
    res :int = -2
    print ("Tu commences à déguster le délicieux plat que tu avais ramené de chez toi pour le déjeuner. ")
    input("")
    print(" Mais, que vois tu là... Des cacahuètes ?? Dans des lasagnes ??")
    input("")
    if gameState["anti staminique"] == True :
        print ("Ouf, tu te rappelles avoir pris tes antistaminiques ce matin, donc la mort, c'est pas pour tout de suite !")
        input("")
        print( " Malgré tout, ça t'a coupé l'appétit... Tu as besoin de te changer les idées...")
        input("")
        print ("Tu constates que ton énergie en a pris un coup:")
        input("")
        gameState["energie"] -= 20
        print (f"Ton énergie est maintenant à {gameState["energie"]} %. Veux tu tenter d'en récupérer un peu en allant checher une boisson énergétique ?")
        input("")

        print ("1) Oui  2) Non")
        c : str = input("Choix> ")
        choix_invalide(c, 2)
        if c == 1:
            cadenas()

            # finir cadenas 
        input("")
        print (" Tu hésites entre rendre visite à ta maman ou aller voir que tout se passe bien chez papa pendant son absence...")
        input("")
        print("1) cimetière  2) maison de ton père")
        choix : str = input("Choix >")
        choix_invalide(choix, 2)
        if choix == 1 :
            res = 16
        elif choix == 2:
            res =11

    else : 
        print("Aie aie aie, on a oublié ses antistaminiques ?? ")
        input("")
        print("Il faut maintenant que tu en assumes les conséquences ...")
        input("")
        print(" Mais, pendant que ta gorge gonfle et que ta vision se trouble, tu essayes de comprendre comment des cacahuètes ont bien pu atterir ici...")
        res = 1
        ascii_dead()
        ascii_remonter_temps()
    return res 
