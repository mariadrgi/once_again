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
    input("Après quelques minutes de trajet, tu entres dans la pharmacie.")
    input("Comme d'habitude, tu prends ta boite de Tukrevpa et tu te rends au comptoire :")
    input("\n'Bonjour monsieur ! Vous savez que le Tukrevpa n'est plus remboursé par la Sécu ?'")
    input("\n'Ha bon ?? Ehh bienn.. Non, à vrai dire je ne savais pas..")
    input(" Mais bon je n'ai pas le choix.'")
    input("\nTu dégaines les vieilles pièces qui traînent au fond de ta veste délavée car dans la précipitation tu as laissé ton porte-feuille chez toi..")
    input("\n'Ça vous fera 9€40 !'")
    input("\n'Je crains ne pas les avoir.. Laissez moi compter..'")
    input("\nTu ne les as en effet pas. Il va falloir négocier pour repartir avec..")
    input("\n'Bon. Je ne me suis pas trompé : je ne les ai pas.")
    input(" Monsieur,", end="", flush=True)
    input(" cela fait maintenant 8 ans que je viens dans cette pharmacie.")
    input(" Êtes vous certain qu'il n'y a aucun moyen de s'arranger ?'")
    input("\n'Mmmhh,", end="", flush=True)
    input(" à vrai dire il me faut exactement 7€46 en petite monnaie pour ma caisse du soir, ")
    input(" sinon je ne peux pas te faire de fleur.'")
    input("Tu comptes tes pièces :")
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
    input("\nLe pharmacien s'impatiente.. Tu as désormais 10 secondes de réflexion pour former les 7€45 avec 7 pièces seulement, par ordre croissant de valeur !")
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
    debut: float = time.time()
    réponse: str = ""
    while réponse == "" and time.time() - debut <= 20:
        réponse = input("Tu as 20 secondes : ").strip()
    temps_ecoule: float = time.time() - debut

    solution_attendue: str = "2,2,2,1,0.2,0.2,0.05"

    if temps_ecoule > 20:
        input("T'es salement lent !")
        input("Le pharmacien s'énerve et t'envoie prendre la porte en t'expliquant qu'il n'a pas ton temps :)")
        if gameState["fatigue"] > 40:
            input(f"Ta fatigue est à {gameState['fatigue']}% et ton énergie à {gameState['energie']}%")
            input("Et en reprenant la route pour te rendre au cimetière, tu vois une barre de céréals sans doute laissée par ton père entre les sièges avants.")
            print("La manger ? \n1) Oui \n2) Non")
            choix: str = input("Choix : ")
            choix = choix_invalide(choix, 2)
            if choix == "1":
                input("Glups..")
                input("Tu sens ta gorge se gonfler.. Tu fais vraiment n'importe quoi quand tu es fatigué..")
                if gameState["jours"] > 0:
                    ascii_dead()
                    ascii_remonter_temps()
                res = 1
            else:
                input("Comme un gros looser, il ne te reste plus qu'à te rendre au cimetière...")
                res = 10
        else:
            input("Comme un gros looser, il ne te reste plus qu'à te rendre au cimetière...")
            res = 10
    elif réponse != solution_attendue:
        input("Tu as tord.")
        input(f"Il fallait écrire '{solution_attendue}'")
        input("Le pharmacien s'énerve et t'envoie apprendre à compter :)")
        input("Comme un gros looser, il ne te reste plus qu'à te rendre au cimetière...")
        res = 10
    else:
        input("'Je te remercie ! Voici votre boite de Tukrevpa ! Bonne dernière journée !'")
        input("'Aurevoir !'")
        input("Attendez ? Pourquoi a-t-il dit cela ? Bref, cela n'a pas d'importance.. Hop les cachets sont avalés")
        if gameState["anti staminique"] == True:
            res = 1
            input("A peine arrivé sur le trottoir, tu sens ton coeur s'emballer et une douleur horrible dans la poitrine..")
            input("TU FAIS UNE OVERDOSE !!")
            if gameState["jours"] > 0:
                ascii_dead()
                ascii_remonter_temps()
        else:
            gameState["anti staminique"] = True
            place = poches_libres(gameState)
            if place in ("1", "2"):
                gameState["poches"][int(place) - 1] = "anti-staminiques"
                afficher_poches(gameState)
            input("Et en reprenant la route pour te rendre au cimetière, tu vois une barre de céréals sans doute laissée par ton père entre les sièges avants.")
            print("La manger ? \n1) Oui \n2) Non")
            choix: str = input("Choix : ")
            choix = choix_invalide(choix, 2)
            if choix == "1":
                input("Glups..")
                input("'Miamm, ça fait un bien fou !'")
                gameState["energie"] += 30
                input(f"Ta fatigue est à {gameState['fatigue']}% et ton énergie à {gameState['energie']}%")
                input("Direction le cimetière !")
                res = 10
            else:
                input("Pas le temps ! Direction le cimetière !")
                res = 10
    return res