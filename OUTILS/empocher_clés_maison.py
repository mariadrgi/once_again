from OUTILS.poches_libres import poches_libres  
from OUTILS.choix_invalide import choix_invalide  
from OUTILS.afficher_poches import afficher_poches

# Pour avoir une page 19 plus lisible.

def empocher_clés_maison (gameState : dict) -> None :
    poche_libre : int = poches_libres(gameState)
    if poche_libre == 0 :
        choix : str = input("Quel objet veux-tu lâcher pour empocher la clé ?" \
        f"\n1) {gameState['poches'][0]}" \
        f"\n2) {gameState['poches'][1]}"
        "\nChoix : ")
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
    input("")