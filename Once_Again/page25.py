from OUTILS.choix_invalide import choix_invalide
from OUTILS.memo_parking import memo_parking
from OUTILS.poches_libres import poches_libres
from OUTILS.afficher_poches import afficher_poches
from ASCII.ascii_horloge_aprem import ascii_horloge
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import random

# Aéroport


def page25(gameState: dict) -> int:
    res: int = -2
    input("Tu arrives transpirant après avoir passé tout le trajet à observer le comportement de chaque véhicule..")
    input("Tu dois trouver une place de parking parmis toutes les allées du gigantesque parking..")
    input("Mais elles passent si vite !")
    input("Prêt.e ??")
    succès: int = memo_parking()
    if succès == 0:
        input("Tu finis par te garrer en double file..")
        input("Tu sors de la voiture le coeur tambourinant dans la poitrine à l'idée de revoir ton père après toutes ces années !!")
    elif succès == 1:
        input("Tu fermes ta voiture et remontes le parking jusqu'au hall de l'aéroport le coeur tambourinant dans la poitrine à l'idée de revoir ton père après toutes ces années !!")
    input("Et dire que la dernière fois que tu l'as vu c'était à l'enterrement de maman..")
    input("Il avait eu une permission ce jour là pour venir et il ne t'avait même pas accordé un mot..")
    print("Tu fermes ta voiture à clé.")
    place = poches_libres(gameState)
    if place != 0 :
        gameState["poches"][place - 1] = "les clés de voiture"
        afficher_poches(gameState)
    input("Tu cherches ton père littéralement partout mais il reste introuvable !")
    input("Tu jettes un coup d'oeil à ta montre connectée..")
    input("MAIS ??")
    input("Il n'y a plus que le bracelet !")
    input("Comment est-ce possible ??")
    input("Directement, tu sors ton téléphone portable.")
    if gameState["page6"]:
        input("Il n'est cette fois plus verrouillé et te redemande, comme ce matin ton code..")
        input("Il y a de ces moments inexpliquable dans la vie où notre esprit et traversé par un éclair de génie !")
        input("Pourquoi ne pas t'en être souvenu plus tôt !")
        input("Tu entres 2121 et il se dévérouille enfin !")
    else:
        print("Il a fait une mise à jour : tu entres machinalement le PIN..")
        input("2121")
    input("Tu ouvres l'application pour localiser ta montre :")
    input("Elle te demande ton empreinte digitale..\n")
    print(
        "1    .---.\n"
        "2  .' .-. '.\n"
        "3 | .' ° '. |\n"
        "4 | | .-. | |\n"
        "5 | | '-' | |\n"
        "6 |  '---'  |\n"
        "7  '.     .'\n"
        "8    '---'"
    )
    print("À toi de la reproduire ! (Indice : pense aux espaces en début de ligne !!)\n")
    ligne1: str = input("1 ")
    ligne2: str = input("2 ")
    ligne3: str = input("3 ")
    ligne4: str = input("4 ")
    ligne5: str = input("5 ")
    ligne6: str = input("6 ")
    ligne7: str = input("7 ")
    ligne8: str = input("8 ")

    if (
        ligne1 != "   .---."
        or ligne2 != " .' .-. '."
        or ligne3 != "| .' ° '. |"
        or ligne4 != "| | .-. | |"
        or ligne5 != "| | '-' | |"
        or ligne6 != "|  '---'  |"
        or ligne7 != " '.     .'"
        or ligne8 != "   '---'"
    ):
        input("'Vérifier que le capteur est propre !'")
        print("Tu as les mains trop sales donc tu fais la queue pendant 30 minutes pour te laver les mains au toilettes.")
        ancienne_energie: int = gameState["energie"]
        gameState["energie"] -= 20
        input(f"Ton énergie passe de {ancienne_energie}% à {gameState['energie']}%.")
        print("Tu réessaies et..")
    input("Application de géolocalisation dévérouillée.")
    input("Heureusement tu aperçois le point vert indiquant la position de ta montre !")
    input("Mais..")
    input("Que fait-elle au milieu de la fôret ???")
    input("Surtout au milieu de cette fôret !! Celle qui se trouve à côté de l'accident ??")
    print("Toujours pas de nouvelles de ton père, aucun vol retardé, alors tu te rends à ta voiture en vitesse..")
    if succès == 1:
        print("Tu retournes au parking, remonte dans ta voiture et prends la direction de la fôret..")
        res = 27
    elif succès == 0:
        res = 26
    return res