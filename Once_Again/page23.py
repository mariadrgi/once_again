from OUTILS.choix_invalide import choix_invalide
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps

# Incendie

def page23(gameState: dict) -> int:
    res: int = -2
    print("La cafetière fais un bruit étrange..")
    input("")
    print("C'était peut-être une mauvaise idée au vu de l'installation électrique..")
    input("")
    print("La lumière au plafond scintille et le papier peint derrière la cafetière s'enflamme !!")
    input("")
    print("Tout s'embrase si vite !!")
    input("")
    print("Que fais-tu ??" \
    "\n1) Débrancher la cafetière !" \
    "\n2) Tampis, sortir vite de la maison !")
    choix : str = input("Choix : ")
    choix = choix_invalide (choix,2)
    if choix == "1" :
        print("Tu saisis la prise !")
        input("")
        print("Tu sens comme une énorme claque dans tout ton corps !")
        input("")
        print("Tout devient noir ! Tu convulse jusqu'à l'arrêt cardiaque.")
        input("")
        res = 1
        if gameState['jours'] > 0:
            ascii_dead()
            ascii_remonter_temps()
    elif choix == "2" :
        print("Tu te précipite vers l'entrée dans la fumée en respirant dans ton t-shirt !")
        input("")
        if "clés de la maison" in gameState["meuble_entrée"] :
            print("Mais au moment où tu te diriges vers l'entrée, tu entends le cliqueti de la porte !")
            input("")
            print("NOOONN !")
            input("")
            print("Tu n'aurais jamais dû poser les clés de la maison sur le meuble !")
            input("")
            print("Te voilà enfermé dans ce piège mortel !!")
            input("")
            print("Tu perds conscience et tu commences à dégager une odeur de barbecue..")
            res = 1
            if gameState['jours'] > 0:
                ascii_dead()
                ascii_remonter_temps()
        else :
            print(f"Tu récupères en vitesse {gameState['meuble_entrée'][0]}, et tu cours dehors !!")
            input("")
            print("Tu appelles le 18 et juste après avoir été autorisé à raccrocher, tu reçois un message !")
            input("")
            print(" 'Coucou fiston ! J'ai décidé de rentrer enfin !!" \
            "\n Hâte de te revoir !" \
            "\n Mais pour l'instant, je suis bloqué à l'aéroport !" \
            "\n J'aurais vraiment besoin de ton aide !'")
            input("")
            print("Mais qu'est-ce que c'est que ce bazard ! Cela fait tellement longtemps !")
            input("")
            if "clés de voiture" in gameState["meuble_entrée"] :
                print("Tu montes en voiture, enfonces la clé et démarres en trombe.")
            else :
                print("Tu montes en voiture, tournes la clé qui est heureusement toujours là, et démarres en trombe.")
            input("")
            print("Au moment de partir tu crois apercevoir une silhouette qui te regardes depuis le jardin derrière la maison..")
            input("")
            print("Tu plisses les yeux.. Non, ce n'est rien que ton imagination apparemment..")
            res = 22
    return res