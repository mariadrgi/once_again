from OUTILS.choix_invalide import choix_invalide
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
from OUTILS.cadenas import cadenas

# Dégustation plat empoisonné.

def page13(gameState: dict) -> int:
    res: int = -2
    input("Tu commences à déguster le délicieux plat que tu avais ramené de chez toi pour le déjeuner. ")
    input("Mais, que vois tu là.. Des cacahuètes ?? Dans des lasagnes ??")
    if gameState["anti staminique"] == True:
        input("Ouf, tu te rappelles avoir pris tes antistaminiques ce matin, donc la mort, c'est pas pour tout de suite !")
        input("Malgré tout, ça t'a coupé l'appétit... Tu as besoin de te changer les idées..")
        input("Tu constates que ton énergie en a pris un coup :")
        gameState["energie"] -= 20
        input(f"Ton énergie est maintenant à {gameState['energie']}%. \nVeux tu tenter d'en récupérer un peu en allant checher une boisson énergétique ?")

        print("1) Oui  \n2) Non")
        c: str = input("Choix : ")
        c = choix_invalide(c, 2)
        if c == "1":
            input("Tu te dirige vers le bureau de tout collègue : Il travaille toujours avec une Monster sur son bureau..")
            input("Tu arrives devant son frigo : un cadena.")
            cadenas_debloque : bool = cadenas()
            if cadenas_debloque :
                input("Tu ne t'es pas trompé.e : une vraie caverne d'Alibaba !")
                ancienne_energie = gameState["energie"]
                input("Tu saisis la canette et la bois cul sec.")
                input(f"Ton énergie passe de {ancienne_energie} à {gameState["energie"]} !")
            else :
                input("Tampis ! Ne restes pas là, il ne faudrait pas se faire prendre..")
        else :
            input("Bon, toujours aussi courageux..")

        input("À présent tu hésites entre rendre visite à ta maman ou aller voir que tout se passe bien chez papa pendant son absence...")
        print("1) cimetière  2) maison de ton père")
        choix: str = input("Choix : ")
        choix = choix_invalide(choix, 2)
        if choix == "1":
            res = 16
        elif choix == "2":
            res = 11

    else:
        input("Aie aie aie, on a oublié ses antistaminiques ?? ")
        input("Il faut maintenant que tu en assumes les conséquences..")
        print("Mais, pendant que ta gorge gonfle et que ta vision se trouble, tu essayes de comprendre comment des cacahuètes ont bien pu atterir ici...")
        res = 1
        if gameState["jours"] > 0:
            ascii_dead()
            ascii_remonter_temps()
    return res