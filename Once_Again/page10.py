
def page10(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    print ("Tu es enfin au cimetière.")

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
        if choix_1 == "1" :
            i=0
            for i in range (len(gameState['poches'])) : 
                gameState['poches'][i]
                print ("poche", i+1, gameState['poches'][i])  # finir de coder cette partie 
               

    
    print (" Tu te diriges vers l'entrée du cimetière, quand soudainement, le gardien te barre la route !" \
    "Gardien : Stop ! Le cimetière est fermé aujourd'hui. Je vous prie de bien vouloir faire demi tour. " \
    "Mince ! Mais, tu avais vraiment envie de passer rendre visite à ta mère..." \
    "1) Tu obéis et te rends chez ton père. De toute manière, as-tu le choix maintenant?" \
    "2) Tu refuses d'obtempérer et essayes de négocier l'entrée avec le gardien.")

    choix_2 : str = input("Choix >")

    if choix_2 == "1":
        res = 11

    elif choix_2 == "2" :
        print (" Tu tentes de discuter avec le gardien pour qu'il te laisse entrer, et il te propose alors cet accord :" \
        "Gardien : Soit, c'est bien pour votre défunte maman que je vais vous aider... A condition que vous me battiez au morpion!")

        tictactoe : list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        for l in range (len(tictactoe)) :
            for c in range(len(tictactoe[l])):
                if c < len(tictactoe[l])-1  :
                    print (tictactoe[l][c]," | ",end="",sep="")
                else :
                    print (tictactoe[l][c],end="",sep="")      
            print ("")
            if l< len(tictactoe) -1 :
                print("-----------")

        import random
        def jeu_ttt(tictactoe : list )-> list :
            i = int(input ("jouer la case n°... "))
            ligne = (i-1)//3
            col = (i-1)%3
            tictactoe[ligne][col]= "O"

            cases_vides : list = []
            for a in range (len(tictactoe)):
                for b in range (len(tictactoe[a])):
                    if tictactoe[a][b] not in ("X", "O") :
                        cases_vides.append(tictactoe[a][b])

            if cases_vides :
                play = random.choice(cases_vides)
                ligne_2 = (play-1)//3
                col_2 = (play-1)%3
                tictactoe[ligne_2][col_2]= "X"

            return tictactoe
        
        jeu_ttt(tictactoe)


    

        
               

