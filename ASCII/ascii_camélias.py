""" ATTENTION : 100 % FAIT PAR IA """


"""
ascii_bouquet_camelias : animation ANSI demi-blocs "▀" (sans texte) :
Un bouquet de fleurs de camélias clairement lisible dans le thème du projet
(palette abîme, rouge sang, bordeaux, os/cendres) : corolles de fleurs à
pétales distincts, calices/feuilles vert-sombre/os sous chaque fleur, tiges
bien dessinées, nœud de ruban rouge sang au centre et emballage de bouquet.
"""

import math
import os
import sys
import time

# Palette : abîme, rouge sang, bordeaux, os/cendres
FOND_ABIME = (10, 5, 7)
ROUGE_SANG = (220, 28, 42)
BORDEAUX = (105, 12, 20)
ROUGE_PROFOND = (80, 10, 16)
OS_CLAIR = (225, 215, 205)
OS_DOUX = (185, 172, 158)
OS_SOMBRE = (135, 118, 108)
FER_NOIR = (16, 8, 11)
METAL_SOMBRE = (45, 24, 30)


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


def melanger(
    c1: tuple[int, int, int], c2: tuple[int, int, int], t: float
) -> tuple[int, int, int]:
    t = max(0.0, min(1.0, t))
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


def effacer_ecran() -> None:
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


def pixels_vers_lignes(
    pixels: list[list[tuple[int, int, int]]], largeur: int, h_px: int
) -> list[str]:
    lignes: list[str] = []
    for y in range(0, h_px - 1, 2):
        haut = pixels[y]
        bas = pixels[y + 1]
        lignes.append(
            "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur)) + RESET
        )
    return lignes


def tracer_segment(
    pixels: list[list[tuple[int, int, int]]],
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    couleur: tuple[int, int, int],
    epaisseur: float = 0.75,
) -> None:
    largeur_px = len(pixels[0])
    hauteur_px = len(pixels)
    longueur = max(1.0, math.hypot(x1 - x0, y1 - y0))
    pas = max(1, int(longueur * 2.5))
    for i in range(pas + 1):
        t = i / pas
        px = x0 + (x1 - x0) * t
        py = y0 + (y1 - y0) * t
        ix = int(round(px))
        iy = int(round(py))
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                xx = ix + dx
                yy = iy + dy
                if 0 <= xx < largeur_px and 0 <= yy < hauteur_px:
                    d = math.hypot(px - xx, py - yy)
                    if d <= epaisseur:
                        pixels[yy][xx] = couleur
                    elif d <= epaisseur + 0.65:
                        pixels[yy][xx] = melanger(pixels[yy][xx], couleur, 0.35)


def dessiner_feuille_fleur(
    pixels: list[list[tuple[int, int, int]]],
    cx: float,
    cy: float,
    angle: float,
    longueur: float,
    largeur_f: float,
) -> None:
    h_px = len(pixels)
    l_px = len(pixels[0])
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)
    r_max = int(math.ceil(max(longueur, largeur_f) + 2))
    for dy in range(-r_max, r_max + 1):
        for dx in range(-r_max, r_max + 1):
            xx = int(round(cx + dx))
            yy = int(round(cy + dy))
            if not (0 <= xx < l_px and 0 <= yy < h_px):
                continue
            u = (dx * cos_a + dy * sin_a) / max(0.1, longueur)
            v = (-dx * sin_a + dy * cos_a) / max(0.1, largeur_f)
            if -1.0 <= u <= 1.0:
                profil = max(0.0, 1.0 - u * u)
                if abs(v) <= profil:
                    c_f = melanger(FER_NOIR, METAL_SOMBRE, 0.72)
                    c_f = melanger(c_f, BORDEAUX, 0.25 * (1.0 - abs(v) / max(0.1, profil)))
                    if abs(v) < 0.14:
                        c_f = melanger(c_f, OS_SOMBRE, 0.52)
                    elif abs(abs(v) - profil) < 0.18:
                        c_f = melanger(c_f, OS_DOUX, 0.38)
                    pixels[yy][xx] = c_f


def dessiner_fleur_camelia(
    pixels: list[list[tuple[int, int, int]]],
    cx: float,
    cy: float,
    rayon: float,
    variante: str,
    phase: float,
) -> None:
    """
    Dessine une fleur de camélia bien lisible : calice à la base, pétales extérieurs
    arrondis séparés par des rainures marquées, pétales intérieurs et cœur.
    """
    h_px = len(pixels)
    l_px = len(pixels[0])
    r_max = int(math.ceil(rayon + 2.5))

    if variante == "rouge":
        c_ombre = ROUGE_PROFOND
        c_corps = ROUGE_SANG
        c_bord = melanger(ROUGE_SANG, OS_CLAIR, 0.42)
    elif variante == "bordeaux":
        c_ombre = melanger(FOND_ABIME, ROUGE_PROFOND, 0.72)
        c_corps = BORDEAUX
        c_bord = melanger(BORDEAUX, OS_DOUX, 0.45)
    else:
        c_ombre = OS_SOMBRE
        c_corps = OS_DOUX
        c_bord = OS_CLAIR

    # Petit calice / sépales sous la fleur pour ancrer la forme florale
    for s_ang in (-0.8, 0.0, 0.8):
        tracer_segment(
            pixels,
            cx,
            cy + rayon * 0.65,
            cx + math.sin(s_ang) * rayon * 0.65,
            cy + rayon * 1.18,
            melanger(METAL_SOMBRE, OS_SOMBRE, 0.45),
            0.65,
        )

    for dy in range(-r_max, r_max + 1):
        for dx in range(-r_max, r_max + 1):
            xx = int(round(cx + dx))
            yy = int(round(cy + dy))
            if not (0 <= xx < l_px and 0 <= yy < h_px):
                continue

            dist = math.hypot(dx, dy)
            ang = math.atan2(dy, dx)

            # 6 pétales extérieurs bien dessinés
            onde_ext = 0.82 + 0.18 * math.cos(6.0 * ang + phase)
            r_ext = rayon * onde_ext

            if dist <= r_ext:
                t_r = dist / max(0.1, r_ext)
                col = melanger(c_ombre, c_corps, 0.35 + 0.65 * t_r)

                # Rainures nettes entre chaque pétale pour qu'on voie bien les pétales
                creux_petale = abs(math.sin(3.0 * ang + phase * 0.5))
                if creux_petale < 0.22 and t_r > 0.28:
                    col = melanger(col, FER_NOIR, 0.65)

                # Bord clair de chaque pétale
                if t_r > 0.80:
                    col = melanger(col, c_bord, (t_r - 0.80) / 0.20 * 0.80)

                # Couronne intérieure de pétales (5 pétales)
                r_int = rayon * (0.52 + 0.09 * math.cos(5.0 * ang - phase * 1.2))
                if dist <= r_int:
                    t_int = dist / max(0.1, r_int)
                    col = melanger(c_ombre, c_corps, 0.25 + 0.65 * t_int)
                    if abs(math.sin(2.5 * ang - phase * 0.6)) < 0.20 and t_int > 0.30:
                        col = melanger(col, FER_NOIR, 0.55)
                    if t_int > 0.78:
                        col = melanger(col, c_bord, 0.68)

                # Cœur central de la fleur
                if dist <= rayon * 0.22:
                    col = melanger(OS_CLAIR, ROUGE_SANG, 0.32 if variante == "os" else 0.18)

                pixels[yy][xx] = col


def rendre_bouquet_camelias(
    temps: float, largeur: int, hauteur_lignes_ansi: int
) -> list[str]:
    """Rend une frame animée d'un bouquet de fleurs de camélias clairement structuré."""
    h_px = hauteur_lignes_ansi * 2
    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    cx = largeur * 0.50
    cy = h_px * 0.42
    echelle = min(largeur / 68.0, h_px / 38.0)
    balancement = math.sin(temps * 1.8) * 0.7 * echelle
    pulsation = 0.65 + 0.35 * math.sin(temps * 3.6)

    # 1. Fond abîme avec lueur bordeaux douce derrière le bouquet
    for y in range(h_px):
        for x in range(largeur):
            d = math.hypot(
                (x - cx) / max(1.0, largeur * 0.34),
                (y - cy) / max(1.0, h_px * 0.38),
            )
            halo = max(0.0, 1.0 - d)
            col = melanger(FOND_ABIME, BORDEAUX, (halo ** 1.8) * 0.32)
            if y > h_px * 0.85:
                prof = (y - h_px * 0.85) / max(1.0, h_px * 0.15)
                col = melanger(col, METAL_SOMBRE, 0.35 * prof)
            pixels[y][x] = col

    # 2. Tiges qui convergent vers le nœud puis s'évasent légèrement en bas du bouquet
    noeud_x = cx + balancement * 0.25
    noeud_y = h_px * 0.70
    bas_tiges_y = h_px * 0.90

    positions_fleurs = [
        (cx - 8.0 * echelle + balancement, cy - 6.8 * echelle, 4.0 * echelle, "os", 0.3),
        (cx + 8.0 * echelle + balancement, cy - 6.6 * echelle, 4.0 * echelle, "bordeaux", 1.1),
        (cx - 10.2 * echelle + balancement, cy + 1.5 * echelle, 4.2 * echelle, "bordeaux", 2.0),
        (cx + 10.2 * echelle + balancement, cy + 1.5 * echelle, 4.1 * echelle, "os", 2.7),
        (cx + balancement, cy - 2.2 * echelle, 5.2 * echelle, "rouge", 0.8),
        (cx - 4.8 * echelle + balancement, cy + 5.0 * echelle, 3.9 * echelle, "rouge", 1.6),
        (cx + 4.8 * echelle + balancement, cy + 5.0 * echelle, 3.9 * echelle, "rouge", 2.4),
    ]

    for idx, (fx, fy, rad, _, _) in enumerate(positions_fleurs):
        ecart_bas = (idx - 3) * 0.85 * echelle
        tracer_segment(
            pixels,
            fx,
            fy + rad * 0.75,
            noeud_x + ecart_bas * 0.25,
            noeud_y,
            melanger(OS_SOMBRE, BORDEAUX, 0.45),
            0.72,
        )
        tracer_segment(
            pixels,
            noeud_x + ecart_bas * 0.25,
            noeud_y,
            noeud_x + ecart_bas,
            bas_tiges_y,
            melanger(OS_SOMBRE, BORDEAUX, 0.50),
            0.72,
        )

    # Papier de bouquet / cornet sombre autour du lien
    for y in range(int(round(noeud_y - 1.5 * echelle)), min(h_px, int(round(noeud_y + 6.5 * echelle)))):
        t_c = (y - (noeud_y - 1.5 * echelle)) / max(1.0, 8.0 * echelle)
        demi_w = (2.2 + 4.5 * abs(t_c - 0.25)) * echelle
        for x in range(int(round(noeud_x - demi_w)), int(round(noeud_x + demi_w)) + 1):
            if 0 <= x < largeur:
                c_pap = melanger(FER_NOIR, OS_SOMBRE, 0.30)
                if abs(abs(x - noeud_x) - demi_w) < 1.0:
                    c_pap = melanger(c_pap, OS_DOUX, 0.42)
                pixels[y][x] = c_pap

    # Ruban rouge sang noué autour du bouquet + boucle et pans
    tracer_segment(
        pixels,
        noeud_x - 3.2 * echelle,
        noeud_y,
        noeud_x + 3.2 * echelle,
        noeud_y,
        ROUGE_SANG,
        0.95,
    )
    tracer_segment(
        pixels,
        noeud_x - 0.8 * echelle,
        noeud_y,
        noeud_x - 3.8 * echelle + balancement * 0.4,
        noeud_y + 5.2 * echelle,
        melanger(ROUGE_SANG, BORDEAUX, 0.22),
        0.75,
    )
    tracer_segment(
        pixels,
        noeud_x + 0.8 * echelle,
        noeud_y,
        noeud_x + 3.8 * echelle + balancement * 0.4,
        noeud_y + 5.0 * echelle,
        ROUGE_SANG,
        0.75,
    )

    # 3. Feuilles de camélia autour du bouquet
    feuilles = [
        (cx - 14.0 * echelle + balancement, cy - 1.5 * echelle, -2.6, 5.2 * echelle, 2.2 * echelle),
        (cx + 14.0 * echelle + balancement, cy - 1.2 * echelle, -0.5, 5.2 * echelle, 2.2 * echelle),
        (cx - 10.5 * echelle + balancement, cy - 9.8 * echelle, -2.1, 4.6 * echelle, 2.0 * echelle),
        (cx + 10.5 * echelle + balancement, cy - 9.6 * echelle, -1.0, 4.6 * echelle, 2.0 * echelle),
        (cx - 12.2 * echelle + balancement, cy + 5.2 * echelle, 2.5, 4.8 * echelle, 2.1 * echelle),
        (cx + 12.2 * echelle + balancement, cy + 5.2 * echelle, 0.6, 4.8 * echelle, 2.1 * echelle),
        (cx + balancement, cy - 11.8 * echelle, -1.57, 4.2 * echelle, 1.8 * echelle),
    ]
    for fx, fy, ang, long_f, larg_f in feuilles:
        dessiner_feuille_fleur(pixels, fx, fy, ang, long_f, larg_f)

    # 4. Fleurs de camélias + 2 boutons en haut du bouquet
    for fx, fy, rad, var, ph in positions_fleurs:
        dessiner_fleur_camelia(pixels, fx, fy, rad, var, ph + temps * 0.35)

    for bx, by, var in (
        (cx - 3.8 * echelle + balancement, cy - 10.0 * echelle, "rouge"),
        (cx + 3.8 * echelle + balancement, cy - 9.8 * echelle, "os"),
    ):
        dessiner_fleur_camelia(pixels, bx, by, 2.1 * echelle, var, 0.5)

    # 5. Quelques pétales qui dérivent autour du bouquet
    for i in range(6):
        px = (cx + math.sin(temps * 0.9 + i * 1.7) * largeur * 0.32) % largeur
        py = (h_px * 0.14 + (temps * (3.2 + i * 0.45) + i * 7.0) % (h_px * 0.74))
        ix = int(round(px))
        iy = int(round(py))
        if 0 <= ix < largeur and 0 <= iy < h_px:
            c_pet = melanger(ROUGE_SANG if i % 2 == 0 else OS_CLAIR, BORDEAUX, 0.25)
            pixels[iy][ix] = melanger(pixels[iy][ix], c_pet, 0.85 * pulsation)
            if ix + 1 < largeur:
                pixels[iy][ix + 1] = melanger(pixels[iy][ix + 1], c_pet, 0.55 * pulsation)

    return pixels_vers_lignes(pixels, largeur, h_px)


def jouer_bouquet_camelias(duree: float = 4.0, fps: float = 18.0) -> None:
    """Joue l'animation ANSI du bouquet de fleurs de camélias."""
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 26

    largeur = min(84, max(44, cols - 2))
    hauteur_lignes_ansi = max(12, min(26, rows - 2))
    cible_frame = 1.0 / max(1.0, fps)

    sys.stdout.write("\033[?25l")
    effacer_ecran()
    try:
        debut = time.perf_counter()
        while True:
            temps = time.perf_counter() - debut
            if temps >= duree:
                break

            t_frame = time.perf_counter()
            cadre = rendre_bouquet_camelias(temps, largeur, hauteur_lignes_ansi)
            sys.stdout.write("\033[H" + "\n".join(cadre) + "\n")
            sys.stdout.flush()

            reste = cible_frame - (time.perf_counter() - t_frame)
            if reste > 0:
                time.sleep(reste)
    finally:
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()


if __name__ == "__main__":
    if couleurs_disponibles():
        jouer_bouquet_camelias()
