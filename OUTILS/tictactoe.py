
# fait à la main et aide de l'ia seulement pour coder le redémarrage du jeu en cas d'égalité
# fruit d'un long travail et de beaucoup d'efforts 

from OUTILS.choix_invalide import choix_invalide
tictactoe : list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

def affichage(tictactoe : list)-> None : 
    # affiche la grille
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
    # permet de jouer contre l'ordi qui choisit une case au hasard 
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

 


def is_done(tictactoe : list ) -> int :
    # vérifie les conditions pour qu'il y ait un gagnant et permet de redémarrer le jeu en cas d'égalité
    cases_vides : int = 0
    etat : int =0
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
        etat = 1
        print ("perdu")
        

    elif gagnant == "O":
        etat= 2
        print ("gagné")
        
    
  

    elif cases_vides ==0:
        
        print ( "Ex aeco ! tu veux : \n" "1 :rejouer \n"  "2: abandonner lâchement ?")
        choix : str =input("Choix >")
        choix_invalide(choix, 2)
        if choix == "1":
            
            compteur: int = 1
            for l in range(3):
                for c in range(3):
                    tictactoe[l][c] = compteur
                    compteur = compteur + 1
            affichage(tictactoe)
        elif choix == "2":
            etat = 1
        
            print ("Dommage ! Tu n'auras donc pas accès au cimetière...")
    return etat


def jouer_a_ttt()-> int :
    affichage(tictactoe)
    result : int = is_done(tictactoe)
    while result ==0 :
        jeu_ttt(tictactoe)
        affichage(tictactoe)
        result : int =is_done(tictactoe)
    return result
    



       