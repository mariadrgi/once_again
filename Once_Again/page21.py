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
            ancienne_fatigue : str = str(gameState["fatigue"])
            gameState["fatigue"] -= 20
            print("Tu te sens ainsi :" \
            f"\n\nFatigue : {ancienne_fatigue}% --> {gameState["fatigue"]}%")
            input("")
            print("Tout en sirotant ton café tu te rappelles que si tu étais venu ici, c'est bien parceque que quelque chose clochait.")
            input("")
    elif choix == "2" :
        print("Bon. Tu prends le temps de réfléchir.")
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
            input("")
            print("Tu cours par peur que l'intru t'ai enfermé.e !!")
            input("")
            if "clés de la maison" in gameState["meuble_entréé"] :
                print("NOOOONNN !!")
                input("")
                print("Tu en entends le cliquetis de la serrure et te voilà bloqué.e à l'intérieur !!")
                input("")
                print("Dans la panique tu cherches par tous les moyens une possibilité de t'échapper !")
                input("")
                print("Tu te souviens de l'échelle posée derrière la maison devant une fenêtre qui ne ferme plus depuis que tu es petit !!")
                input("")
                print("Ton père disait que c'était pour se laisser une issue de secours en cas d'incendie !")
                input("")
                print("Tu fonce à l'étage et..")
                input("")
                print("Miracle !!")
                input("")
                print("L'échelle est bien là !")
                res = 24
            else :
                print(f"Tu récupères en vitesse {gameState['meuble_entréé'][0]} et sors par la porte d'entrée avec ton couteau à la main !")
                input("")
                print("Personne.")
                input("")
                print("C'en est presque paranormal !")
                input("")
                print("Soudain, ton téléphone vibre : un message !")
                input("")
                print(" 'Coucou fiston ! J'ai décidé de rentrer enfin !!" \
                        "\n Hâte de te revoir !" \
                        "\n Mais pour l'instant, je suis bloqué à l'aéroport !" \
                        "\n J'aurais vraiment besoin de ton aide !'")
                input("")
                print("Tu te dépêche de monter dans ta voiture !")
                if "clés de voiture" in gameState["meuble_entréé"][0] :
                    print("Tu enfonces les clés dans le contact, démarres et fonces vers l'aéroport tout raconter à ton père que tu n'as pas vu depuis si longtemps ..")
                else :
                    print("Les clés étant restées sur le contact, tu n'as plus qu'à les tourner et foncer vers l'aéroport tout raconter à ton père que tu n'as pas vu depuis si longtemps ..")
                res = 22
        elif not tiroir_ouvert :
            res = 1
            if gameState['jours'] > 0:
                ascii_dead()
                ascii_remonter_temps()
    return res                