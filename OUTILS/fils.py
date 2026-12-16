import random 
from OUTILS.choix_invalide import choix_invalide

# jeu pour démarrer la voiture, inspiré de tictactoe et memo_parking, l'ia m'a expliqué comment structurer mon jeu correctement mais n'a pas codé à ma place
def affichage_fils(ord_a1 : int, ord_a2 : int, ord_b1 : int, ord_b2 : int) -> None :
    
  
    a1 : int = 1
    b1 : int = 1
    a2 : int = 2
    b2 : int = 2
    
    dessin : list = [["-----", "-----"],["-----", "-----"],["-----", "-----"],["-----", "-----"],["-----", "-----"]]
    
    for l in range (len(dessin)):
        for c in range(len(dessin[l])):
            if c< len(dessin[l])-1 :
                if l == ord_a1:
                    print(dessin[l][c],a1,"    ", end="")
                elif l == ord_a2:
                    print(dessin[l][c],a2,"    ", end="")
                else:
                    print (dessin[l][c], "     ", end="")
            else :
                if l== ord_b1 :
                    print (b1,dessin[l][c])
                elif l== ord_b2 :
                    print (b2,dessin[l][c])
                else :
                    print(dessin[l][c])

    return None

def fils()-> None :
   
       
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
    cases_vides : list = []
    libre2 : list = [i for i in ligne if i != ord_a2 and i != ord_b1]
    ord_b2 =random.choice(libre2)

    print ("Relie chaque fil à celui qui lui correspond !")
    print("Pour cela, entre le numéro du fil à déplacer puis fais le monter ou descendre en choisissant soit haut (h) ou bas (b).")

   
    print("Commence par t'occuper du fil numéro 1. Déplace le avec 1(haut) ou 2(bas).")
    affichage_fils(ord_a1, ord_a2, ord_b1, ord_b2)
    choix: str = input("Choix : ")
    choix = choix_invalide(choix, 2)
    
    while ord_a1 != ord_b1:
        if choix == "1":
            if ord_a1 > 0:
                if ord_a1 - 1 == ord_a2:
                    if ord_a1 - 2 >= 0:
                        ord_a1 -= 2
                    else:
                        print("Tu ne peux pas sauter au-dessus du fil 2, tu es trop haut !")
                else:
                    ord_a1 -= 1
            else:
                print("Tu es déjà tout en haut ! Essaye de redescendre.")

        if choix == "2":
            if ord_a1 < 4:
                if ord_a1 + 1 == ord_a2:
                    if ord_a1 + 2 <= 4:
                        ord_a1 += 2
                    else:
                        print("Tu ne peux pas sauter en dessous du fil 2, tu es trop bas !")
                else:
                    ord_a1 += 1
            else:
                print("Tu es déjà tout en bas ! Essaye de remonter.")

        affichage_fils(ord_a1, ord_a2, ord_b1, ord_b2)
        if ord_a1 != ord_b1:
            choix = input("Choix : ")
            choix = choix_invalide(choix, 2)

      

    print("Maintenant, au tour du fil numéro 2. Déplace le avec 1(haut) ou 2(bas).")
    affichage_fils(ord_a1, ord_a2, ord_b1, ord_b2)
    choix_2: str = input("Choix :  ")
    choix_2 = choix_invalide(choix_2, 2)

    while ord_a2 != ord_b2:
        if choix_2 == "1":
            if ord_a2 > 0:
                if ord_a2 - 1 == ord_a1:
                    if ord_a2 - 2 >= 0:
                        ord_a2 -= 2
                    else:
                        print("Tu ne peux pas sauter au-dessus du fil 1, tu es trop haut !")
                else:
                    ord_a2 -= 1
            else:
                print("Tu es déjà tout en haut ! Essaye de redescendre.")

        if choix_2 == "2":
            if ord_a2 < 4:
                if ord_a2 + 1 == ord_a1:
                    if ord_a2 + 2 <= 4:
                        ord_a2 += 2
                    else:
                        print("Tu ne peux pas sauter en dessous du fil 1, tu es trop bas !")
                else:
                    ord_a2 += 1
            else:
                print("Tu es déjà tout en bas ! Essaye de remonter.")

        affichage_fils(ord_a1, ord_a2, ord_b1, ord_b2)
        if ord_a2 != ord_b2:
            choix_2 = input("Choix : ")
            choix_2 = choix_invalide(choix_2, 2)

   
    return None
fils()
    
        
        




