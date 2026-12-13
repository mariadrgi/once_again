from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import random
import time
# Trajet vers la fôret, à pieds

def page26(gameState: dict) -> int:
    res: int = -2
    print("Tu retournes vers l'endroit où tu as laissé ta voiture en double file.")
    input("")
    print("Enfin tu pensais..")
    input("")
    print("Elle devait sans doute se trouver plus loin !")
    input("")
    print("Tu continues d'avancer..")
    input("")
    print("Toujours pas !!")
    input("")
    print("Tu commences à te dire qu'elle s'est sûrement faite emmenée par la fourrière..")
    input("")
    print("Il va tout de même falloir que tu trouves un moyen de récupérer ta montre et de comprendre comment elle a pu se retrouver là-bas !")
    input("")
    print("En plus, paumée comme l'est cette fôret, aucune ligne de transport ne s'en approche de près ou de loin.")
    input("")
    print("Tu commences alors à marcher..")
    input("")
    print("Seulement, c'est une route assez dangeureuse à empreinter à pieds.")
    print("\nTu vas devoir éviter les voitures..")
    input("")
    print("Choisis ta voie : gauche ('q') ou doite ('d'), puis ENTRÉE. Il va falloir être rapide et te fier à ton ouïe !")
    print("Evite chaque voiture ! Tu as 4 secondes à chaque voiture..")
    input("")
    print("Prêt.e ???")
    input("")
    km_a_survivre = 5
    km = 1
    mort = False
    while km <= km_a_survivre and not mort:
        voie_voiture = random.choice(["g","d"])
        mort = False
        if voie_voiture == "g" :
            voie_voiture_texte : str = "gauche" 
        elif voie_voiture == "d" :
            voie_voiture_texte : str = "droite"
        time.sleep(2)
        print(f"Tu entends une voiture arriver à {voie_voiture_texte} !")
        debut = time.time()
        choix = input(f"\nkm {km}/{km_a_survivre} : Quelle voie choisis-tu (q / d) ? ")
        duree = time.time() - debut

        if duree > 4 and voie_voiture != choix :
            print(f"Trop lent ! Tu as mis {duree} secondes (+ que 4 sec) pour réagir. Mais heureusement pour toi, la voiture était du bon côté !")
        elif duree > 4 and voie_voiture == choix :
            print(f"Tu es trop lent !! (CRISSSEMENT DE PNEUS) La voiture te percute de plein fouet !")
            mort = True
        elif duree < 4 and voie_voiture != choix :
            print(f"Tu as été rapide ! Tu as mis {duree} secondes pour réagir. La voiture passe à côté de toi !")
        elif duree < 4 and voie_voiture == choix :
            print(f"Tu es un suicidaire rapide ! Tu as mis {duree} secondes pour te jeter sous la voiture !")
            mort = True
    
        km = km + 1
    if not mort :
        print("\nTu arrives enfin dans la fôret !")
        input("")
        res = 27
    elif mort :
        res = 1
        if gameState['jours'] > 0:
            ascii_dead()
            ascii_remonter_temps()
    return res
        