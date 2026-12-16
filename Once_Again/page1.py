from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from ASCII.ascii_matin_effrayant import jouer_rue_lampadaire
from ASCII.ascii_calendrier import afficher_calendrier_1_nov

import time

# Tuto puis début de partie classique.

def page1(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu
    
    if gameState["tuto"] == True: # Mène vers une mort obligatoire. 
        jouer_rue_lampadaire()
        afficher_calendrier_1_nov()
        input("Tu ouvres les yeux, tu as froid, le frigo fait du bruit, il y a du brouillard dehors, il fait noir. \nTu regardes l'heure : il est 6h06, sans savoir pourquoi, tu es envahi par un mauvais présentiment..")
        input(f"Fatigue : {gameState['fatigue']}%\nEnergie : {gameState['energie']}%")
        print("\nSur votre table de chevet, des cachets : \n\n1) bleus \n2) verts \nL'un est vos vitamines et l'autre est votre dernier cachet d'anti-staminiques.")

        choix: str = input("\nChoix : ")
        choix = choix_invalide(choix, 2)

        print("\nVous en verrez les effets dans quelques minutes... \n\nVoulez vous : \n\n1) aller au travail coûte que coûte ? \n2) chercher un truc à manger ?")

        choix_2: str = input("\nChoix : ")
        choix_2 = choix_invalide(choix_2, 2)
        if choix_2 == "1":
            res = 3
            gameState["tuto"] = False
        else:
            res = 4
            gameState["tuto"] = False

    else: # Démarre une vraie partie.
        if gameState["jours"] != 0:
            gameState["jours"] -= 1
            gameState["energie"] = 50
            gameState["fatigue"] = 70
            gameState["anti staminique"] = False
            gameState["poches"][0] = "vide"
            gameState["poches"][1] = "vide"
            gameState["meuble_entrée"] = []
            gameState["page6"] = False
            gameState["page10"] = False
            jouer_rue_lampadaire()
            afficher_calendrier_1_nov()
            
            input("Tu ouvres les yeux, tu as froid, le frigo fait du bruit, il y a du brouillard dehors, il fait noir. Tu regardes l'heure : il est 6h06, sans savoir pourquoi, tu es envahi par un mauvais présentiment..")
            input(f"Sur ton plancher : {gameState['jours']} bâtons à la craie...")
            input("Tu as surement fait un mauvais rêve..")
            print("Sur ta table de chevet, des cachets, \n1) ton anti-staminique \n2) tes vitamines \nL'un réduit votre fatigue et l'autre est ton dernier cachet contre tes alergies..")

            choix : str = input("Choix : ")
            choix = choix_invalide(choix, 2)
            if choix == "1":
                gameState["anti staminique"] = True
                input("Vous avalez cela rapidement.")
            if choix == "2":
                gameState["fatigue"] -= 20
                input(f"Fatigue : {gameState['fatigue']}%\nEnergie : {gameState['energie']}%")
            
            choix = input("Tu es légèrement daltonien, et tu as des lunettes te permettant de retrouver une vision claire des couleurs.." \
            "\nSeulement, tu ne peux les porter qu'occasionnelement sinon tu as la gerbe, veux-tu :" \
            "\n1) les emporter dans tes poches ?" \
            "\n2) les laisser ici ? Tu gardes tes poches libres !" \
            "\nChoix : ")
            choix = choix_invalide(choix,2)
            if choix == "1" :
                input("Tu les glisses dans leur boite puis dans ta poche.")
                gameState["poches"][0] = "tes lunettes"
            elif choix =="2" :
                input("Chacun ses décisions..")
            afficher_poches(gameState)
            
            print("\nMaintenant tu es assez fatigué :\n1) Tu te recouches 5 minutes, que cela va-t-il bien changer..")
            time.sleep(0.5)
            print("2) Tu voies que tu as 5 appels manqués de Papa sur ton pc. Depuis quand a-t-il décidé de prendre des nouvelles ? Tu le rappelles..")

            choix_2 = input("Choix : ")
            choix_2 = choix_invalide(choix_2, 2)
            if choix_2 == "1":
                res = 5
            else:
                res = 6
        else:
            res = -1
   
    return res