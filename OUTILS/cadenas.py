
import random

def cadenas () :
    
    code_secret = random.randint(100, 999)
    essais_restants = 5

    print("Il est verrouillé par un code à 3 chiffres.")
    print("Tu as", essais_restants, "essais pour le trouver.")

    # 2. Boucle de jeu tant qu'il reste des essais
    while essais_restants > 0:
        # Demander un nombre au joueur et le convertir en entier (int)
        proposition = int(input("\nEntre un code à 3 chiffres : "))

        # Vérifier la proposition
        if proposition == code_secret:
            print("🔓 CLIC ! Bravo, tu as déverrouillé le cadenas !")
            break  # Sort de la boucle car le joueur a gagné
        elif proposition < code_secret:
            print("❌ Trop petit ! Le code secret est plus grand.")
        else:
            print("❌ Trop grand ! Le code secret est plus petit.")

        # Enlever un essai
        essais_restants = essais_restants - 1
        print("Il te reste", essais_restants, "essai(s).")

    # 3. Si la boucle se termine sans avoir trouvé le code
    if essais_restants == 0 and proposition != code_secret:
        print("\n💥 Cadenas bloqué ! Le bon code était :", code_secret)