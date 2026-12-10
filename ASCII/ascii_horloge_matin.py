"""
ascii_horloge : horloge analogique et numérique animée (couleurs ANSI 24-bit).
Les aiguilles tournent de 8h00 à 13h00 en ~3 secondes.
"""

import math
import os
import sys
import time

LARGEUR = 72
HAUTEUR_PX = 36  # 18 lignes demi-blocs "▀"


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


def ease_in_out(t: float) -> float:
    return t * t * (3.0 - 2.0 * t)


def tracer_segment(
    pixels: list,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    couleur: tuple,
    epaisseur: float = 0.85,
) -> None:
    """Trace un segment anti-aliasé sur la grille de pixels."""
    dx = x1 - x0
    dy = y1 - y0
    longueur = max(1.0, math.hypot(dx, dy))
    nb_pas = int(longueur * 3) + 1
    for i in range(nb_pas + 1):
        t = i / nb_pas
        px = x0 + dx * t
        py = y0 + dy * t
        for oy in range(-1, 2):
            for ox in range(-1, 2):
                ix = int(round(px + ox))
                iy = int(round(py + oy))
                if 0 <= ix < LARGEUR and 0 <= iy < HAUTEUR_PX:
                    dist = math.hypot((px + ox) - px, (py + oy) - py)
                    if dist <= epaisseur:
                        force = max(0.0, 1.0 - (dist / (epaisseur + 0.35)))
                        pixels[iy][ix] = lerp_couleur(pixels[iy][ix], couleur, force)


def dessiner_horloge(heures_dec: float) -> list:
    """
    Dessine l'horloge pour une heure décimale entre 8.0 et 13.0.
    12h est en haut (-pi/2 en coordonnées écran).
    """
    fond = (12, 14, 24)
    cadre_externe = (210, 165, 65)
    cadre_interne = (26, 32, 52)
    cadran_centre = (18, 22, 38)
    marque_heure = (235, 225, 195)
    marque_minute = (85, 100, 135)
    aiguille_h = (255, 215, 110)
    aiguille_m = (75, 215, 235)
    aiguille_s = (235, 70, 95)
    pivot = (255, 245, 220)

    pixels = [[fond for _ in range(LARGEUR)] for _ in range(HAUTEUR_PX)]

    cx = LARGEUR * 0.5
    cy = HAUTEUR_PX * 0.5
    # Compensation du ratio des caractères demi-bloc (environ 2x plus hauts que larges)
    rx = 22.0
    ry = 14.5

    # 1. Disque de l'horloge avec léger dégradé radial
    for y in range(HAUTEUR_PX):
        for x in range(LARGEUR):
            nx = (x - cx) / rx
            ny = (y - cy) / ry
            d = math.hypot(nx, ny)
            if d <= 1.08:
                pixels[y][x] = cadre_externe
            elif d <= 1.0:
                pixels[y][x] = cadre_interne
            if d < 0.95:
                pixels[y][x] = lerp_couleur(cadran_centre, cadre_interne, d * 0.65)

    # 2. Graduations des 60 minutes et 12 heures
    for m in range(60):
        ang = -math.pi / 2.0 + (m / 60.0) * 2.0 * math.pi
        est_heure = m % 5 == 0
        r_ext = 0.91
        r_int = 0.78 if est_heure else 0.86
        x_out = cx + rx * r_ext * math.cos(ang)
        y_out = cy + ry * r_ext * math.sin(ang)
        x_in = cx + rx * r_int * math.cos(ang)
        y_in = cy + ry * r_int * math.sin(ang)
        tracer_segment(
            pixels,
            x_in,
            y_in,
            x_out,
            y_out,
            marque_heure if est_heure else marque_minute,
            epaisseur=0.8 if est_heure else 0.45,
        )

    # 3. Calcul des angles des aiguilles
    angle_h = -math.pi / 2.0 + ((heures_dec % 12.0) / 12.0) * 2.0 * math.pi
    angle_m = -math.pi / 2.0 + ((heures_dec * 60.0 % 60.0) / 60.0) * 2.0 * math.pi
    angle_s = -math.pi / 2.0 + ((heures_dec * 3600.0 % 60.0) / 60.0) * 2.0 * math.pi

    # Aiguille des heures (courte et épaisse)
    hx = cx + rx * 0.46 * math.cos(angle_h)
    hy = cy + ry * 0.46 * math.sin(angle_h)
    tracer_segment(pixels, cx, cy, hx, hy, aiguille_h, epaisseur=1.05)

    # Aiguille des minutes (longue et vive)
    mx = cx + rx * 0.72 * math.cos(angle_m)
    my = cy + ry * 0.72 * math.sin(angle_m)
    tracer_segment(pixels, cx, cy, mx, my, aiguille_m, epaisseur=0.75)

    # Aiguille fine de balayage
    sx = cx + rx * 0.78 * math.cos(angle_s)
    sy = cy + ry * 0.78 * math.sin(angle_s)
    tracer_segment(pixels, cx, cy, sx, sy, aiguille_s, epaisseur=0.45)

    # Centre de l'horloge
    for oy in range(-1, 2):
        for ox in range(-1, 2):
            ix, iy = int(round(cx + ox)), int(round(cy + oy))
            if 0 <= ix < LARGEUR and 0 <= iy < HAUTEUR_PX:
                if ox * ox + oy * oy <= 1:
                    pixels[iy][ix] = pivot

    # Conversion en lignes demi-blocs "▀"
    lignes = []
    for y in range(0, HAUTEUR_PX, 2):
        ligne = ""
        for x in range(LARGEUR):
            haut = pixels[y][x]
            bas = pixels[y + 1][x]
            ligne += fg(haut) + bg(bas) + "▀"
        lignes.append(ligne + RESET)

    # Bandeau numérique 08:00 -> 13:00
    total_minutes = int(round(heures_dec * 60.0))
    hh = (total_minutes // 60) % 24
    mm = total_minutes % 60
    legende = f"08:00  >>>  {hh:02d}:{mm:02d}  >>>  13:00"
    marge = max(0, (LARGEUR - len(legende)) // 2)
    bandeau = (
        bg((10, 12, 20))
        + " " * marge
        + fg((245, 220, 130))
        + legende
        + " " * max(0, LARGEUR - marge - len(legende))
        + RESET
    )
    lignes.append(bandeau)
    return lignes


def ascii_horloge(duree_totale: float = 3.0) -> None:
    """Fait tourner les aiguilles de 8h00 à 13h00 en ~3 secondes."""
    if not couleurs_disponibles():
        print("08:00 -> 13:00")
        time.sleep(duree_totale)
        return

    heure_debut = 8.0
    heure_fin = 13.0
    fps = 24
    nb_frames = max(1, int(duree_totale * fps))
    dt = duree_totale / nb_frames
    nb_lignes = (HAUTEUR_PX // 2) + 1

    print()
    for i in range(nb_frames + 1):
        prog = ease_in_out(i / nb_frames)
        heure_actuelle = lerp(heure_debut, heure_fin, prog)
        lignes = dessiner_horloge(heure_actuelle)
        if i > 0:
            print(f"\033[{nb_lignes}A", end="")
        print("\n".join(lignes))
        time.sleep(dt)
    print()


if __name__ == "__main__":
    ascii_horloge()