from OUTILS.choix_invalide import choix_invalide
from OUTILS.jeu_serrure import jeu_serrure
from ASCII.ascii_horloge_aprem import ascii_horloge
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import random
# Cuisine

def page21(gameState: dict) -> int:
    res: int = -2
    print("Tu t'avances vers la cuisine qui se situe en face de l'entrée.")
    input("")
    print("Tous les souvenirs des moments avec ta mère te prennent à la gorge d'un seul coup.")
    input("")
    print("Tu parcours les plans de travail de la pièce avec nostalgie..")
    input("")
    print("Ton regard se pause sur la vielle machine à café.")
    input("")
    print("Veux-tu prendre un café ? \n(en sachant que vu l'âge de la cafetière il y a au moins une chance sur deux qu'elle crée un cours circuit..)" \
    "\n\n1) Oui" \
    "\n2) Non")
    choix : str = input("Choix : ")
    choix = choix_invalide(choix,2)
    if choix == "1" :
        incendie = random.randint(1,2)
        if incendie == 1 :
            res = 23
        elif incendie == 2 :
            print("Tout semble bien se passer..")
            input("")
            print("Tout en sirotant ton café tu te rappelles que si tu étais venu ici, c'est bien parceque que quelque chose clochait.")
            input("")
            print("Ton père n'est pas là et cela est normal, mais tu as bien entendu un bruit à l'étage..")
            input("")
            print("Et cela te glace le sang..")
            input("")
            print("Tu n'as pas de visuel sur l'entrée, dont le bas des escaliers..")
            input("")
            print("Soudain tu entends un bruit dans cette direction !!")
            input("")
            print("Tu cherches de quoi te défendre donc tu ouvres le tiroià couverts..")
            input("")
            print("Mais ! Il ne veux pas s'ouvrir !")
            input("")
            print("Tu souviens que la clé se trouve au dessus du meuble !")
            input("")
            print("Tu la saisis et essai de la faire rentrer dans la petite serrure..")
            input("")
            print("Mais avec la panique ta main tremble !!")
            tiroir_ouvert : bool = jeu_serrure()
            if tiroir_ouvert :
                input("")
                print("Tu te saisis d'un couteau et hurle :")
                input("")
                print(" 'JE SUIS ARMÉ !!'")
                input("")
                print("Tu entends alors la porte de l'entrée claquer !")


            
            
            