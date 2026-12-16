import random 
def fils() -> bool :
    win :bool = False 
    essais :int  = 0
   
    print ("Reliez chaque fil à celui qui lui correspond !")
    print("Pour cela, entrez le numéro du fil à déplacer puis faites le monter ou descendre en choisissant soit haut (h) ou bas (b).")
    colonne : list = ["A", "B"]
    ligne : list = [0, 1, 2, 3, 4]
    
    a1 : int = 1
    b1 : int = 1
    ord_a1 = random.choice(ligne)
    libre1 : list = [i for i in ligne if i != ord_a1]
    ord_b1 =random.choice(libre1)
    abs_a1 = colonne[0] 
    abs_b1 = colonne[1]
    
    cases_vides : list = []
    for i in range (len(ligne)):
        
        if ligne[i] != abs_a1 :
            cases_vides.append(ligne[i])
    
    a2 : int = 2
    b2 : int = 2
    ord_a2 = random.choice(cases_vides)
    libre2 : list = [i for i in cases_vides if i != ord_a2]
    ord_b2 =random.choice(libre2)
    abs_a2 = colonne[0]
    abs_b2 = colonne[1]
        

    dessin : list = [["-----", "-----"],["-----", "-----"],["-----", "-----"],["-----", "-----"],["-----", "-----"]]
    
    for l in range (len(dessin)):
        for c in range(len(dessin[l])):
            if c< len(dessin[l])-1 :
                if l == ord_a1:
                    print(dessin[l][c],a1,"  ", end="")
                else:
                    print (dessin[l][c], "    ", end="")
            else :
                if l== ord_b1 :
                    print (b1,dessin[l][c])
                else :
                    print(dessin[l][c])

    
                
            

fils()



