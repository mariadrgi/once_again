from OUTILS.tictactoe import jouer_a_ttt
from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from OUTILS.poches_libres import poches_libres
def page10(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    print ("Tu es enfin au cimetière.")
    input("")

    trouve : bool = False 
    i = 0
    search : str = "fleurs"
    while i<len(gameState['poches']) and not trouve :
        element = gameState['poches'][i]
        i +=1 
        if element == search :
            trouve = True 

    if not trouve :
        print (" En arrivant, tu as remarqué un stand de vente de fleurs. Tu n'as rien ramené pour orner la tombe de ta mère..." \
        "Peut-être que quelques camélias lui feront plaisir ? Elle les aimait tant..." \
        "1) Tu en achètes quelques uns" \
        "2) Non, c'est juste une visite rapide, je vendrai orner sa tombe comme il se doit plus tard. ")

        choix_1 : str = input("Choix >")
        choix_1 = choix_invalide(choix_1,2)
        if choix_1 == "1" :
            afficher_poches()
            poches_libres()
            
            chdg : str =input("Ajouter les fleurs dans la poche gauche(1) ou droite(2) ? ")
            choix_invalide(chdg, 2)
            if chdg == "1":
                gameState['poches'][1]-1 == "fleurs"
            elif chdg =="2":
                gameState['poches'][2]-1 =="fleurs"
 
    print (" Tu te diriges vers l'entrée du cimetière, quand soudainement, le gardien te barre la route !")
    input("")
    print("Gardien : Stop ! Le cimetière est fermé aujourd'hui. Je vous prie de bien vouloir faire demi tour. " )
    input("")
    print("Mince ! Mais, tu avais vraiment envie de passer rendre visite à ta mère..." )
    print("1) Tu obéis et te rends chez ton père. De toute manière, as-tu le choix maintenant?" \
    "2) Tu refuses d'obtempérer et essayes de négocier l'entrée avec le gardien.")

    choix_2 : str = input("Choix >")
    choix_2 = choix_invalide(choix_2,2)
    if choix_2 == "1":
        res = 11

    elif choix_2 == "2" :
        print (" Tu tentes de discuter avec le gardien pour qu'il te laisse entrer, et il te propose alors cet accord :" \
        "Gardien : Soit, c'est bien pour votre défunte maman que je vais vous aider... A condition que vous me battiez au morpion!")
        input("")
        jouer_a_ttt()
        if jouer_a_ttt(state=2) :
            print ("Bravo ! Tu pénètres maintenant dans le cimetière suite à cette brillante victoire.")
            res=15
        elif jouer_a_ttt(state= 1) :
            print ("Dommage, tu dois rebrousser chemin...")
            input("")
            print("Tu files donc directement chez ton père.")
            res=11
    return res 