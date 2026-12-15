import time
from ASCII.ascii_matin_effrayant import jouer_rue_lampadaire


def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    print(
        "Bienvenue dans ONCE AGAIN, ravi de vous rencontrer même si vous verrez bien vite que l'on s'est déjà croisés. N'est-ce pas ?? "
        "\nPour répondre à mes nombreuses questions à choix numérotés, ne tape uniquement que le chiffre associé à ton choix !"
    )
    input("Pour avancer dans la lecture, appuie sur la touche 'Entrer'.")
    input("Voilà, tu as compris !")
    nom: str = input("Rafraichis-moi la mémoire, tu es ? ")
    while nom in "" :
        nom = input("DONNE MOI TON NOM ! - ")
    gameState: dict = {
        "meuble_entrée": [],
        "anti staminique": False,
        "jours": 5,
        "tuto": True,
        "nom": nom,
        "fatigue": 70,
        "poches": ["vide", "vide"],
        "energie": 50,
        "page6": False,
        "page10": False
    }
    print(f"A présent {nom}, tu es le seul maître de votre destin, \nTu as deux poches, elles sont vides.\n")
    input("Pour que tu te souviennes de tout, je vais vous redonner une dernière fois le contexte :")
    print("Tu as une trentaine d'année, ton père vous a laissés toi et ta mère, non pas sans émotions, quand tu étais petit pour partir en mission de longue durée avec l'armée de terre.")
    input("Ta mère est décédée il y a une 11 années maintenant et tu as perdu ton père de vu depuis son enterrement..")
    input("Tu vis maintenant la vie que peux de gens désirent, mais que la plupart vivent : dodo, boulot, dodo.")
    input("Enfin, ça c'était avant..")
    return gameState