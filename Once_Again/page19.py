from OUTILS.choix_invalide import choix_invalide
from ASCII.ascii_horloge_aprem import ascii_horloge
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps



def page19(gameState: dict) -> int:
    res: int = -2     
    ascii_horloge()
    ancienne_fatigue : str = str(gameState["fatigue"])
    ancienne_energie : str = str(gameState["energie"])
    gameState["fatigue"] += 20
    gameState["energie"] -= 20
    print("Cela fait maintenant 1h que tu cherches dans relâche et tu commences à fatiguer.. Quand tu te souviens que ton père laissait toujours une échelle derrière la maison pour passer par la fenêtre de l'étage qui ne ferme pas, au cas où..")
    input("")
    print("Tu te sens ainsi :" \
    f"\n\nFatigue : {ancienne_fatigue}% --> {gameState["fatigue"]}%"
    f"\nEnergie : {ancienne_energie}% --> {gameState["energie"]}%")
    input("")
    print("Veux-tu :" \
    "\n1) Continuer à chercher la clé ?" \
    "\n2) Rentrer en prenant l'échelle ?")
    choix : str = input("Choix : ")
    choix=choix_invalide(choix,2)
    if choix == 1 :
        print("Au bout de 5 minutes tu soulèves enfin un pot de fleur et trouves enfin cette grosse clé !!")
        ancienne_fatigue : str = str(gameState["fatigue"])
        ancienne_energie : str = str(gameState["energie"])
        gameState["fatigue"]+=10
        gameState["energie"]-=10
        print("Tu as perdu beaucoup d'énergie et tu te sens ainsi :" \
        f"\n\nFatigue : {ancienne_fatigue}% --> {gameState["fatigue"]}%"
        f"\nEnergie : {ancienne_energie}% --> {gameState["energie"]}%")
        input("")
        res=18
    elif choix == 2 :
        print("Tu t'approches de l'échelle et entreprends l'ascension.")
        input("")
        print("Malgré ta mentalité Kaizen, tu sens que les barreaux sont assez fébriles sous tes pieds.")
        input("")
        print("Au milieu de l'échelle, tu t'apperçois qu'ils ont soigneusement été sciés par derrière et..")
        input("")
        print("CRACK !")
        input("")
        print("Tu dégringoles à travers tous les barreaux qui t'arraches le dos.")
        input("")
        print("Pendant que tu t'étouffes dans ton sang, la colonne en morceaux et un barreau dans le poumon, tu te demandes qui peut vouloir ta mort comme cela..")
        input("")
        res=1
        if gameState['jours'] > 0:
            ascii_dead()
            ascii_remonter_temps()
    return res


        

