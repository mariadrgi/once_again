from ASCII.ascii_gameover import ascii_gameover
from OUTILS.choix_invalide import choix_invalide
import time
def page1(gameState: dict) -> int:
    
    res: int = -2  # par défaut : cas non prévu
    
    if gameState["tuto"] == True:
        print("Tu ouvres les yeux, tu as froid, le frigo fait du bruit, il y a du brouillard dehors, il fait noir. Tu regardes l'heure : il est 6h06, sans savoir pourquoi, tu es envahi par un mauvais présentiment...")
        input("")
        print(f"Fatigue : {gameState['fatigue']}%\nEnergie : {gameState['energie']}%.")
        input("")
        print("\nSur votre table de chevet, des cachets : \n\n1) bleus \n2) verts \nL'un est vos vitamines et l'autre est votre dernier cachet d'anti-staminiques.")
        
        choix: str = input("\nChoix : ")
        choix_invalide(choix, 2)
        
        print("Vous en verrez les effets dans quelques minutes... \n\nVoulez vous : \n\n1) aller au travail coûte que coûte ? \n2) chercher un truc à manger ?")

        choix_2: str = input("\nChoix : ")
        choix_invalide(choix_2, 2)
        if choix_2 == "1":
            res = 3
            gameState["tuto"] = False
        elif choix_2 == "2":
            res = 4
            gameState["tuto"] = False
    
    else:
        if gameState["jours"] != 0:
            gameState["jours"] -= 1
            gameState["energie"] = 50
            gameState["fatigue"] = 70
            print("Tu ouvres les yeux, tu as froid, le frigo fait du bruit, il y a du brouillard dehors, il fait noir. Tu regardes l'heure : il est 6h06, sans savoir pourquoi, tu es envahi par un mauvais présentiment..")
            input("")
            print("Tu as surement fait un mauvais rêve..")
            input("")
            print("Sur ta table de chevet, des cachets, 1) ton anti-staminique et 2) tes vitamines \nL'un réduit votre fatigue et l'autre est votre dernier cachet contyre t'es alergies..")

            choix: str = input("Choix : ")
            choix_invalide(choix, 2)
            if choix == "1":
                print("Maladroit comme vous êtes, vous le faite tomber sous votre lit !!!")
                input("")
                print(f"Fatigue --> {gameState['fatigue']}%")
                input("")
            if choix == "2":
                gameState['fatigue'] -= 20
                print(f"Fatigue : {gameState['fatigue']}%\nEnergie : {gameState['energie']}%.")
                input("")
            print("Maintenant :\n1--Tu te recouches 5 minutes, que cela va-t-il bien changer…")
            time.sleep(2)
            print("2--Tu voies que tu as 5 appels manqués de Papa sur ton pc. Depuis quand a-t-il décidé de prendre des nouvelles ? Tu le rappelles…")
        
            choix_2: str = input("Choix : ")

            if choix_2 == "1":
                res = 5
            elif choix_2 == "2":
                res = 6
            else: 
                res = 1
                print("Choix invalide")
        else:
            ascii_gameover()
            input("")
            
    return res