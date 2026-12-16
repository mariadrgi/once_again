from OUTILS.choix_invalide import choix_invalide
from OUTILS.poches_libres import poches_libres
from OUTILS.afficher_poches import afficher_poches
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps


def page15(gameState: dict) -> int:
    res: int = -2
    input("Tu es enfin dans le cimetière !")
    input("Tu files droit vers la tombe de ta maman. Malgré ton caractère distrait, tu connais la route par coeur..")
    input("Tu arrives dans cette stèle que tu connais si bien")
    if gameState["poches"][0] == "des Camélias" or gameState["poches"][1] == "des Camélias" :
        input("Tu déposes les fleurs..")
        if gameState["poches"][0] == "des Camélias":
            gameState["poches"][0] == "pétale de Camélia"
        else :
            gameState["poches"][1] == "pétale de Camélia"

    input("un détail te trouble..")
    input("Voilà! Tu te rends compte que l'épitaphe est devenue illisible ! Mais comment est-ce possible ?")
    input("Tu t'approches pour regarder cette étrangeté de plus près quand soudain..")
    input("BAM ! Tu reçois un énorme coup derrière la tête, tu sens la douleur puis tout devient noir..")
    input("Tu ouvres les yeux, mais tout est noir !! Et tu suffoques !! C'est quoi ce délire ?!!")
    input("Tu tatonnes un peu autour de toi, pour constater que tu rencontres une paroi solide de tous les cotés..")
    input("On t'a enterré vivant !!")
    print("Tu fouilles dans tes poches pour essayer de trouver quelque chose qui pourrait te tirer de là..")
    trouve: bool = False
    i: int = 0
    search: str = "cuillère"
    while i < len(gameState["poches"]) and not trouve:
        element: str = gameState["poches"][i]
        i += 1
        if element == search:
            trouve = True

    if trouve:
        afficher_poches(gameState)
        input("Quelle chance ! Tu vas pouvoir utiliser la cuillère pour creuser un tunnel et sortir d'ici !")
        input("Après quelques efforts, te voilà dehors !!")
        energie : int = gameState["energie"]-20
        input(f"Ton énergie en a pris un coup : elle est maintenant à {gameState['energie']} %.")
        input("Veux-tu conserver la cuillère au cas où quelqu'un re tente de t'emmurer vivant?")
        print("1) Oui  \n2)Non")
        choix: str = input("Choix : ")
        choix = choix_invalide(choix, 2)
        if choix == "2":
            # À vérifier selon la structure de gameState["poches"] (liste vs dictionnaire)
            gameState["poches"][i - 1] = "vide"
            afficher_poches(gameState)

        input("Tu ferais mieux de vite filer d'ici, tu n'as pas l'air bienvenu.e..")
        print("Direction la maison de papa !")
        res = 11

    else:
        input("Dommage, tes poches ne contiennent que des trucs inutiles...")
        input("Il semblerait que tu sois piégé.e ici...")
        input("Mais qui peut bient vouloir ta mort comme ça ??")
        print("L'air commence à manquer, tu suffoques, c'est la fin...")
        res = 1
        if gameState["jours"] > 0:
            ascii_dead()
            ascii_remonter_temps()

    return res