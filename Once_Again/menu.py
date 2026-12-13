import time
def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    print("Bienvenue dans ONCE AGAIN, ravi de vous rencontrer même si vous verrez bien vite que l'on s'est déjà croisés. N'est-ce pas ?? \nPour répondre à mes nombreuses questions à choix numérotés, ne tape uniquement que le chiffre associé à ton choix !")
    print("Pour avancer dans la lecture, appuie sur la touche 'Entrer'.")
    input("")
    print("Voilà, tu as compris !")
    input("")
    nom: str = input("Rafraichissez moi la mémoire, vous êtes ? ")
    gameState: dict = {
        "meuble_entrée" : [],
        "anti staminique": False,
        "jours": 5,
        "tuto": True,
        "nom": nom,
        "fatigue": 70,
        "poches": ["vide", "vide"],
        "energie": 50,
        "page6" : False
        }
    print(f"A présent {nom}, vous êtes le seul maître de votre destin, \nVous avez deux poches, elles sont vides.\n")
    return gameState
