from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from OUTILS.empocher_clés_maison import empocher_clés_maison
from ASCII.ascii_parchemin_manuscrit import ascii_parchemin_manuscrit
from ASCII.ascii_maison import jouer_maison_bois_jour

# Devant le maison du père


def page11(gameState: dict) -> int:
    res: int = -2
    jouer_maison_bois_jour()
    input("Tu es arivé devant la vieille maison de ton père..")
    input("Tu ne te souviens plus de où est-ce qu'il avait caché les clés de l'entrée")
    print(
        "Veux-tu :"
        "\n1) Consulter tes poches ?"
        "\n2) Ne pas perdre de temps et commencer à chercher"
    )
    choix: str = input("Choix : ")
    choix = choix_invalide(choix, 2)  # par défaut : cas non prévu
    if choix == "1":
        afficher_poches(gameState)
        if gameState["poches"][0] == "note" or gameState["poches"][1] == "note":
            input("Haaa mais oui !")
            ascii_parchemin_manuscrit()
            input("Tu récupères vite la clé !")
            empocher_clés_maison(gameState)
            res = 18
        else:
            input("Mmmh, rien ne semble pouvoir t'aider là dedans..")
            print("Tu entreprends les recherches dans le froid..")
            res = 19
    elif choix == "2":
        input("Tu entreprends les recherches dans le froid..")
        res = 19
    return res