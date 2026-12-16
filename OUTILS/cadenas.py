
import random

def cadenas () :
    
    code_secret = random.randint(100, 999)
    essais_restants = 5

    print("Il est verrouillé par un code à 3 chiffres.")
    print("Tu as", essais_restants, "essais pour le trouver.")

    
    while essais_restants > 0:
        
        proposition = int(input("\nEntre un code à 3 chiffres : "))

        
        if proposition == code_secret:
            print("CLIC ! Bravo, tu as déverrouillé le cadenas !")
            break  
        elif proposition < code_secret:
            print(" Trop petit ! Le code secret est plus grand.")
        else:
            print(" Trop grand ! Le code secret est plus petit.")

        
        essais_restants = essais_restants - 1
        print("Il te reste", essais_restants, "essai(s).")

    
    if essais_restants == 0 and proposition != code_secret:
        print("\n Cadenas bloqué ! Le bon code était :", code_secret)