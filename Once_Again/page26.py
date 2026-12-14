from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import random
import time

# Trajet vers la fôret, à pieds


def page26(gameState: dict) -> int:
    res: int = -2
    input("Tu retournes vers l'endroit où tu as laissé ta voiture en double file.")
    input("Enfin tu pensais..")
    input("Elle devait sans doute se trouver plus loin !")
    input("Tu continues d'avancer..")
    input("Toujours pas !!")
    input("Tu commences à te dire qu'elle s'est sûrement faite emmenée par la fourrière..")
    input("Il va tout de même falloir que tu trouves un moyen de récupérer ta montre et de comprendre comment elle a pu se retrouver là-bas !")
    input("En plus, paumée comme l'est cette fôret, aucune ligne de transport ne s'en approche de près ou de loin.")
    input("Tu commences alors à marcher..")
    print("Seulement, c'est une route assez dangeureuse à empreinter à pieds.")
    input("\nTu vas devoir éviter les voitures..")
    print("Choisis ta voie : gauche ('q') ou doite ('d'), puis ENTRÉE. Il va falloir être rapide et te fier à ton ouïe !")
    input("Evite chaque voiture ! Tu as 4 secondes à chaque voiture..")
    input("Prêt.e ???")
    km_a_survivre: int = 5
    km: int = 1
    mort: bool = False
    while km <= km_a_survivre and not mort:
        voie_voiture: str = random.choice(["g", "d"])
        mort = False
        if voie_voiture == "g":
            voie_voiture_texte: str = "gauche"
        elif voie_voiture == "d":
            voie_voiture_texte: str = "droite"
        time.sleep(2)
        print(f"Tu entends une voiture arriver à {voie_voiture_texte} !")
        debut: float = time.time()
        choix: str = input(f"\nkm {km}/{km_a_survivre} : Quelle voie choisis-tu (q / d) ? ")
        duree: float = time.time() - debut

        if duree > 4 and voie_voiture != choix:
            print(f"Trop lent ! Tu as mis {duree} secondes (+ que 4 sec) pour réagir. Mais heureusement pour toi, la voiture était du bon côté !")
        elif duree > 4 and voie_voiture == choix:
            print("Tu es trop lent !! (CRISSSEMENT DE PNEUS) La voiture te percute de plein fouet !")
            mort = True
        elif duree < 4 and voie_voiture != choix:
            print(f"Tu as été rapide ! Tu as mis {duree} secondes pour réagir. La voiture passe à côté de toi !")
        elif duree < 4 and voie_voiture == choix:
            print(f"Tu es un suicidaire rapide ! Tu as mis {duree} secondes pour te jeter sous la voiture !")
            mort = True

        km = km + 1
    if not mort:
        input("\nTu arrives enfin dans la fôret !")
        res = 27
    elif mort:
        res = 1
        if gameState["jours"] > 0:
            ascii_dead()
            ascii_remonter_temps()
    return res