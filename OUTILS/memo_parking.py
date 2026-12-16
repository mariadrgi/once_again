import random
from OUTILS.chronomètre import chronomètre

# Mini-jeu entièrement codé à la main (sans IA) en s'inspirant de la fonction jeu_ttt dans le fichier tictactoe.py, notemment pour l'affichage des listes..

def memo_parking () -> int :
    abscisses : list = ["A","B","C","D","E","F","G","H","I","J"]
    ordonnées : list = ["1","2","3","4","5","6","7","8","9","10"]
    première_rangée : list = [" X"] *10
    abscisse_place : str = random.choice(["A","B","C","D","E","F","G","H","I","J"])
    ordonnée_place : str = random.choice(["1","2","3","4","5","6","7","8","9","10"])
    print("   ", end = "")
    for i in range(len(abscisses)) :
        print( abscisses[i], sep = "" , end = " " )
    print()
    
    for i in range (int(ordonnée_place)-1) :
        if (int(ordonnées[i])) < 10 :
            print(ordonnées[i],sep ="" ,end= " ")
        else :
            print(ordonnées[i],sep ="" ,end= "")
        for j in range (len(première_rangée)) :
            print(première_rangée[i],sep="",end="")
        print()
    if int(ordonnée_place) < 10 :
        print (ordonnée_place, end=" ")
    else :
        print (ordonnée_place, end="")
    abscisse_random : int = random.randint(0,9)
    première_rangée[abscisse_random] = " O"
    for i in range (len(première_rangée)) :
        print(première_rangée[i],end= "", sep="")
    print()
    première_rangée[abscisse_random] = " X"
    if int(ordonnée_place) < 10 :
        for i in range (10 - int(ordonnée_place)) :
            if (i+ int(ordonnée_place)) < 9 :
                print (ordonnées[i+ int(ordonnée_place)], end=" ", sep="")
            else :
                print (ordonnées[i+ int(ordonnée_place)], end="", sep="")
            for j in range (len(première_rangée)) :
                print(première_rangée[j],end="",sep="")
            print()
    coordonnées_place : list = [(abscisses[abscisse_random]), ordonnée_place]
    print()
    chronomètre(4)
    print("\n" * 1000)
    print("As-tu vu la place de parking ??")
    choix_abscisse : str = input("Entre l'abscisse de la place : ")
    while choix_abscisse not in abscisses :
        choix_abscisse = input("Vous devez entrer une lettre majuscule : ")
    choix_ordonnée : str = input("Entre l'ordonnée de la place : ")
    while choix_ordonnée not in ordonnées :
        choix_ordonnée = input("Vous devez entrer un nombre / chiffre compris entre 1 et 10 : ")
    if choix_abscisse == coordonnées_place[0] and choix_ordonnée == coordonnées_place[1] :
        print("Bien joué !! Tu te gares enfin !")
        succès : int = 1 
    else : 
        print("Ouvres tes yeux la prochaine fois, quelqu'un s'est garé dans la seul place disponible !!")
        succès : int = 0
    return succès

