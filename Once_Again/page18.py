from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from ASCII.ascii_horloge_aprem import ascii_horloge
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps

# Entrée de la maison

def page18(gameState: dict) -> int:
    res: int = -2   
    print("Tu entres et directement l'odeur de ton enfance te rempli les poumons.")
    input("")
    print("Ça faisait si longtemps !")
    input("")
    print("Mais malgré tout, une tension pesante reigne dans la vieille demeure.")
    input("")
    print("Tu remarques un petit pot sur le meuble de l'entrée")
    input("")
    afficher_poches(gameState)
    input("")
    print("Veux-tu :" \
    "\n1) y vider ta poche 1 ?" \
    "\n2) y vider ta poche 2 ?" \
    "\n3) tout garder par sécurité")
    choix : str = input("Choix : ")
    choix=choix_invalide(choix,3)
    if choix == "1" or choix == "2" :
        numéro_poche : int = int(choix)-1
        gameState["meuble_entrée"].append(gameState["poches"][numéro_poche])
        input("")
        print(f"Le meuble contient {gameState['meuble_entrée']}.")
        input("")
        afficher_poches(gameState)
    else :
        print("Espérons que tu ais de la place si tu veux récupérer un/des objet/s..")
    input("")
    print("Le silence est presque pesant..")
    input("")
    print("Il est soudain rompu par un léger grincement..")
    input("")
    print("Exactement le même grincement que celui que tu faisais dans le couloir à l'étage, en haut des escaliers, quand tu allais discrètement aux toilettes.")
    input("")
    print("Un frisson glaçant te parcours le dos.. Des cambrioleurs ?")
    input("")
    print("Veux-tu :" \
    "\n1) monter les escaliers ?" \
    "\n2) continuer d'avancer dans la maison, vers la cuisine ?")
    choix : str = input("\nChoix : ")
    choix = choix_invalide(choix,1)
    if choix == "1" :
        res = 20
    elif choix == "2" :
        res = 21
    return res
    

    