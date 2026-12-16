import random

# Fais à la main mais aide de l'IA pour régler des soucis d'affichage.

def jeu_serrure () -> bool :
    clé : int = random.choice([1,2,3,12,13,14])
    serrure : int = 7
    essais = 9
    print("Dirigez vite la clé vers la serrure !!")
    succès : bool = False

    while essais != 0 and clé != serrure :
        essais -= 1
        ligne : list = ["."]*15
        ligne[clé] = "(C)"
        ligne[serrure] = "(S)"
        for i in range (len(ligne)) :
            print(ligne[i],sep="",end="",flush = True)
        tremblement = random.choice([1,-1,0])
        direction : str = input("\nDroite : 'd'\nGauche : 'q'\nChoix : ")
        while direction not in ["q","d"] :
            direction = input("Entre bien uniquement 'q' ou 'd' !!\nChoix : ")
        if direction == "d" :
            clé += 1 + tremblement
        elif direction == "q" :
            clé -= 1 + tremblement
        if clé != serrure and essais != 0 :
            print("Le bruit se rapproche ! Tu n'as plus que",essais,"essais !!")
        if clé != serrure and essais == 0 :
            print("Le bruit se rapproche ! Tu n'as plus le temps d'essayer !")
    if clé == serrure :
        print("Click ! Le tiroir s'ouvre enfin !!")
        succès = True
    elif essais == 0 :
        print("Tu sens une présence derrière toi..")
        input("")
        print("Tu essais de faire volte face mais tout devient noir en 1 seconde..")
    return succès

