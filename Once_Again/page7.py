from OUTILS.choix_invalide import choix_invalide
from OUTILS.input import input
from OUTILS.poches_libres import poches_libres
from OUTILS.afficher_poches import afficher_poches


def page7(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu
    print("Tu as pu dévérouiller ton téléphone ! ")
    input("")
    print("Tu tentes désespérément de rappeler ton père, mais il ne décroche pas.")
    input("")
    print ("Tu tombes cependant sur un message qu'il t'a laissé sur ton répondeur:")
    input("")
    print(f" ' Bonjour {gameState['nom']}, j'espère que tu vas bien...' ")
    input("")
    print(" ' Cela fait si longtemps que nous ne nous sommes pas parlés...'")
    input("")
    input(" ' Mais je vois que tu ne me réponds pas, ce n'est pas grave, je ne dois pas te manquer.")
    input("'J'ose au moins espérer que ta pauvre mère te manque...'")
    input(" 'Enfin bref, j'ai un service à te demander : '")
    input("' Peux -tu passer à la maison afin de t'assurer que tout est en bon état?? Normalement je m'en occupe, mais je serai absent quelques jours...'")
    input("' Je compte sur toi !'")
    input(" *Biiip... Fin du message*")
    input(" C'est étrange : tu n'es pas retourné dans cette maison depuis le décès de ta maman... Et ton père non plus normalement. ")
    input("Quoique : vous avez à peine échangé 2 mots depuis ce tragique évènement... Peut-être juste qu'il ne te l'avait pas dit...")
    input("Tu es déjà en retard pour le travail : autant ne pas y aller, tu diras que tu étais malade...")
    input("Tu montes dans ta voiture pour partir mais... Mais elle ne démarre pas ??? ")
    input("Tu soulèves le capot pour voir si il y a un problème...")
    input(""" 
      [ CAPOT SOULEVÉ ]
  +-------------------------+
  | [BATTERIE]     [MOTEUR] |
  |   +    -         | |    |
  |   |    |         | |    |
  |   +----+----X----+ |    |
  |        |           |    |
  |        +----X------+    |
  +-------------------------+
    (O)               (O)
""")

input(" Les fils ont été sectionnés !!! Comment est-ce possible???")
input(" Bon, peu importe... Tu tentes de les reconnecter. Pour cela, relie le bout d'un fil à l'autre morceau correspondant.")
input( " A toi de jouer ! Mais attention, tu n'as que 3 essais, sinon le risque que le moteur prennes feu est très élevé... Bon courage!")
