from OUTILS.choix_invalide import choix_invalide
from OUTILS.afficher_poches import afficher_poches
from OUTILS.chronomètre import chronomètre
from OUTILS.poches_libres import poches_libres
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import time

# Pharmacie

def page12(gameState: dict) -> int:
    res: int = -2
    print("Après quelques minutes de trajet, tu entres dans la pharmacie.")
    input("")
    print("Comme d'habitude, tu prends ta boite de Tukrevpa et tu te rends au comptoire :")
    input("")
    print("\n'Bonjour monsieur ! Vous savez que le Tukrevpa n'est plus remboursé par la Sécu ?'")
    input("")
    print("\n'Ha bon ?? Ehh bienn.. Non, à vrai dire je ne savais pas..")
    input("")
    print(" Mais bon je n'ai pas le choix.'")
    input("")
    print("\nTu dégaines les vieilles pièces qui traînent au fond de ta veste délavée car dans la précipitation tu as laissé ton porte-feuille chez toi..")
    input("")
    print("\n'Ça vous fera 9€40 !'")
    input("")
    print("\n'Je crains ne pas les avoir.. Laissez moi compter..'")
    input("")
    print("\nTu ne les as en effet pas. Il va falloir négocier pour repartir avec..")
    input("")
    print("\n'Bon. Je ne me suis pas trompé : je ne les ai pas.")
    input("")
    print(" Monsieur,", end="", flush=True)
    input("")
    print(" cela fait maintenant 8 ans que je viens dans cette pharmacie.")
    input("")
    print(" Êtes vous certain qu'il n'y a aucun moyen de s'arranger ?'")
    input("")
    print("\n'Mmmhh,", end="", flush=True)
    input("")
    print(" à vrai dire il me faut exactement 7€46 en petite monnaie pour ma caisse du soir, ")
    input("")
    print(" sinon je ne peux pas te faire de fleur.'")
    input("")
    print("Tu comptes tes pièces :")
    input("")
    print(r"""
        .-.           .-.           .-----.           .-------.
    1 x  ( 1 )    2 x  ( 2 )    1 x  /   5   \    2 x  /  10c  \
        '-'           '-'          \         /        \         /
                                    '-----'           '-------'

        .---------.     .---------.     .==============.     .==============.
    3 x  /   20c   \ 1 x /   50c   \ 2 x //  .------.  \\ 3 x //  .------.  \\
        |           |   |           |    ||  | 1 €  |  ||     ||  | 2 €  |  ||
        \         /     \         /     \\  '------'  //     \\  '------'  //
        '---------'     '---------'     '=============='     '=============='
    """)
    input("")
    print("\nLe pharmacien s'impatiente.. Tu as désormais 10 secondes de réflexion pour former les 7€45 avec 7 pièces seulement, par ordre croissant de valeur !")
    time.sleep(5)
    print("\nPour écrire votre réponse rapidement, suivez le schéma suivant : 2€ + 2€ + 50c --> 2,2,0.5")
    time.sleep(5)
    print("Tu devras être rapide, tu n'auras ensuite que 20 secondes pour entrer ta réponse !!")
    time.sleep(4)
    print("Prêt ??")
    time.sleep(2)
    print("Cogitez !")
    time.sleep(0.5)

    chronomètre(10)
    debut = time.time()
    réponse: str = ""
    while réponse == "" and time.time() - debut <= 20:
        réponse = input("Tu as 20 secondes : ").strip()
    temps_ecoule = time.time() - debut

    solution_attendue = "2,2,2,1,0.2,0.2,0.05"

    if temps_ecoule > 20:
        print("T'es salement lent !")
        input("")
        print("Le pharmacien s'énerve et t'envoie prendre la porte en t'expliquant qu'il n'a pas ton temps :)")
        input("")
        if gameState['fatigue'] > 40:
            print(f"Ta fatigue est à {gameState['fatigue']}% et ton énergie à {gameState['energie']}%")
            input("")
            print("Et en reprenant la route pour te rendre au cimetière, tu vois une barre de céréals sans doute laissée par ton père entre les sièges avants.")
            input("")
            print("La manger ? \n1) Oui \n2) Non")
            choix: str = input("Choix : ")
            choix = choix_invalide(choix, 2)
            if choix == "1":
                print("Glups..")
                input("")
                print("Tu sens ta gorge se gonfler.. Tu fais vraiment n'importe quoi quand tu es fatigué..")
                input("")
                if gameState['jours'] > 0:
                    ascii_dead()
                    ascii_remonter_temps()
                res = 1
            else:
                print("Comme un gros looser, il ne te reste plus qu'à te rendre au cimetière...")
                input("")
                res = 10
        else:
            print("Comme un gros looser, il ne te reste plus qu'à te rendre au cimetière...")
            input("")
            res = 10
    elif réponse != solution_attendue:
        print("Tu as tord.")
        input("")
        print(f"Il fallait écrire '{solution_attendue}'")
        input("")
        print("Le pharmacien s'énerve et t'envoie apprendre à compter :)")
        input("")
        print("Comme un gros looser, il ne te reste plus qu'à te rendre au cimetière...")
        input("")
        res = 10
    else:
        print("'Je te remercie ! Voici votre boite de Tukrevpa ! Bonne dernière journée !'")
        input("")
        print("'Aurevoir !'")
        input("")
        print("Attendez ? Pourquoi a-t-il dit cela ? Bref, cela n'a pas d'importance.. Hop les cachets sont avalés")
        input("")
        if gameState["anti staminique"] == True:
            res = 1
            print("A peine arrivé sur le trottoir, tu sens ton coeur s'emballer et une douleur horrible dans la poitrine..")
            input("")
            print("TU FAIS UNE OVERDOSE !!")
            input("")
            if gameState['jours'] > 0:
                ascii_dead()
                ascii_remonter_temps()
        else:
            gameState['anti staminique'] = True
            place = poches_libres(gameState)
            if place in ("1", "2"):
                gameState['poches'][int(place) - 1] = "anti-staminiques"
                afficher_poches(gameState)
            input("")
            print("Et en reprenant la route pour te rendre au cimetière, tu vois une barre de céréals sans doute laissée par ton père entre les sièges avants.")
            input("")
            print("La manger ? \n1) Oui \n2) Non")
            choix: str = input("Choix : ")
            choix = choix_invalide(choix, 2)
            if choix == "1":
                print("Glups..")
                input("")
                print("'Miamm, ça fait un bien fou !'")
                input("")
                gameState['energie'] += 30
                print(f"Ta fatigue est à {gameState['fatigue']}% et ton énergie à {gameState['energie']}%")
                input("")
                print("Direction le cimetière !")
                input("")
                res = 10
            else:
                print("Pas le temps ! Direction le cimetière !")
                input("")
                res = 10
    return res