from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from ASCII.ascii_horloge_aprem import ascii_horloge
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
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
        contenu : int = int(choix)
        gameState["meuble_page18"].append(gameState["poches"][0])
        afficher_poches(gameState)
        input("")
        print(f"Le meuble contient {gameState['meuble_page18']}.")
        

    