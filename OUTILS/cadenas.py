
import random

def cadenas () -> bool :
    succes : bool = False
    code_secret = random.randint(100, 999)
    essais_restants = 5

    print("Il est verrouillé par un code à 3 chiffres. ")
    print("Tu as", essais_restants, "essais pour le trouver.")

    while essais_restants > 0 and not succes :
        proposition = int(input("\nEntre un code à 3 chiffres : "))
        if proposition == code_secret:
            print("CLIC !! Le cadena n'est plus sécurisé ! ")
            succes = True
        elif proposition < code_secret:
            print("Trop petit ! Le code est plus grand..")
        else:
            print("Trop grand ! Le code secret est plus petit..")
        if not succes :
            essais_restants = essais_restants - 1
            print(f"Il te reste {essais_restants} essai.s..")

    if essais_restants == 0 and proposition != code_secret:
        print("\nCadenas bloqué ! T'as trop la rage, mais comme on dit :\nMalheureux aux jeux, heureux en amour. \nLe bon code était : ", code_secret)
    return succes