""" ATTENTION : 100 % FAIT PAR IA """

"""
ascii_remonter_temps : vue depuis une fenêtre en accéléré (couleurs ANSI 24-bit).
Démarre et s'arrête la nuit : soleil et lune tournent dans le sens horaire,
passent derrière la montagne, se bloquent au milieu de l'animation, puis
repartent en sens inverse avec le message "comme une impression de déjà vu" (~4,8 s).
"""

import math
import os
import sys
import time

LARGEUR = 72
HAUTEUR_PX = 36  # 18 lignes demi-blocs "▀" -> vue fenêtre compacte et fluide


def couleurs_disponibles() -> bool:
    """True si le terminal gère les couleurs ANSI."""
    res = False
    if not os.environ.get("NO_COLOR") and sys.stdout.isatty():
        if os.name == "nt":
            os.system("")
        res = True
    return res


def fg(c: tuple) -> str:
    return f"\033[38;2;{c[0]};{c[1]};{c[2]}m"


def bg(c: tuple) -> str:
    return f"\033[48;2;{c[0]};{c[1]};{c[2]}m"


RESET = "\033[0m"


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def lerp_couleur(c1: tuple, c2: tuple, t: float) -> tuple:
    t = max(0.0, min(1.0, t))
    return (
        int(lerp(c1[0], c2[0], t)),
        int(lerp(c1[1], c2[1], t)),
        int(lerp(c1[2], c2[2], t)),
    )


def couleur_ciel(phase_jour: float) -> tuple:
    """
    phase_jour entre 0.0 et 1.0 :
    0.0 = aube dorée, 0.25 = plein jour azur,
    0.5 = crépuscule orangé/violet, 0.75 = nuit profonde.
    """
    p = phase_jour % 1.0
    nuit = (10, 14, 34)
    aube = (235, 118, 62)
    jour = (52, 138, 224)
    crepuscule = (145, 58, 118)

    if p < 0.25:
        return lerp_couleur(aube, jour, p / 0.25)
    if p < 0.5:
        return lerp_couleur(jour, crepuscule, (p - 0.25) / 0.25)
    if p < 0.75:
        return lerp_couleur(crepuscule, nuit, (p - 0.5) / 0.25)
    return lerp_couleur(nuit, aube, (p - 0.75) / 0.25)


def hauteur_montagne(x: int, ligne_horizon: int) -> int:
    """Profil de montagne / relief lointain."""
    relief = (
        3.2 * math.sin(x * 0.11)
        + 1.8 * math.cos(x * 0.23 + 0.7)
        + 1.1 * math.sin(x * 0.05 - 0.4)
    )
    return ligne_horizon + int(round(relief))


def dessiner_scene(
    angle_rad: float,
    effet_blocage: float,
    legende: str,
    teinte_temporelle: float = 0.0,
) -> list:
    """
    Dessine la vue de fenêtre :
    - angle_rad : sens horaire quand il augmente
    - avec angle_rad = pi/2 : lune en haut (y = cy - ry -> nuit) et soleil en bas (y = cy + ry)
    """
    cx = LARGEUR * 0.5
    cy = HAUTEUR_PX * 0.54
    rx = LARGEUR * 0.29
    ry = HAUTEUR_PX * 0.36

    soleil_x = cx + rx * math.cos(angle_rad)
    soleil_y = cy + ry * math.sin(angle_rad)

    lune_x = cx + rx * math.cos(angle_rad + math.pi)
    lune_y = cy + ry * math.sin(angle_rad + math.pi)

    # Hauteur du soleil : < 0 quand il est au-dessus de cy, > 0 quand il est en dessous
    hauteur_soleil = math.sin(angle_rad)
    # phase = 0.75 correspond à la nuit (hauteur_soleil = +1, lune haute à -1)
    phase = (0.75 - hauteur_soleil * 0.25) % 1.0
    ciel_base = couleur_ciel(phase)

    if teinte_temporelle > 0.0:
        ciel_base = lerp_couleur(ciel_base, (58, 26, 86), teinte_temporelle * 0.4)
    if effet_blocage > 0.0:
        ciel_base = lerp_couleur(ciel_base, (220, 45, 75), effet_blocage * 0.55)

    pixels = [[(12, 10, 16) for _ in range(LARGEUR)] for _ in range(HAUTEUR_PX)]

    mur = (24, 20, 28)
    bois = (78, 48, 30)
    bois_clair = (112, 72, 44)
    ligne_horizon = int(HAUTEUR_PX * 0.74)
    montagne_couleur = lerp_couleur((26, 36, 34), (14, 16, 28), max(0.0, hauteur_soleil))
    if teinte_temporelle > 0.0:
        montagne_couleur = lerp_couleur(montagne_couleur, (42, 20, 54), teinte_temporelle * 0.45)

    # 1. Ciel et étoiles (visibles surtout la nuit, quand hauteur_soleil > 0.2)
    visibilite_etoiles = max(0.0, min(1.0, (hauteur_soleil - 0.15) * 1.4))
    for y in range(HAUTEUR_PX):
        facteur_y = max(0.0, min(1.0, y / max(1, ligne_horizon)))
        c_haut = lerp_couleur(
            (max(6, ciel_base[0] - 20), max(6, ciel_base[1] - 18), max(10, ciel_base[2] - 8)),
            ciel_base,
            facteur_y,
        )
        for x in range(LARGEUR):
            if (
                visibilite_etoiles > 0.1
                and (x * 37 + y * 91) % 53 == 0
                and y < ligne_horizon - 4
            ):
                pixels[y][x] = lerp_couleur(c_haut, (235, 240, 255), visibilite_etoiles)
            else:
                pixels[y][x] = c_haut

    # 2. Traînées, Soleil et Lune (tracés avant la montagne)
    for step in range(1, 5):
        a_trail = angle_rad - step * 0.07
        tx = cx + rx * math.cos(a_trail)
        ty = cy + ry * math.sin(a_trail)
        ix, iy = int(round(tx)), int(round(ty))
        if 6 <= ix < LARGEUR - 6 and 2 <= iy < HAUTEUR_PX - 3:
            pixels[iy][ix] = lerp_couleur(pixels[iy][ix], (255, 195, 95), 0.35 / step)

    for dy in range(-4, 5):
        for dx in range(-6, 7):
            px, py = int(round(soleil_x + dx)), int(round(soleil_y + dy))
            if 6 <= px < LARGEUR - 6 and 2 <= py < HAUTEUR_PX - 3:
                dist_sq = (dx / 3.2) ** 2 + (dy / 2.2) ** 2
                if dist_sq <= 1.0:
                    pixels[py][px] = (255, 226, 110)
                elif dist_sq <= 2.4:
                    pixels[py][px] = lerp_couleur(pixels[py][px], (255, 145, 45), 0.65)

    for dy in range(-4, 5):
        for dx in range(-6, 7):
            px, py = int(round(lune_x + dx)), int(round(lune_y + dy))
            if 6 <= px < LARGEUR - 6 and 2 <= py < HAUTEUR_PX - 3:
                dist_sq = (dx / 2.8) ** 2 + (dy / 2.0) ** 2
                if dist_sq <= 1.0:
                    cratere = (dx in (-1, 1) and dy == 0) or (dx == 0 and dy == -1)
                    pixels[py][px] = (175, 185, 215) if cratere else (232, 238, 255)
                elif dist_sq <= 2.2:
                    pixels[py][px] = lerp_couleur(pixels[py][px], (130, 165, 225), 0.55)

    # 3. Montagne au premier plan (masque les astres quand ils passent derrière)
    for x in range(6, LARGEUR - 6):
        sommet_y = hauteur_montagne(x, ligne_horizon)
        for y in range(max(2, sommet_y), HAUTEUR_PX - 2):
            lueur_soleil = max(0.0, 1.0 - math.hypot(x - soleil_x, y - soleil_y) / 9.0)
            lueur_lune = max(0.0, 1.0 - math.hypot(x - lune_x, y - lune_y) / 8.0)
            c_m = montagne_couleur
            if y - sommet_y <= 1 and lueur_soleil > 0.15:
                c_m = lerp_couleur(c_m, (215, 95, 45), lueur_soleil * 0.55)
            elif y - sommet_y <= 1 and lueur_lune > 0.15:
                c_m = lerp_couleur(c_m, (110, 130, 175), lueur_lune * 0.4)
            pixels[y][x] = c_m

    # 4. Cadre de la fenêtre et croisillons
    for y in range(HAUTEUR_PX):
        for x in range(LARGEUR):
            hors_fenetre = (
                x < 6
                or x >= LARGEUR - 6
                or y < 2
                or y >= HAUTEUR_PX - 2
            )
            croisillon_v = x == LARGEUR // 2 and 2 <= y < HAUTEUR_PX - 2
            croisillon_h = y == HAUTEUR_PX // 2 and 6 <= x < LARGEUR - 6
            rebord = y == HAUTEUR_PX - 3 and 5 <= x < LARGEUR - 5

            if hors_fenetre:
                pixels[y][x] = mur
            elif rebord:
                pixels[y][x] = bois_clair
            elif croisillon_v or croisillon_h:
                pixels[y][x] = bois

    lignes = []
    for y in range(0, HAUTEUR_PX, 2):
        ligne = ""
        for x in range(LARGEUR):
            haut = pixels[y][x]
            bas = pixels[y + 1][x]
            ligne += fg(haut) + bg(bas) + "▀"
        lignes.append(ligne + RESET)

    texte_affiche = legende[:LARGEUR]
    marge = max(0, (LARGEUR - len(texte_affiche)) // 2)
    couleur_legende = (255, 90, 115) if effet_blocage > 0 else (
        (210, 155, 255) if teinte_temporelle > 0 else (225, 220, 205)
    )
    bandeau = (
        bg((14, 12, 18))
        + " " * marge
        + fg(couleur_legende)
        + texte_affiche
        + " " * max(0, LARGEUR - marge - len(texte_affiche))
        + RESET
    )
    lignes.append(bandeau)
    return lignes


def ease_in_out(t: float) -> float:
    return t * t * (3.0 - 2.0 * t)


def ascii_remonter_temps(duree_totale: float = 4.8) -> None:
    """
    Durée totale ~4,8 s :
    - Démarre la nuit (angle_initial = pi/2)
    - 0,0 -> 2,0 s : rotation horaire accélérée
    - 2,0 -> 2,6 s : blocage net avec sursaut / flash temporel
    - 2,6 -> 4,8 s : marche arrière anti-horaire fluide jusqu'à la nuit initiale
    """
    if not couleurs_disponibles():
        print("comme une impression de déjà vu")
        time.sleep(duree_totale)
        return

    message = "comme une impression de déjà vu"
    angle_initial = math.pi * 0.5
    amplitude = 2.0 * math.pi

    t_aller = duree_totale * (2.0 / 4.8)
    t_blocage = duree_totale * (0.6 / 4.8)
    t_retour = duree_totale * (2.2 / 4.8)

    fps = 24
    nb_lignes = (HAUTEUR_PX // 2) + 1
    print()

    # 1. Sens horaire (accéléré)
    frames_aller = max(1, int(t_aller * fps))
    dt_aller = t_aller / frames_aller
    for i in range(frames_aller + 1):
        prog = ease_in_out(i / frames_aller)
        angle = angle_initial + amplitude * prog
        lignes = dessiner_scene(angle, effet_blocage=0.0, legende=message, teinte_temporelle=0.0)
        if i > 0:
            print(f"\033[{nb_lignes}A", end="")
        print("\n".join(lignes))
        time.sleep(dt_aller)

    # 2. Blocage au milieu de l'animation
    angle_bloque = angle_initial + amplitude
    frames_blocage = max(1, int(t_blocage * fps))
    dt_blocage = t_blocage / frames_blocage
    for i in range(frames_blocage):
        sursaut = math.sin(i * 2.4) * 0.04 * (1.0 - i / frames_blocage)
        intensite = 1.0 - (i / frames_blocage)
        lignes = dessiner_scene(
            angle_bloque + sursaut,
            effet_blocage=intensite,
            legende=message,
            teinte_temporelle=intensite * 0.5,
        )
        print(f"\033[{nb_lignes}A", end="")
        print("\n".join(lignes))
        time.sleep(dt_blocage)

    # 3. Retour en arrière (sens anti-horaire) vers la position nocturne initiale
    frames_retour = max(1, int(t_retour * fps))
    dt_retour = t_retour / frames_retour
    for i in range(1, frames_retour + 1):
        prog = ease_in_out(i / frames_retour)
        angle = angle_bloque - amplitude * prog
        lignes = dessiner_scene(
            angle,
            effet_blocage=0.0,
            legende=message,
            teinte_temporelle=1.0 - 0.3 * prog,
        )
        print(f"\033[{nb_lignes}A", end="")
        print("\n".join(lignes))
        time.sleep(dt_retour)

    print()


if __name__ == "__main__":
    ascii_remonter_temps()