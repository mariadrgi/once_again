from OUTILS.tictactoe import jouer_a_ttt
from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from OUTILS.poches_libres import poches_libres
from OUTILS.remplacer_contenu_poches import remplacer_contenu_poches
from ASCII.ascii_cimetiere import jouer_cimetiere_jour

# Devant le cimetière.

def page10(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu
    jouer_cimetiere_jour()
    input("Tu es enfin au cimetière.")
    gameState["page10"] = True
    trouve: bool = False
    i: int = 0
    search: str = "des Camélias"
    while i < len(gameState["poches"]) and not trouve:
        element: str = gameState["poches"][i]
        i += 1
        if element == search:
            trouve = True

    if not trouve:
        print(
            "En arrivant, tu as remarqué des fleurs mises à disposition. Tu n'as rien ramené pour orner la tombe de ta mère..."
            "\nPeut-être que quelques camélias lui feront plaisir ? Elle les aimait tant.." 
            "\n\n1) Tu profites de l'occasion pour en prendre quelques unes."
            "\n2) Non, c'est juste une visite rapide, je vendrai orner sa tombe comme il se doit plus tard. "
        )

        choix_1: str = input("Choix : ")
        choix_1 = choix_invalide(choix_1, 2)
        if choix_1 == "1":
            if i != 0 :
                i = poches_libres(gameState)
                gameState["poches"][i-1] = "des Camélias"
                input("")
                afficher_poches(gameState)
            else :
                remplacer_contenu_poches(gameState,"des Camélias")

            


    input("\nTu te diriges vers l'entrée du cimetière, quand soudainement, le gardien te barre la route !")
    input("Gardien : Stop ! Le cimetière est fermé aujourd'hui. Je vous prie de bien vouloir faire demi tour. ")
    print("Mince ! Mais, tu avais vraiment envie de passer rendre visite à ta mère...")
    print(
        "\n\n1) Tu obéis et te rends chez ton père. De toute manière, as-tu le choix maintenant ?"
        "\n2) Tu essayes de négocier l'entrée avec le gardien."
    )

    choix_2: str = input("Choix : ")
    choix_2 = choix_invalide(choix_2, 2)
    if choix_2 == "1":
        res = 11

    elif choix_2 == "2":
        input(
            "\nTu tentes de discuter avec le gardien pour qu'il te laisse entrer, \net il te propose alors cet accord :"
            "\nGardien : 'Soit, c'est bien pour votre défunte maman que je vais vous aider.. \nA condition que vous me battiez au morpion !'"
        )
        
        resultat_ttt: int = jouer_a_ttt()
        while resultat_ttt== 0:
           
            resultat_ttt: int = jouer_a_ttt()
        if resultat_ttt == 2:
            print("Génial, le gardien n'a pas fait Polytechnique ! Tu pénètres maintenant dans le cimetière suite à cette brillante victoire.")
            res = 15
        elif resultat_ttt == 1:
            input("Dommage, tu dois rebrousser chemin...")
            print("Tu files donc directement chez ton père.")
            res = 11
    return res