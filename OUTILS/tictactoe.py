
tictactoe : list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
def affichage(tictactoe : list)-> None :
    for l in range (len(tictactoe)) :
        for c in range(len(tictactoe[l])):
            if c < len(tictactoe[l])-1  :
                print (tictactoe[l][c]," | ",end="",sep="")
            else :
                print (tictactoe[l][c],end="",sep="")      
        print ("")
        if l< len(tictactoe) -1 :
            print("-----------")
    return None 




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

# if i same et y diff et "X " ou "O" -> victoire 

state :int =0
def is_done(tictactoe : list ) -> bool :
    
    tours : int = 0
    win: bool =False 
    gagnant : str = ""
    while tours < 9 :
        for l in range (len(tictactoe)):
            if tictactoe[l][0]== tictactoe[l][1]== tictactoe[l][2]  :     
                gagnant = tictactoe[l][0]   
                    
        for c in range (len(tictactoe)):
            if tictactoe[0][c]== tictactoe[1][c]== tictactoe[2][c]  :
                
                gagnant= tictactoe[0][c]
                

        if tictactoe[0][0]== tictactoe[1][1]== tictactoe[2][2]  :
            
            gagnant = tictactoe[0][0]
            
        elif tictactoe[0][2]== tictactoe[1][1]== tictactoe[2][0]  :
            
            gagnant = tictactoe[0][2]

    
    if gagnant == "X":
        state =1 
        print ("perdu")
        win = True 

    elif gagnant == "O":
        state =2 
        print ("gagné")
        win = True 

    else :
        
        print ( "Ex aeco ! tu veux : \n" "1 :rejouer \n"  "2: abandonner lâchement ?")
        choix : str =input("Choix >")
        if choix == "1":
            win = False 
            tours = 0
        elif choix == "2":
            state =1
            win = True 
            print ("Dommage ! Tu n'auras donc pas accès au cimetière...")
    return win


def jouer_a_ttt(tictactoe : list, state :int)-> None :
    affichage(tictactoe)
    while not is_done(tictactoe):
        jeu_ttt(tictactoe)
        affichage(tictactoe)
    return is_done
    

jouer_a_ttt(tictactoe)

       