from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from OUTILS.empocher_clés_maison import empocher_clés_maison
from OUTILS.poches_libres import poches_libres
from ASCII.ascii_parchemin_manuscrit import ascii_parchemin_manuscrit
from ASCII.ascii_maison import jouer_maison_bois_jour

# Devant la maison du père.


def page11(gameState: dict) -> int:
    res: int = -2
    jouer_maison_bois_jour()
    input("Tu es arivé devant la vieille maison de ton père..")
    input("Tu ne te souviens plus de l'endroit où il avait caché les clés de l'entrée..")
    print(
        "\nVeux-tu :"
        "\n1) Consulter tes poches ?"
        "\n2) Ne pas perdre de temps et commencer à chercher"
    )
    choix: str = input("Choix : ")
    choix = choix_invalide(choix, 2)  # par défaut : cas non prévu
    if choix == "1":
        afficher_poches(gameState)
        if gameState["poches"][0] == "tes notes" or gameState["poches"][1] == "tes notes":
            input("Haaa mais oui !")
            ascii_parchemin_manuscrit()
            input("Tu récupères vite la clé !")
            poche_libre : int = poches_libres(gameState)
            if poche_libre == 0 :
                choix : str = ("Quel objet veux-tu lâcher pour empocher la clé ?" \
                f"\n1) {gameState['poches'][0]}"
                f"\n2) {gameState['poches'][1]}")
                choix = choix_invalide(choix,2)
                if choix == "1" and gameState["poches"][0] == "les clés de voiture" :
                    print("Tu retournes laisser tes clés sur le contact !")
                    gameState["poches"][0] = "les clés de la maison"
                    afficher_poches(gameState)
                elif choix == "2" and gameState["poches"][1] == "les clés de voiture" :
                    print("Tu retournes laisser tes clés sur le contact !")
                    gameState["poches"][1] = "les clés de la maison"
                    afficher_poches(gameState)
                elif choix == "1" and gameState["poches"][0] != "les clés de voiture" :
                    print(f"Tu laisse tomber {gameState["poches"][0]} par terre.")
                    gameState["poches"][0] = "les clés de la maison"
                    afficher_poches(gameState)
                elif choix == "2" and gameState["poches"][1] != "les clés de voiture" :
                    print(f"Tu laisse tomber {gameState["poches"][1]} par terre.")
                    gameState["poches"][1] = "les clés de la maison"
                    afficher_poches(gameState)
            elif poche_libre == 1 :
                gameState["poches"][0] = "les clés de la maison"
                afficher_poches(gameState)
            elif poche_libre == 2 :
                gameState["poches"][1] = "les clés de la maison"
                afficher_poches(gameState)
            res = 18
        else:
            input("Mmmh, rien ne semble pouvoir t'aider là dedans..")
            input("Tu entreprends les recherches dans le froid..")
            res = 19
    elif choix == "2":
        input("Tu entreprends les recherches dans le froid..")
        res = 19
    return res