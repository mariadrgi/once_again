""" ATTENTION : 100 % FAIT PAR IA """

"""
ascii_horloge_14_15h : horloge analogique et numérique animée (couleurs ANSI 24-bit)
dans une ambiance sombre et macabre.
Les aiguilles tournent de 14h00 à 15h00 en ~3 secondes.
"""

import math
import os
import sys
import time

# Palette macabre sombre : abîme, rouge sang, bordeaux, os blanc cassé
FOND_ABIME = (10, 5, 7)
ROUGE_SANG = (220, 28, 42)
BORDEAUX = (105, 12, 20)
ROUGE_PROFOND = (80, 10, 16)
OS_CLAIR = (225, 215, 205)
OS_DOUX = (185, 172, 158)
OS_SOMBRE = (135, 118, 108)
BOITIER_SOMBRE = (22, 10, 14)


def couleurs_disponibles() -> bool:
    """True si le terminal gère les couleurs ANSI."""
    if os.environ.get("NO_COLOR") or not sys.stdout.isatty():
        return False
    if os.name == "nt":
        os.system("")
    return True


def fg(c: tuple[int, int, int]) -> str:
    return f"\033[38;2;{c[0]};{c[1]};{c[2]}m"


def bg(c: tuple[int, int, int]) -> str:
    return f"\033[48;2;{c[0]};{c[1]};{c[2]}m"


RESET = "\033[0m"


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def lerp_couleur(
    c1: tuple[int, int, int], c2: tuple[int, int, int], t: float
) -> tuple[int, int, int]:
    t = max(0.0, min(1.0, t))
    return (
        int(lerp(c1[0], c2[0], t)),
        int(lerp(c1[1], c2[1], t)),
        int(lerp(c1[2], c2[2], t)),
    )


def ease_in_out(t: float) -> float:
    return t * t * (3.0 - 2.0 * t)


def effacer_ecran() -> None:
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


def tracer_segment(
    pixels: list[list[tuple[int, int, int]]],
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    couleur: tuple[int, int, int],
    largeur: int,
    hauteur_px: int,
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
                if 0 <= ix < largeur and 0 <= iy < hauteur_px:
                    dist = math.hypot((px + ox) - px, (py + oy) - py)
                    if dist <= epaisseur:
                        force = max(0.0, 1.0 - (dist / (epaisseur + 0.35)))
                        pixels[iy][ix] = lerp_couleur(pixels[iy][ix], couleur, force)


def dessiner_horloge(heures_dec: float, largeur: int, hauteur_px: int) -> list[str]:
    """
    Dessine l'horloge macabre pour une heure décimale entre 14.0 et 15.0.
    12h est en haut (-pi/2 en coordonnées écran).
    """
    cadre_externe = BORDEAUX
    cadre_interne = BOITIER_SOMBRE
    cadran_centre = FOND_ABIME
    marque_heure = OS_CLAIR
    marque_minute = ROUGE_PROFOND
    aiguille_h = OS_DOUX
    aiguille_m = ROUGE_SANG
    aiguille_s = ROUGE_SANG
    pivot = OS_CLAIR

    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(hauteur_px)]

    cx = largeur * 0.5
    cy = hauteur_px * 0.5
    ry = max(8.0, hauteur_px * 0.40)
    rx = min(largeur * 0.42, ry * 1.52)

    # 1. Disque de l'horloge avec léger dégradé radial sombre
    for y in range(hauteur_px):
        for x in range(largeur):
            nx = (x - cx) / max(1.0, rx)
            ny = (y - cy) / max(1.0, ry)
            d = math.hypot(nx, ny)
            if d <= 1.08:
                pixels[y][x] = lerp_couleur(cadre_externe, ROUGE_SANG, 0.25)
            elif d <= 1.0:
                pixels[y][x] = cadre_interne
            if d < 0.95:
                pixels[y][x] = lerp_couleur(cadran_centre, ROUGE_PROFOND, d * 0.55)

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
            largeur,
            hauteur_px,
            epaisseur=0.8 if est_heure else 0.45,
        )

    # 3. Calcul des angles des aiguilles
    angle_h = -math.pi / 2.0 + ((heures_dec % 12.0) / 12.0) * 2.0 * math.pi
    angle_m = -math.pi / 2.0 + ((heures_dec * 60.0 % 60.0) / 60.0) * 2.0 * math.pi
    angle_s = -math.pi / 2.0 + ((heures_dec * 3600.0 % 60.0) / 60.0) * 2.0 * math.pi

    # Aiguille des heures (courte et épaisse)
    hx = cx + rx * 0.46 * math.cos(angle_h)
    hy = cy + ry * 0.46 * math.sin(angle_h)
    tracer_segment(pixels, cx, cy, hx, hy, aiguille_h, largeur, hauteur_px, epaisseur=1.05)

    # Aiguille des minutes (longue et vive)
    mx = cx + rx * 0.72 * math.cos(angle_m)
    my = cy + ry * 0.72 * math.sin(angle_m)
    tracer_segment(pixels, cx, cy, mx, my, aiguille_m, largeur, hauteur_px, epaisseur=0.75)

    # Aiguille fine de balayage
    sx = cx + rx * 0.78 * math.cos(angle_s)
    sy = cy + ry * 0.78 * math.sin(angle_s)
    tracer_segment(pixels, cx, cy, sx, sy, aiguille_s, largeur, hauteur_px, epaisseur=0.45)

    # Centre de l'horloge
    for oy in range(-1, 2):
        for ox in range(-1, 2):
            ix, iy = int(round(cx + ox)), int(round(cy + oy))
            if 0 <= ix < largeur and 0 <= iy < hauteur_px:
                if ox * ox + oy * oy <= 1:
                    pixels[iy][ix] = pivot

    # Conversion en lignes demi-blocs "▀"
    lignes = []
    for y in range(0, hauteur_px - 1, 2):
        haut = pixels[y]
        bas = pixels[y + 1]
        ligne = "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur))
        lignes.append(ligne + RESET)

    # Bandeau numérique 14:00 -> 15:00
    total_minutes = int(round(heures_dec * 60.0))
    hh = (total_minutes // 60) % 24
    mm = total_minutes % 60
    legende = f"14:00  >>>  {hh:02d}:{mm:02d}  >>>  15:00"
    marge = max(0, (largeur - len(legende)) // 2)
    bandeau = (
        bg(FOND_ABIME)
        + " " * marge
        + fg(ROUGE_SANG)
        + legende
        + " " * max(0, largeur - marge - len(legende))
        + RESET
    )
    lignes.append(bandeau)
    return lignes


def ascii_horloge(duree_totale: float = 3.0) -> None:
    """Fait tourner les aiguilles de 14h00 à 15h00 en ~3 secondes."""
    if not couleurs_disponibles():
        print("14:00 -> 15:00")
        time.sleep(duree_totale)
        return

    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 24

    largeur = min(84, max(44, cols - 2))
    hauteur_lignes_ansi = max(10, min(22, rows - 2))
    hauteur_px = hauteur_lignes_ansi * 2

    heure_debut = 14.0
    heure_fin = 15.0
    cible_frame = 1.0 / 24.0

    sys.stdout.write("\033[?25l")
    effacer_ecran()
    try:
        debut = time.perf_counter()
        while True:
            maintenant = time.perf_counter()
            ecoule = maintenant - debut
            if ecoule >= duree_totale:
                break

            prog = ease_in_out(min(1.0, ecoule / max(0.001, duree_totale)))
            heure_actuelle = lerp(heure_debut, heure_fin, prog)
            lignes = dessiner_horloge(heure_actuelle, largeur, hauteur_px)
            sys.stdout.write("\033[H" + "\n".join(lignes) + "\n")
            sys.stdout.flush()

            reste = cible_frame - (time.perf_counter() - maintenant)
            if reste > 0:
                time.sleep(reste)

        # Frame finale exacte à 15:00
        lignes_fin = dessiner_horloge(heure_fin, largeur, hauteur_px)
        sys.stdout.write("\033[H" + "\n".join(lignes_fin) + "\n")
        sys.stdout.flush()
    finally:
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()


if __name__ == "__main__":
    ascii_horloge()