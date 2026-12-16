from OUTILS.choix_invalide import choix_invalide
from OUTILS.jeu_serrure import jeu_serrure
from ASCII.ascii_horloge_aprem import ascii_horloge
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
from ASCII.ascii_tiroir import jouer_tiroir
import random

# Cuisine


def page21(gameState: dict) -> int:
    res: int = -2
    page_finie : bool = False
    input("Tu t'avances vers la cuisine qui se situe en face de l'entrée.")
    input("Tous les souvenirs des moments avec ta mère te prennent à la gorge d'un seul coup.")
    input("Tu parcours les plans de travail de la pièce avec nostalgie..")
    input("Ton regard se pause sur la vieille machine à café.")
    print(
        "Veux-tu prendre un café ? \n(en sachant que vu l'âge de la cafetière il y a au moins une chance sur trois qu'elle crée un cours circuit..)"
        "\n\n1) Oui"
        "\n2) Non"
    )
    choix: str = input("Choix : ")
    choix = choix_invalide(choix, 2)
    if choix == "1":
        incendie: int = random.randint(1, 3) # Recherche sur internet de la manière dont fonctionne la bibliothèque random. 
        if incendie == 1:
            res = 23
            page_finie = True
        elif incendie == 2 or incendie == 3 :
            input("Tout semble bien se passer..")
            ancienne_fatigue: int = gameState["fatigue"]
            gameState["fatigue"] -= 20
            input(
                "Tu te sens ainsi :"
                f"\n\nFatigue : {ancienne_fatigue}% --> {gameState['fatigue']}%"
            )
            input("Tout en sirotant ton café tu te rappelles que si tu étais venu ici, c'est bien parceque que quelque chose clochait.")

    if choix == "2" or not page_finie :
        input("Bon. Tu prends le temps de réfléchir.")
        input("Ton père n'est pas là et cela est normal, mais tu as bien entendu un bruit à l'étage..")
        input("Et cela te glace le sang..")
        input("Tu n'as pas de visuel sur l'entrée, dont le bas des escaliers..")
        input("Soudain tu entends un bruit dans cette direction !!")
        input("Tu cherches de quoi te défendre donc tu ouvres le tiroir à couverts..")
        input("Mais ! Il ne veux pas s'ouvrir !")
        input("Tu te souviens que la clé se trouve au dessus du meuble !")
        input("Tu la saisis et essai de la faire rentrer dans la petite serrure..")
        input("Mais avec la panique ta main tremble !!")
        tiroir_ouvert: bool = jeu_serrure()
        if tiroir_ouvert:
            jouer_tiroir()
            input("Tu te saisis d'un couteau et hurle :")
            input(" 'JE SUIS ARMÉ !!'")
            input("Tu entends alors la porte de l'entrée claquer !")
            input("Tu cours par peur que l'intru t'ai enfermé.e !!")
            if "les clés de la maison" in gameState["meuble_entréé"]:
                input("NOOOONNN !!")
                input("Tu en entends le cliquetis de la serrure et te voilà bloqué.e à l'intérieur !!")
                input("Dans la panique tu cherches par tous les moyens une possibilité de t'échapper !")
                input("Tu te souviens de l'échelle posée derrière la maison devant une fenêtre qui ne ferme plus depuis que tu es petit !!")
                input("Ton père disait que c'était pour se laisser une issue de secours en cas d'incendie !")
                input("Tu fonce à l'étage et..")
                input("Miracle !!")
                input("L'échelle est bien là !")
                res = 24
            else:
                input(f"Tu récupères en vitesse {gameState['meuble_entrée'][0]} et sors par la porte d'entrée avec ton couteau à la main !")
                input("Personne.")
                input("C'en est presque paranormal !")
                input("Soudain, ton téléphone vibre : un message !")
                input(
                    " 'Coucou fiston ! J'ai décidé de rentrer enfin !!"
                    "\n Hâte de te revoir !"
                    "\n Mais pour l'instant, je suis bloqué à l'aéroport !"
                    "\n J'aurais vraiment besoin de ton aide !'"
                )
                input("Tu te dépêche de monter dans ta voiture !")
                if "les clés de voiture" in gameState["meuble_entréé"][0]:
                    input("Tu enfonces les clés dans le contact, démarres et fonces vers l'aéroport tout raconter à ton père que tu n'as pas vu depuis si longtemps ..")
                else:
                    input("Les clés étant restées sur le contact, tu n'as plus qu'à les tourner et foncer vers l'aéroport tout raconter à ton père que tu n'as pas vu depuis si longtemps ..")
                res = 22
        elif not tiroir_ouvert:
            res = 1
            if gameState["jours"] > 0:
                ascii_dead()
                ascii_remonter_temps()
    return res