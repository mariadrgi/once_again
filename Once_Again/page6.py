import time
from OUTILS.choix_invalide import choix_invalide
def page6(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    essais : int= 0 
    secret : str = "2121"
    trouve : bool= False

    print (" Les 5 appels manqués te préoccupent énormément...")
    time.sleep(1)
    print (" Tu remarques que suite à une mise à jour, ton téléphone te redemande d'entrer ton code PIN... \nPourquoi fallait-il que ca tombe aujourd'hui??")
    time.sleep(2)
    print (" Mais... Quel est ton code PIN, déjà ?? 1234? Non, trop simple... Arghhhh !!!")
    time.sleep(1)
    print (" Tu sais seulement que les chiffres du code sont compris entre 0 et 5 ! \nMais attention, au bout de 3 tentatives, le téléphone est bloqué !")
    time.sleep(3)
    print("Tu te rappelles que dans ta coque de téléphone tu avais écris des indices pour t'en souvenir !")
    time.sleep(2)
    print("Les voici :" 
    """ +======================================================================+
        |                              Codes PIN                               |
        | Chiffre 1 : # | Chiffre 2 : ¤ | Chiffre 3 : & | Chiffre 4 : @        |
        +======================================================================+
        | VERI | CIBLE             | CONDITION LOGIQUE                         |
        +------+-------------------+-------------------------------------------+
        |  [A] | Somme totale      | # + ¤ + & + @ == 6                        |
        |  [B] | # vs ¤            | # > ¤  (# strictement plus grand)         |
        |  [C] | & (parité)        | & % 2 == 0  (& est un chiffre pair)       |
        |  [D] | @ vs ¤            | @ == ¤  (@ est egal a ¤)                  |
        +------+-------------------+-------------------------------------------+
        | AIDE RAPIDE :                                                        |
        |  Somme = 6 => au - 2 chiffres égaux à 1 ex : {3,1,1,1} / {2,2,1,1}   |
        +======================================================================+""")

   
    
    while essais< 3 and not trouve :
        
        mdp : str = input("Code PIN : ")
        essais +=1 
        if  not mdp.isdigit():
            print("T'as déjà vu un PIN de téléphone avec autre chose que des chiffres ??!")
            mdp=input("Code PIN : ")
        if mdp == secret:
            trouve=True
            print ("Téléphone dévérouillé")
        else:
            print ( "PIN erroné")
        
            

    if trouve == True :
        res= 7
    else :
        res= 11 

    return res 
