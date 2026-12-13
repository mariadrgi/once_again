import time
def chronomètre (sec : int) -> None: 
    for i in range(sec, 0, -1):
        temps : str = str(i)
        réaffichage_chrono : str = f"Temps restant --> {temps}s"
        print(f"\r{réaffichage_chrono} ",end="",flush=True)
        time.sleep(1)

    print("\rTemps écoulé !          ")

# Chronomètre codé à la main ! (aide de l'ia uniquement pour remplacer le texte avec "\r")