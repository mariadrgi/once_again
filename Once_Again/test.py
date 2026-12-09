import time

def chronomètre (sec : int) -> str: 
    for i in range(sec, 0, -1):
        temps : str = str(i)
        réaffichage_chrono : str = f"Temps restant --> {temps}s"
        print(f"\r{réaffichage_chrono} ",end="",flush=True)
        time.sleep(1)

    print("\rTemps écoulé !          ")


print("\nLe pharmacien s'impatiente.. Tu as désormais 10 secondes de réflexion pour former les 7€46 avec 8 pièces seulement")
time.sleep(6)
print("\nPour écrire votre réponse rapidement, suivez le schéma suivant : 2€ + 1€ + 50c --> 2,1,0.5")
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
    print("Trop tard !")