from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from OUTILS.chronomètre import chronomètre
from ASCII.ascii_horloge import ascii_horloge
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import time

def page14(gameState: dict) -> int:
    res : int = -2
    print("Après quelques minutes de trajet, tu entres dans la pharmacie.")
    time.sleep(4)
    print("Comme d'habitude, tu prends ta boite de Tukrevpa et tu te rends au comptoire :")
    time.sleep(4)
    print("\n'Bonjour monsieur ! Vous savez que le Tukrevpa n'est plus remboursé par la Sécu ?'")
    time.sleep(4)
    print("\n'Ha bon ?? Ehh bienn.. Non, à vrai dire je ne savais pas..")
    time.sleep(4)
    print(" Mais bon je n'ai pas le choix.'")
    time.sleep(4)
    print("\nTu dégaines les vieilles pièces qui traînent au fond de ta veste délavée car dans la précipitation tu as laissé ton porte-feuille chez toi..")
    time.sleep(6)
    print("\n'Ça vous fera 9€40 !'")
    time.sleep(4)
    print("\n'Je crains ne pas les avoir.. Laissez moi compter..'")
    time.sleep(4)
    print("\nTu ne les as en effet pas. Il va falloir négocier pour repartir avec..")
    time.sleep(4)
    print("\n'Bon. Je ne me suis pas trompé : je ne les ai pas.")
    time.sleep(4)
    print(" Monsieur,",end="", flush=True)
    time.sleep(1)
    print(" cela fait maintenant 8 ans que je viens dans cette pharmacie.")
    time.sleep(4)
    print(" Êtes vous certain qu'il n'y a aucun moyen de s'arranger ?'")
    time.sleep(4)
    print("\n'Mmmhh,",end="", flush=True)
    time.sleep(4)
    print(" à vrai dire il me faut exactement 7€46 en petite monnaie pour ma caisse du soir, ")
    time.sleep(4)
    print(" sinon je ne peux pas te faire de fleur.'")
    time.sleep(4)
    print("Tu comptes tes pièces :")
    time.sleep(4)
    print(r"""      .-.            .---.           .-----.            .-----.
    1 x  ( 1 )    2 x   (  2  )    1 x  /   5   \     2 x   /  10c  \
        '-'            '---'          \       /           \       /
                                        '-----'             '-----'

        .-------.            .-------.            .===========.            .============-.
    3 x  /   20c   \     1 x  /   50c   \     2 x  //  .-----.  \\     3 x  //   .-----.    \\
        |         |          |         |         ||  /  1 €  \  ||         ||   /  2 €  \    ||
        \         /          \         /         ||  \       /  ||         ||   \       /    ||
        '-------'            '-------'           \\  '-----'  //           \\   '-----'    //
                                                    '==========='             '============-'""")
    print("\nLe pharmacien s'impatiente.. Tu as désormais 10 secondes de réflexion pour former les 7€46 avec 8 pièces seulement, par ordre croissant de valeur !")
    time.sleep(6)
    print("\nPour écrire votre réponse rapidement, suivez le schéma suivant : 2€ + 2€ + 50c --> 2,2,0.5")
    time.sleep(6)
    print("Tu devras être rapide, tu n'auras que 13 secondes pour entrer ta réponse !!")
    time.sleep(4)
    print("Prêt ??")
    time.sleep(2)
    print("Cogitez !")
    time.sleep(0.5)
    chronomètre(10)
    debut = time.time()
    réponse : str = ""
    réponse = input("Tu as 13 secondes : ")
    if time.time() - debut > 13:
        print("T'es salement lent !")
        time.sleep(3)
        print("Le pharmacien s'énerve et t'envoie prendre la porte en t'expliquant qu'il n'a pas ton temps :)")
        time.sleep(2)
        if gameState['fatigue'] > 40 :
            print(f"Ta fatigue est à {gameState['fatigue']}% et ton énergie à {gameState['energie']}%")
            time.sleep(2)
            print("Et en reprenant la route pour te rendre au cimetière, tu vois une barre de céréals sans doute laissée par ton père entre les sièges avants.")
            time.sleep(6)
            print("La manger ? \n1) Oui \n2) Non")
            choix : str = input("Choix : ")
            choix_invalide(choix,2)
            if choix == "1" :
                print("Glups..")
                time.sleep(2)
                print("Tu sens ta gorge se gonfler.. Tu fais vraiment n'importe quoi quand tu es fatigué..")
                time.sleep(4)
                ascii_dead
                ascii_remonter_temps
                res=1
            else :
                print("Comme un gros looser, il ne te reste plus qu'à te rendre au cimetière...")
                time.sleep(4)
                res=10
        else :
            print("Comme un gros looser, il ne te reste plus qu'à te rendre au cimetière...")
            time.sleep(4)
            res=10
    elif réponse not in "2,2,2,1,0.2,0.2,0.05,0.01" :
        print("Tu as tord.")
        time.sleep(2)
        print("Il fallait écrire '2,2,2,1,0.2,0.2,0.05,0.01'")
        time.sleep(3)
        print("Le pharmacien s'énerve et t'envoie apprendre à compter :)")
        time.sleep(3)
        print("Comme un gros looser, il ne te reste plus qu'à te rendre au cimetière...")
        time.sleep(4)
        res=10
    else :
        print("'Je te remercie ! Voici votre boite de Tukrevpa ! Bonne dernière journée !'")
        time.sleep(3)
        print("'Aurevoir !'")
        time.sleep(2)
        print("Attendez ? Pourquoi a-t-il dit cela ? Bref, cela n'a pas d'importance.. Hop les cachets sont avalés")
        gameState['anti staminique']=True
        time.sleep(5)
        print("Et en reprenant la route pour te rendre au cimetière, tu vois une barre de céréals sans doute laissée par ton père entre les sièges avants.")
        time.sleep(6)
        print("La manger ? \n1) Oui \n2) Non")
        choix : str = input("Choix : ")
        choix_invalide(choix,2)
        if choix == "1" :
            print("Glups..")
            time.sleep(2)
            print("'Miamm, ça fait un bien fou !'")
            time.sleep(4)
            gameState['energie']+=30
            print(f"Ta fatigue est à {gameState['fatigue']}% et ton énergie à {gameState['energie']}%")
            time.sleep(3)
            print("Direction le cimetière !")
            res=10
        else :
            print("Pas le temps ! Direction le cimetière !")
            time.sleep(4)
            res=10
    return res
    


    
                





    


    