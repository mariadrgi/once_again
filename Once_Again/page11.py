from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from OUTILS.empocher_clés_maison import empocher_clés_maison
from ASCII.ascii_parchemin_manuscrit import ascii_parchemin_manuscrit

# Devant le maison du père

def page11(gameState: dict) -> int:
    res: int = -2     
    print("Tu es arivé devant la vieille maison de ton père..")
    input("")
    print("Tu ne te souviens plus de où est-ce qu'il avait caché les clés de l'entrée")
    input("")    
    print("Veux-tu :" \
    "\n1) Consulter tes poches ?" \
    "\n2) Ne pas perdre de temps et commencer à chercher")
    choix : str = input("Choix : ")
    choix = choix_invalide(choix,2)         # par défaut : cas non prévu
    if choix == "1" :
        afficher_poches(gameState)
        input("")
        if gameState["poches"][0] or gameState["poches"][1] == "vos notes" :
            print("Haaa mais oui !")
            input("")
            ascii_parchemin_manuscrit()
            print("Tu récupères vite la clé !")
            input("")
            empocher_clés_maison(gameState)
            res = 18
        else :
            print("Mmmh, rien ne semble pouvoir t'aider là dedans..")
            input("")
            print("Tu entreprends les recherches dans le froid..")
            res=19
    elif choix == "2" : 
        print("Tu entreprends les recherches dans le froid..")
        input("")
        res=19
    return res

        

