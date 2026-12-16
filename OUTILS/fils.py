import random 
from choix_invalide import choix_invalide
import time
# jeu pour démarrer la voiture, inspiré de tictactoe et memo_parking, l'ia m'a expliqué comment structurer mon jeu correctement
def affichage_fils() -> None :
    
   
    print ("Reliez chaque fil à celui qui lui correspond !")
    print("Pour cela, entrez le numéro du fil à déplacer puis faites le monter ou descendre en choisissant soit haut (h) ou bas (b).")
    ligne : list = [0, 1, 2, 3, 4]
    
    a1 : int = 1
    b1 : int = 1
    ord_a1 = random.choice(ligne)
    libre1 : list = [i for i in ligne if i != ord_a1]
    ord_b1 =random.choice(libre1)
    
    
    cases_vides : list = []
    for i in range (len(ligne)):
        
        if ligne[i] != ord_a1 :
            cases_vides.append(ligne[i])
    
    a2 : int = 2
    b2 : int = 2
    ord_a2 = random.choice(cases_vides)
    libre2 : list = [i for i in cases_vides if i != ord_a2]
    ord_b2 =random.choice(libre2)
    
        

    dessin : list = [["-----", "-----"],["-----", "-----"],["-----", "-----"],["-----", "-----"],["-----", "-----"]]
    
    for l in range (len(dessin)):
        for c in range(len(dessin[l])):
            if c< len(dessin[l])-1 :
                if l == ord_a1:
                    print(dessin[l][c],a1,"  ", end="")
                elif l == ord_a2:
                    print(dessin[l][c],a2,"  ", end="")
                else:
                    print (dessin[l][c], "     ", end="")
            else :
                if l== ord_b1 :
                    print (b1,dessin[l][c])
                elif l== ord_b2 :
                    print (b2,dessin[l][c])
                else :
                    print(dessin[l][c])

    return dessin

def fils()-> bool :
   
    win : bool = False    
    ligne : list = [0, 1, 2, 3, 4]
    
    a1 : int = 1
    b1 : int = 1
    ord_a1 = random.choice(ligne)
    libre1 : list = [i for i in ligne if i != ord_a1]
    ord_b1 =random.choice(libre1)
    
    
    cases_vides : list = []
    for i in range (len(ligne)):
        
        if ligne[i] != ord_a1 :
            cases_vides.append(ligne[i])
    
    a2 : int = 2
    b2 : int = 2
    ord_a2 = random.choice(cases_vides)
    libre2 : list = [i for i in cases_vides if i != ord_a2]
    ord_b2 =random.choice(libre2)

    affichage_fils()
    input("Commence par t'occuper du fil numéro 1. Déplace le avec 1(haut) ou 2(bas).")
    choix : str  =input("Choix : ")
    choix = choix_invalide(choix, 2)
    debut = time.time()
    while ord_a1 != ord_b1 :
        
        if choix== "1" :
            ord_a1 -= 1
        if choix =="2" :
            ord_a1 -=2     
        affichage_fils()
        choix : str  =input("Choix : ")
        if chronomètre() != 0 :
            win =True

   
    input("Maintenant, au tour du fil numéro 2. Déplace le avec 1(haut) ou 2(bas).")
    choix_2 : str  =input("Choix :  ")
    choix_2 = choix_invalide(choix_2, 2)
    print()
    chronomètre(5)
    while ord_a2 != ord_b2 :
        
        if choix_2== "1" :
            ord_a2 -= 1
        if choix_2 =="2" :
            ord_a2 -=2     
        affichage_fils()
        choix_2 : str  =input("Choix : ")
        if chronomètre() != 0:
            win = True
    return win


fils()
    
        
        




