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

def is_done(tictactoe : list) -> None 