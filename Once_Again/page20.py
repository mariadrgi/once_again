from OUTILS.choix_invalide import choix_invalide
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
from ASCII.ascii_escaliers import afficher_escaliers_sombres
import time

# Chasse à l'homme à l'étage


def page20(gameState: dict) -> int:
    res: int = -2
    afficher_escaliers_sombres()
    input("Tu commences ton ascension prudemment.")
    input("La tension augmente à chacun de tes pas sur le bois sombre.")
    input("Chaque forme dans l'obscurité ressemble à une silhouette..")
    input("Tu arrives en haut au bout quelques longues secondes et appuie sur l'interrupteur.")
    print("Rien, ", end="", flush=True)
    time.sleep(1)
    input("l'obscurité.")
    input("Tu commences enfin à souffler en jettant un oeil derrière toi..")
    input("AAAAAAHHHHH !!")
    input("Tu reçois un violent coup dans le dos qui t'envoie voler dans les escalier !")
    if gameState["energie"] >= 70:
        input("Dans ta chutte, tu t'agrippes à la rembarde de l'escalier et évite de justesse une chute fatale !")
        input("Tu es terrifié, recroquevillé dans les marches, heureusement que tu étais en forme !")
        gameState["energie"] -= 20
        input(f"Ta fatigue est à {gameState['fatigue']}% et ton énergie à {gameState['energie']}%")
        input("Au bout d'un certain temps, tu prends ton courage à deux mains.")
        input("Tu te lèves, tu remontes les 3 marches que tu as dévalées et inspectes l'étage pièce par pièce")
        input("Soudainement, ton telephone décide de vibrer !")
        input("Tu prends 2 secondes pour y jeter un oeil..")
        input(
            " 'Coucou fiston ! J'ai décidé de rentrer enfin !!"
            "\n Hâte de te revoir !"
            "\n Mais pour l'instant, je suis bloqué à l'aéroport !"
            "\n J'aurais vraiment besoin de ton aide !'"
        )
        input("Mais comment lui dire que tu es en train de chasser un cambrioleur dans sa maison !")
        print(
            "Veux-tu : "
            "\n1) continuer à dangeureusement traquer cet inconnu ?"
            "\n2) faire demi-tour et aller chercher ton père en voiture ?"
        )
        choix: str = input("Choix : ")
        choix = choix_invalide(choix, 2)
        if choix == "1":
            input("Tu continue à t'avancer petit à petit dans chaque pièce quand tu entends un bruit dans la salle de bain.")
            input("C'est vraiment le meilleur endroit pour se cacher et surprendre son adversaire..")
            input("Cela devait sans doute être un squatteur qui connait bien la maison..")
            input("Tu t'avances lentement mais..")
            input("Au moment où tu passes la porte tout devient noir..")
            input("Tu t'es fait fracassé le crâne et tu gis dans une marre de sang, aux pieds de ton mystérieux agresseur.")
            res = 1
            if gameState["jours"] > 0:
                ascii_dead()
                ascii_remonter_temps()
        elif choix == "2":
            input("Tu redescends en vitesse les escaliers dans la crainte de te faire poursuivre..")
            if "les clés de voiture" in gameState["meuble_entrée"]:
                input("Tu récupères tes clés sur le meuble et cours dans ta voiture, traumatisé et le souffle court.")
            else:
                input("Tu cours dans ta voiture, traumatisé et le souffle court.")
            res = 22
    else:
        input("Tu tentes de t'agripper à la rembarde pas tu n'as pas assez d'énergie pour te retenir !")
        input("Ta main lâche !")
        input("Tu fais 3 roulades qui te fracassent les côtes et pendant lesquelles tu crois apercevoir le visage familier de ton agresseur !!")
        input("Puis, tu frappes le coins d'une marche de plein fouet avec ton crâne.")
        input("Tu es assomé et te vides de ton sang sous son regard sans pitié.")
        res = 1
        if gameState["jours"] > 0:
            ascii_dead()
            ascii_remonter_temps()
    return res