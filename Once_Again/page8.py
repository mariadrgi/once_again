from OUTILS.choix_invalide import choix_invalide
from OUTILS.poches_libres import poches_libres
from OUTILS.remplacer_contenu_poches import remplacer_contenu_poches
from ASCII.ascii_horloge_matin import ascii_horloge

# Pause du midi avec plat.

def page8(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu
    ascii_horloge()
    input("Tu as bien travaillé, et après une dure matinée tu te prépares à engloutir ton repas quand soudain..")
    input("Un nouveau mail !! De... expéditeur inconnu??? Mais que cela peut-il bien être ??")

    choix: str = input(
        "Tu hésites entre :"
        "\n1) Ouvrir ce mystérieux mail..."
        "\n2) Le supprimer, c'est sûrement un scam... Bon appétit !" \
        "\nChoix : "
    )
    
    choix = choix_invalide(choix, 2)

    if choix == "1":
        input("Tu ouvres le mail mystérieux et ce message s'affiche : ")
        input(
            "\n 'Tu crois que l'univers est en train de te punir par hasard."
            "\n Regarde autour de toi : le même café froid, le même trajet, la même fin."
            "\n Tu oublies à chaque réveil, mais moi je compte chaque seconde."
            "\n Ce jour-là, c'est toi qui as tout fait basculer."
            "\n Tu as eu droit à des centaines de matins."
            "\n Elle, elle n'a eu qu'une seule fin."
        )

        input(
            "\n Trouve la réponse à cette énigme pour lire la suite du message. "
            "\n Tu n'as que 3 essais."
        )
        print(
            "\n Je n'ai ni voix ni visage, mais j'accompagne chaque départ."
            "\n Je ne suis pas un lieu, pourtant tout le monde finit par m'atteindre."
            "\n Pour toi, je suis une porte qui se referme toujours trop tôt ;"
            "\n pour elle, j'ai été un silence sans lendemain."
            "\n Qui suis-je ?'"
        )

        reponse: list = ["la mort","La mort","La Mort","LA MORT","la Mort"]
        essais: int = 0
        trouve: bool = False

        while essais < 3 and not trouve :
            mdp: str = input("Entre ta réponse : ")
            essais += 1
            if mdp in reponse :
                trouve = True
            else:
                input(" Mauvaise réponse")

        if trouve:
            input(
                "\nTu as trouvé ! Qui l'aurait cru... Tu as toujours été si tête en l'air... "
                "\nTu devrais te dépêcher d'aller vérifier que tout va bien chez ton père..."
                "\nN'oublie pas que pour entrer tu auras besoin de la clé, sous le pot de fleurs à l'entrée. "
                "\nA très vite..."
            )
            input("Mais qu'est ce que c'est que cette histoire ??? ")
            input("\nTu devrais peut-être aller vérifier que ton père va bien.. Mais il n'habite plus ici depuis longtemps ! Ou alors, c'est peut-être un piège ??!!")
            input("\nQue faire ?")
            choix_2: str = input("\n1) Tu t'empresses de rejoindre la maison de ton père."
                "\n2) C'est n'importe quoi ! Tu ferais mieux d'aller faire un tour au cimetière pour rendre visite à ta mère pour la Toussaint.." \
                "\nChoix : ")
            
            choix_2 = choix_invalide(choix_2, 2)

            if choix_2 == "1":
                res = 11

                input("Peut-être serait-il judicieux de noter l'emplacement de la clé pour ne pas oublier ?? \nAttention, tu perds une place dans tes poches.")
                print(
                    "\n1) Oui"
                    "\n2) Non"
                )
                choix_3: str = input("Choix : ")
                choix_3 = choix_invalide(choix_3, 2)
                if choix_3 == "1":
                    poche_libre : int = poches_libres(gameState)
                    if poche_libre == 0 :
                        remplacer_contenu_poches(gameState,"tes notes")
                    else :
                        gameState["poches"][poche_libre-1]= "tes notes"
                elif choix_3 == "2" :
                    input("Tu pars vers la maison de ton enfance sans plus attendre..")
            elif choix_2 == "2":
                res = 16

        else:
            print("Bon, c'était vraiment une perte de temps... Je peux enfin manger tranquillement !")
            res = 13

    elif choix == "2":
        res = 13

    return res