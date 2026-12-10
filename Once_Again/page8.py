from OUTILS.choix_invalide import choix_invalide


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
        print(
            " Comme on se retrouve enfin... Cela faisait si longtemps..."
            "Avant toute chose, je préfère tout de même m'assurer que c'est bien toi qui lis ce message. "
            "Par conséquent, il ne s'affichera que si tu arrives à trouver "
            ""
            "Sinon, il ne te concerne sûrement pas, ou alors tu m'auras fortement déçu..."
        )

        reponse: str = ""  # à remplacer par la bonne réponse attendue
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
                "Bien joué! Je savais que je pouvais compter sur toi. "
                "Laisse moi donc te donner un conseil d'ami : devrais te dépêcher d'aller vérifier que tout va bien chez ton père..."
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
                print(
                    " Tu te connais; tu as toujours été un peu tête en l'air..."
                    f"Vos poches : Poche 1 --> {gameState['poches'][0]} et Poche 2 --> {gameState['poches'][1]}"
                    "Peut -être serait -il judicieux de noter l'emplacement de la clé pour ne pas oublier ??"
                    "1) Oui"
                    "2) Non"
                )
                choix_3: str = input(" Choix > ")
                choix_3 = choix_invalide(choix_3, 2)
                if choix_3 == "1":
                    gameState["poches"][1] = "vos notes"
                    # coder avec fct empocher
            elif choix_2 == "2":
                res = 16

        else:
            print("Bon, c'était vraiment une perte de temps... Je peux enfin manger tranquillement!")
            res = 13

    elif choix == "2":
        res = 13

    else:
        res = -2

    return res