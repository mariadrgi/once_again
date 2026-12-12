from OUTILS.choix_invalide import choix_invalide
from OUTILS.poches_libres import poches_libres
from OUTILS.afficher_poches import afficher_poches


def page8(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu
    print("Tu arrives au travail, et après une dure matinée tu te prépares à engloutir ton repas quand soudain...")
    input("")
    print(" Un nouveau mail !! De... expéditeur inconnu??? Mais que cela peut-il bien être??")
    input("")

    print(
        " Tu hésites entre :"
        "1) Ouvrir ce mystérieux mail..."
        "2) Le supprimer, c'est sûrement un scam... Bon appétit !"
    )
    choix: str = input("Choix > ")
    choix = choix_invalide(choix, 2)

    if choix == "1":
        print(" Tu ouvres le mail mystérieux et ce message s'affiche : ")
        input("")
        print("Tu crois que l'univers est en train de te punir par hasard." \
            "Regarde autour de toi : le même café froid, le même trajet, la même fin."
            "Tu oublies à chaque réveil, mais moi je compte chaque seconde."
            "Ce jour-là, c'est toi qui as tout fait basculer."
            "Tu as eu droit à des centaines de matins."
            "Elle, elle n'a eu qu'une seule fin.")

        input("")
        print("Trouve la réponse à cette énigme pour lire la suite du message. ")
        input("")
        print(" Je n'ai ni voix ni visage, mais j'accompagne chaque départ."
                "Je ne suis pas un lieu, pourtant tout le monde finit par m'atteindre."
                "Pour toi, je suis une porte qui se referme toujours trop tôt ;"
                "pour elle, j'ai été un silence sans lendemain."
                    "Qui suis-je ? ")

        reponse: str = "la mort"  
        essais: int = 0
        trouve: bool = False

        while essais < 3 and not trouve:
            mdp: str = input("Entrez votre réponse : ")
            essais += 1
            if mdp == reponse:
                trouve = True
            else:
                print(" Mauvaise réponse")
                input("")

        if trouve:
            print(
                "Tu as trouvé ! Qui l'aurait cru... Tu as toujours été si tête en l'air... "
                "Tu devrais te dépêcher d'aller vérifier que tout va bien chez ton père..."
                "N'oublie pas que pour entrer tu auras besoin de la clé, sous le pot de fleurs à l'entrée. "
                "A très vite..."
            )
            input("")
            print(
                " Mais qu'est ce que c'est que cette histoire ??? "
                "Tu devrais peut -être aller vérifier que ton père va bien... Ou alors, c'est peut-être un piège ??!!"
                "Que faire ?"
                "1) Tu t'empresses de rejoindre la maison de ton père"
                "2) C'est n'importe quoi ! Tu ferais mieux d'aller faire un tour au cimetière pour rendre visite à ta mère pour la Toussaint..."
            )

            choix_2: str = input(" Choix > ")
            choix_2 = choix_invalide(choix_2, 2)

            if choix_2 == "1":
                res = 11
<<<<<<< HEAD
                print(" Tu te connais; tu vas oublier l'emplacement de la clé")
                input("")
               
                print("Peut -être serait -il judicieux de noter l'emplacement de la clé pour ne pas oublier ??")
                input("")
                print("1) Oui"
=======
                print(
                    " Tu te connais; tu as toujours été un peu tête en l'air..."
                    f"Vos poches : Poche 1 --> {gameState['poches'][0]} et Poche 2 --> {gameState['poches'][1]}"
                    "Peut-être serait -il judicieux de noter l'emplacement de la clé pour ne pas oublier ??"
                    "1) Oui"
>>>>>>> 502169292d166aa85c4a4517d818801359269133
                    "2) Non"
                )
                choix_3: str = input(" Choix > ")
                choix_3 = choix_invalide(choix_3, 2)
                if choix_3 == "1":
                    poches_libres()
                    afficher_poches()
                    print("ajouter la note dans votre poche gauche? "
                    "1)Oui"
                    "2)Non ")
                    choix_4 : str = input ("Choix >")
                    choix_invalide(choix_4, 2)
                    if choix_4 =="1" :
                        gameState['poches'][1]= "note"
            elif choix_2 == "2":
                res = 16

        else:
            print("Bon, c'était vraiment une perte de temps... Je peux enfin manger tranquillement !")
            res = 13

    elif choix == "2":
        res = 13

    return res