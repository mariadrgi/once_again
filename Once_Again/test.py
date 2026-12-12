import random
import time


def mini_jeu_serrure():
    print("\n--- MINI-JEU : OUVRE LE TIROIR ! ---")
    print("Aligne la clé (C) sur la serrure ([S]) !")
    print("Commandes : 'q' (gauche), 'd' (droite), puis ENTRÉE.")

    serrure = 5  # La serrure est au milieu (position 5)
    cle = random.choice([1, 2, 8, 9])  # La clé démarre sur un côté
    essais = 8  # Tu as 8 mouvements avant que le bruit ne se rapproche

    while essais > 0:
        # 1. On dessine la ligne de 0 à 10 dans le terminal
        ligne = ["."] * 11
        ligne[serrure] = "[S]"
        ligne[cle] = "C"
        print("\n" + " ".join(ligne))
        print(f"Essais restants : {essais}")

        # 2. On vérifie si la clé est dans la serrure
        if cle == serrure:
            print("\nCLIC !! La clé tourne dans la serrure !")
            return True

        # 3. Le joueur choisit un mouvement
        choix = input("Action (q = gauche / d = droite) : ").lower()
        if choix == "q":
            cle -= 1
        elif choix == "d":
            cle += 1
        else:
            print("Tu paniques et appuies sur la mauvaise touche !")

        # 4. Effet "main qui tremble" (décalage aléatoire de -1, 0 ou +1)
        tremblement = random.choice([-1, 0, 0, 1])
        cle += tremblement
        if tremblement != 0:
            print("*Ta main tremble et fait dévier la clé...*")

        # On empêche la clé de sortir des limites (0 à 10)
        cle = max(0, min(10, cle))
        essais -= 1

    # Si la boucle se termine sans succès
    return False
mini_jeu_serrure()