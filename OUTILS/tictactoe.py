
# fait à la main et aide de l'ia pour coder le redémarrage du jeu en cas d'égalité

from OUTILS.choix_invalide import choix_invalide
tictactoe : list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
etat: list = [0]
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
    while i < 1 or i > 9 or tictactoe[(i - 1) // 3][(i - 1) % 3] in ("X", "O"):
        print("Case invalide ou déjà prise.")
        i = int(input("jouer la case n°... "))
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


def is_done(tictactoe : list ) -> bool :
    cases_vides : int = 0
    win: bool =False 
    gagnant : str = ""
   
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

    for l in range(3):
        for c in range(3):
            if tictactoe[l][c] not in ("X", "O"):
                cases_vides = cases_vides + 1
    
    if gagnant == "X":
        etat[0] = 1
        print ("perdu")
        win = True 

    elif gagnant == "O":
        etat[0] = 2
        print ("gagné")
        win = True 
    
  

    elif cases_vides ==0:
        
        print ( "Ex aeco ! tu veux : \n" "1 :rejouer \n"  "2: abandonner lâchement ?")
        choix : str =input("Choix >")
        choix_invalide(choix, 2)
        if choix == "1":
            win = False 
            compteur: int = 1
            for l in range(3):
                for c in range(3):
                    tictactoe[l][c] = compteur
                    compteur = compteur + 1
            affichage(tictactoe)
        elif choix == "2":
            etat[0] = 1
            win = True 
            print ("Dommage ! Tu n'auras donc pas accès au cimetière...")
    return win


def jouer_a_ttt(tictactoe : list, etat :list)-> None :
    affichage(tictactoe)
    while not is_done(tictactoe):
        jeu_ttt(tictactoe)
        affichage(tictactoe)
    return is_done
    



       