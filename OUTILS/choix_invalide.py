
# Gère le cas où l'utilisateur entre du texte qui n'est pas dans les réponses numérotées attendues.

def choix_invalide(choix: str, nombre_de_rep_poss: int) -> str:
    valides = {str(i) for i in range(1, nombre_de_rep_poss + 1)}
    while choix not in valides:
        print("Choix invalide")
        choix = input("Nouveau choix : ")
    return choix