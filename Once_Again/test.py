import random
import time

print("Choisis ta voie : gauche ('q') ou doite ('d'), puis ENTRÉE. Il va falloir être rapide et te fier à ton ouïe !")
print("Evite chaque voiture !")
input("")
print("Prêt.e ???")
input("")
km_a_survivre = 5
km = 1
mort = False
while km <= km_a_survivre and not mort:
    time.sleep(3)
    voie_voiture = random.choice(["g","d"])
    mort = False
    if voie_voiture == "g" :
        voie_voiture_texte : str = "GAUCHE" 
    elif voie_voiture == "d" :
        voie_voiture_texte : str = "DROITE"
    print(f"\nTu entends une voiture arriver à {voie_voiture_texte} !")
    debut = time.time()
    choix = input(f"\nkm {km}/{km_a_survivre} : Quelle voie choisis-tu (q / d) ? ")
    duree = time.time() - debut

    if duree > 3 and voie_voiture != choix :
        print(f"Trop lent ! Tu as mis {duree} secondes (+ que 3 sec) pour réagir. Mais heureusement pour toi, la voiture était du bon côté !")
    elif duree > 3 and voie_voiture == choix :
        print(f"Tu es trop lent !! (CRISSSEMENT DE PNEUS) La voiture te percute de plein fouet !")
        mort = True
    elif duree < 3 and voie_voiture != choix :
        print(f"Tu as été rapide ! Tu as mis {duree} secondes pour réagir. La voiture passe à côté de toi !")
    elif duree < 3 and voie_voiture == choix :
        print(f"Tu es un suicidaire rapide ! Tu as mis {duree} secondes pour te jeter sous la voiture !")
        mort = True

    km = km + 1
if not mort :
    print("\nTu arrives enfin dans la fôret !")
    res = 27
elif mort :
    print("tu as perdu")