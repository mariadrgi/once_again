from OUTILS.choix_invalide import choix_invalide
from OUTILS.poches_libres import poches_libres
from OUTILS.afficher_poches import afficher_poches
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
def page15(gameState: dict) -> int:
    res :int = -2
    print ("Tu es enfin dans le cimetière !")
    input("")
    print (" Tu files droit vers la tombe de ta maman. Malgré ton caractère distrait, tu connais la route par coeur...")
    input("")
    print("Tu arrives dans cette stèle que tu connais si bien, mais un détail te trouble...")
    input("Voilà! Tu te rends compte que l'épitaphe est devenue illisible! Mais comment est-ce possible? ")
    input("")
    print ("Tu t'approches pour  voir cette étrangeté de plus près quand soudain...")
    input("")
    print ("BAM ! Tu reçois un énorme coup derrière la tête, tu sens la douleur puis tout devient noir...")
    input("")
    print ("Tu ouvres les yeux, mais tout est noir !! Et tu suffoques !! C'est quoi ce délire?!!")
    input("")
    print("Tu tatonnes un peu autour de toi, pour constater que tu rencontres une paroi solide de tous les cotés...")
    input("")
    print("On t'a enterré vivant !!")
    input("")
    print("Tu fouilles dans tes poches pour essayer de trouver quelque chose qui pourrait te tirer de là...")
    trouve : bool = False 
    i = 0
    search : str = "cuillère"
    while i<len(gameState['poches']) and not trouve :
        element = gameState['poches'][i]
        i +=1 
        if element == search :
            trouve = True 

    if trouve :
        afficher_poches()
        print("Quelle chance ! Tu vas pouvoir utiliser la cuillère pour creuser un tunnel et sortir d'ici !")
        input("")
        print("Après quelques efforts, te voilà dehors !!")
        input("")
        print ("Veux tu conserver la cuillère au cas où quelqu'un re tente de t'emmurer vivant?")
        input ("")
        print ("1) Oui  2)Non")
        choix_invalide(choix, 2)
        choix : str = input("Choix >")
        if choix == 2 :
            gameState["poches"]["cuillère"]= gameState["poches"]["vide"]
            afficher_poches()

        print(" Tu ferais mieux de vite filer d'ici, tu n'as pas l'air bienvenu...")
        input("")
        print("Direction la maison de papa !")
        res = 11

    else :
        print ("Dommage, tes poches sont remplies de trucs inutiles...")
        input("")
        print ("Il semblerait que tu sois piégé ici...")
        input("")
        print(" Mais qui peut bient te vouloir autant de mal ??")
        input("")
        print("L'air commence à manquer, tu suffoques, c'est la fin...")
        res = 1
        ascii_dead
        ascii_remonter_temps
        

    return res 
        
            
