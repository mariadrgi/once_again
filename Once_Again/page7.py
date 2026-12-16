from OUTILS.choix_invalide import choix_invalide
from OUTILS.poches_libres import poches_libres
from OUTILS.afficher_poches import afficher_poches
from OUTILS.fils import fils 
from OUTILS.fils import affichage_fils
import random
from ASCII.ascii_voiture import jouer_garage_et_capot

# Démarrage de la voiture.

def page7(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu
    input("Tu tentes désespérément de rappeler ton père, mais il ne décroche pas.")
    input("Tu tombes cependant sur un message qu'il t'a laissé sur ton répondeur :")
    input(f" 'Bonjour {gameState['nom']}, j'espère que tu vas bien...' ")
    input("  Cela fait si longtemps que nous ne nous sommes pas parlés...'")
    input("  Mais je vois que tu ne me réponds pas, ce n'est pas grave, je ne dois pas te manquer.")
    input("  J'ose au moins espérer que ta pauvre mère te manque...'")
    input("  Enfin bref, j'ai un service à te demander : '")
    input("  Peux -tu passer à la maison afin de t'assurer que tout est en bon état?? Normalement je m'en occupe, mais je serai absent quelques jours...'")
    input("  Je compte sur toi !'")
    input("  *Biiip... Fin du message*")
    input("C'est étrange, tu n'es pas retourné dans cette maison depuis le décès de ta maman.. Et ton père non plus normalement. ")
    input("Quoique, vous avez à peine échangé 2 mots depuis ce tragique évènement.. Peut-être juste qu'il ne te l'avait pas dit..")
    input("Tu es déjà en retard pour le travail : autant ne pas y aller, tu diras que tu étais malade.")
    input("Tu te diriges vers le garage.")
    jouer_garage_et_capot()
    input("Tu montes dans ta voiture pour partir mais.. Mais elle ne démarre pas.")
    input("Tu soulèves le capot pour voir si il y a un problème..")
    input(""" 
      [ CAPOT SOULEVÉ ]
  +-------------------------+
  | [BATTERIE]     [MOTEUR] |
  |   +    -         | |    |
  |   |    |         | |    |
  |   +----+---x  x--+ |    |
  |        |           |    |
  |        +---x  x----+    |
  +-------------------------+
    (O)               (O)
    """)
    input(" Les fils ont été sectionnés !!! Comment est-ce possible???")
    input(" Bon, peu importe... Tu tentes de les reconnecter. Pour cela, relie le bout d'un fil à l'autre morceau correspondant.")
    if gameState["poches"][0] != "tes lunettes" :    
        input(" Mais attention, tu n'as pas tes lunettes, donc même si tu as réussi, il y a une chance sur 4 que tu aies fait n'importe quoi...")
    else :
        input(" Tu dégaines tes lunettes de champion !")
    input(" À toi de jouer !")
    fils()
    if gameState["poches"][0] != "tes lunettes" :  
        pb = random.randint(1,4)
    else :
        pb = 2
    if pb == 1 :
        input("Dommage ! Tu avais l'impression d'avoir réussi, mais il semblerait que le moteur ne veuille pas fonctionner...")
        input("Tu es vraiment bigleux !")
        input("Tu décides alors de te rendre à pied chez le fleuriste et de retenter ta chance avec la voiture plus tard.")
        res = 14

    elif pb != 1 :
        input("Bravo ! Tu as réussi à faire démarrer le moteur !")
        if gameState["poches"][0] == "tes lunettes" :
            input("Tu ranges tes lunettes.")
        choix : str = input("Veux-tu, à présent :" \
        "\n1) te rendre directement chez ton père ?" \
        "\n2) passer à la pharmacie pour reprendre des anti-staminiques ? Il en vaut mieux trop que pas assez !")
        choix = choix_invalide(choix,2)
        if choix == "1" :
            res = 11
            input("Tu fais vrombir le moteur direction l'ancienne demeure familiale..")
        elif choix == "2" :
            input("Tu fais vrombir le moteur direction la pharmacie..")
            res = 12
    return res