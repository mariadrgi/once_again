from ASCII.ascii_camélias import jouer_bouquet_camelias
from OUTILS.poches_libres import poches_libres
from OUTILS.afficher_poches import afficher_poches
from OUTILS.remplacer_contenu_poches import remplacer_contenu_poches


def page14(gameState: dict) -> int:
    res: int = -2
    input("Tu es arrivé chez le fleuriste !")
    input("A travers la vitrine tu vois des tas et des tas de bouquets tous plus superbes les uns que les autres.")
    input("Pourquoi pas acheter un bouquet ? Tu pourras ainsi rendre visite à ta mère au cimetière.")
    input("Mais maman avait une fleur préférée... C'était quoi déjà?")
    input("Voici un énigme à résoudre pour trouver le nom de cette fleur : \n Je m'ouvre quand le gel s'installe, sans parfum ni épine pour me défendre,"
    "\n Portant des pétales nets d'un rouge ou d'un blanc glacé —"
    "\n Et mon nom rappelle une héroïne de roman que la nuit réclamait.")
    input(" A toi de jouer ! Tu as 3 essais pour deviner le nom de la fleur.")
    input("Veille à bien taper le nom sans déterminant devant.")
    secret : list = ["camélia", "camélias", "camelia", "Camélia", "Camelia", "Camélias", ]
    trouve : bool = False
    essais : int = 0
    while essais < 3 and not trouve:
            fleur: str = input("Ta réponse : ")
           
    
            essais += 1
            if fleur in secret:
                trouve = True
                input("Bien joué!! Tu en achètes un bouquet.")
                jouer_bouquet_camelias()
                
                poches_libres(gameState)
                remplacer_contenu_poches(gameState, "des Camélias")
                res =10
            elif fleur not in secret and essais <3:
                print ("Raté ! Voici un indice pour t'aider :")
                if essais == 1 :
                     print(" Indice 1 : Le nom de la fleur commence par la lettre C.")

                if essais == 2:
                     print ("Indice 2 : Le nom de la fleur finit par la lettre A. ")

    if  not trouve :
        input("Raté ! Bon, tu ne vas pas aller  rendre visite à maman les mains vides... Autant aller directement chez ton père!")
        print("Tu passes chez toi pour récupérer ta voiture et te mets en route sans plus tarder. ")
        res =11      
    
    return res

    