from OUTILS.choix_invalide import choix_invalide
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import time

# Chasse à l'homme à l'étage

def page20(gameState: dict) -> int:
    res: int = -2    
    print("Tu commences ton ascension prudemment.")
    input("")
    print("La tension augmente à chacun de tes pas sur le bois sombre.")
    input("")
    print("Chaque forme dans l'obscurité ressemble à une silhouette..")
    input("")
    print("Tu arrives en haut au bout quelques longues secondes et appuie sur l'interrupteur.")
    input("")
    print("Rien, ",end="",flush=True)
    time.sleep(1)
    print("l'obscurité.")
    input("")
    print("Tu commences enfin à souffler en jettant un oeil derrière toi..")
    input("")
    print("AAAAAAHHHHH !!")
    input("")
    print("Tu reçois un violent coup dans le dos qui t'envoie voler dans les escalier !")
    input("")
    if gameState["energie"] >= 70 :
        print("Dans ta chutte, tu t'agrippes à la rembarde de l'escalier et évite de justesse une chute fatale !")
        input("")
        print("Tu es terrifié, recroquevillé dans les marches, heureusement que tu étais en forme !")
        input("")
        gameState["energie"]-=20
        print(f"Ta fatigue est à {gameState['fatigue']}% et ton énergie à {gameState['energie']}%")
        input("")
        print("Au bout d'un certain temps, tu prends ton courage à deux mains.")
        input("")
        print("Tu te lèves, tu remontes les 3 marches que tu as dévalées et inspectes l'étage pièce par pièce")
        input("")
        print("Soudainement, ton telephone décide de vibrer !")
        input("")
        print("Tu prends 2 secondes pour y jeter un oeil..")
        input("")
        print(" 'Coucou fiston ! J'ai décidé de rentrer enfin !!" \
        "\n Hâte de te revoir !" \
        "\n Mais pour l'instant, je suis bloqué à l'aéroport !" \
        "\n J'aurais vraiment besoin de ton aide ?'")
        input("")
        print("Mais comment lui dire que tu es en train de chasser un cambrioleur dans sa maison !")
        input("")
        print("Veux-tu : " \
        "\n1) continuer à dangeureusement traquer cet inconnu ?" \
        "\n2) faire demi-tour et aller chercher ton père en voiture ?")
        choix : str = input("Choix : ")
        choix = choix_invalide(choix,2)
        if choix == "1" :
            print("Tu continue à t'avancer petit à petit dans chaque pièce quand tu entends un bruit dans la salle de bain.")
            input("")
            print("C'est vraiment le meilleur endroit pour se cacher et surprendre son adversaire..")
            input("")
            print("Cela devait sans doute être un squatteur qui connait bien la maison..")
            input("")
            print("Tu t'avances lentement mais..")
            input("")
            print("Au moment où tu passes la porte tout devient noir..")
            input("")
            print("Tu t'es fait fracassé le crâne et tu gis dans une marre de sang, aux pieds de ton mystérieux agresseur.")
            res = 1
            if gameState['jours'] > 0:
                ascii_dead()
                ascii_remonter_temps()
        elif choix == "2" :
            print("Tu redescends en vitesse les escaliers dans la crainte de te faire poursuivre..")
            input("")
            if "clés de voiture" in gameState["meuble_entrée"] :
                print("Tu récupères tes clés sur le meuble et cours dans ta voiture, traumatisé et le souffle court.")
                
            else :
                print("Tu cours dans ta voiture, traumatisé et le souffle court.")
            res = 22
    else :
        print("Tu tentes de t'agripper à la rembarde pas tu n'as pas assez d'énergie pour te retenir !")
        input("")
        print("Ta main lâche !")
        input("")
        print("Tu fais 3 roulades qui te fracassent les côtes et pendant lesquelles tu crois apercevoir le visage familier de ton agresseur !!")
        input("")
        print("Puis, tu frappes le coins d'une marche de plein fouet avec ton crâne.")
        input("")
        print("Tu es assomé et te vides de ton sang sous son regard sans pitié.")
        res = 1
        if gameState['jours'] > 0:
            ascii_dead()
            ascii_remonter_temps()

                




        

