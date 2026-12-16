""" ATTENTION : 100 % FAIT PAR IA """


"""
ascii_reveil_7h07 : animation ANSI demi-blocs "▀" (sans texte extérieur) :
scène sombre macabre avec un réveil digital affichant "7:07" en écriture rouge
et les deux points séparant les heures des minutes qui clignotent, pendant 4 secondes.

Palette : abîme sombre, rouge sang, bordeaux, os/cendres.
"""

import math
import os
import sys
import time

# Palette macabre sombre : abîme, rouge sang, bordeaux, os/cendres
FOND_ABIME = (10, 5, 7)
ROUGE_SANG = (225, 26, 40)
ROUGE_ECLAT = (255, 65, 75)
ROUGE_ETEINT = (42, 6, 10)
BORDEAUX = (105, 12, 20)
ROUGE_PROFOND = (58, 7, 12)
OS_CLAIR = (228, 220, 210)
OS_SOMBRE = (120, 106, 98)
BOITIER_SOMBRE = (22, 10, 14)

# Glyphes digitaux 5x7 pour '7', ':' et '0'
GLYPHES_DIGITAIS = {
    "7": [
        "#####",
        "....#",
        "...#.",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
    ],
    ":": [
        ".....",
        "..#..",
        "..#..",
        ".....",
        "..#..",
        "..#..",
        ".....",
    ],
    "0": [
        ".###.",
        "#...#",
        "#..##",
        "#.#.#",
        "##..#",
        "#...#",
        ".###.",
    ],
}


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


def rendre_reveil_7h07(
    temps: float,
    largeur: int,
    hauteur_lignes_ansi: int,
) -> list[str]:
    """
    Rend un réveil digital sombre affichant "7:07" en rouge avec les deux points
    qui clignotent, dans une ambiance sombre et macabre.
    """
    h_px = hauteur_lignes_ansi * 2
    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    # Clignotement régulier des deux points (1 Hz : 0.5 s allumé, 0.5 s éteint)
    points_allumes = (int(temps * 2.0) % 2) == 0
    # Légère pulsation rouge sur les chiffres
    pulse = 0.88 + 0.12 * math.sin(temps * 4.5)

    cx = largeur * 0.5
    cy = h_px * 0.50

    # Dimensions du boîtier du réveil
    cadre_w = max(24, min(largeur - 8, int(largeur * 0.56)))
    cadre_h = max(12, min(h_px - 6, int(h_px * 0.44)))
    x0 = int(cx - cadre_w * 0.5)
    x1 = x0 + cadre_w
    y0 = int(cy - cadre_h * 0.5)
    y1 = y0 + cadre_h

    # Écran intérieur du réveil
    ecran_w = max(16, cadre_w - 6)
    ecran_h = max(8, cadre_h - 4)
    ex0 = int(cx - ecran_w * 0.5)
    ex1 = ex0 + ecran_w
    ey0 = int(cy - ecran_h * 0.5)
    ey1 = ey0 + ecran_h

    # Grille des caractères "7:07" (4 glyphes de 5x7 + 1 px d'espacement entre chacun)
    # Largeur en pixels de glyphe : 5*4 + 1*3 = 23 colonnes, hauteur : 7 lignes
    suite = ["7", ":", "0", "7"]
    glyphe_w = 5
    glyphe_h = 7
    esp_x = 1
    total_glyphes_w = len(suite) * glyphe_w + (len(suite) - 1) * esp_x  # 23

    scale_x = max(1.0, (ecran_w - 4) / total_glyphes_w)
    scale_y = max(1.0, (ecran_h - 2) / glyphe_h)
    scale = max(1.0, min(scale_x * 0.85, scale_y))

    dessin_w = total_glyphes_w * scale
    dessin_h = glyphe_h * scale
    gx0 = cx - dessin_w * 0.5
    gy0 = cy - dessin_h * 0.5

    # Pré-calcule la position des deux points pour le halo local lorsqu'ils clignotent
    colon_x = gx0 + (1 * (glyphe_w + esp_x) + glyphe_w * 0.5) * scale
    colon_y = cy

    for y in range(h_px):
        ny = y / max(1, h_px - 1)
        for x in range(largeur):
            nx = x / max(1, largeur - 1)

            # Fond sombre / table de nuit inquiétante
            col = melanger(FOND_ABIME, ROUGE_PROFOND, 0.22 + 0.28 * ny)
            if y > int(h_px * 0.72):
                # Surface sombre sous le réveil
                col = melanger(col, BORDEAUX, 0.28)

            # Lueur rouge diffuse projetée autour du réveil
            dist_reveil = math.hypot((x - cx) * 0.55, y - cy)
            rayon_lueur = max(8.0, cadre_w * 0.72)
            if dist_reveil < rayon_lueur:
                lueur = ((1.0 - dist_reveil / rayon_lueur) ** 1.8) * 0.35 * pulse
                col = melanger(col, ROUGE_SANG, lueur)

            # Boîtier extérieur du réveil
            if x0 <= x <= x1 and y0 <= y <= y1:
                c_boit = melanger(FOND_ABIME, BOITIER_SOMBRE, 0.85)
                # Liseré discret os / bordeaux sur l'arête supérieure
                if y == y0 and x0 < x < x1:
                    c_boit = melanger(c_boit, OS_SOMBRE, 0.25)
                elif x in (x0, x1) or y in (y0, y1):
                    c_boit = melanger(c_boit, BORDEAUX, 0.45)

                # Écran digital encastré
                if ex0 <= x <= ex1 and ey0 <= y <= ey1:
                    c_ecran = melanger((6, 3, 4), ROUGE_ETEINT, 0.35)

                    # Vérifie si (x, y) tombe sur un pixel allumé d'un glyphe
                    allume = False
                    est_deux_points = False

                    if gx0 <= x < gx0 + dessin_w and gy0 <= y < gy0 + dessin_h:
                        rel_col_float = (x - gx0) / scale
                        rel_row = int((y - gy0) / scale)
                        if 0 <= rel_row < glyphe_h:
                            stride = glyphe_w + esp_x
                            idx_g = int(rel_col_float // stride)
                            pos_in_g = int(rel_col_float % stride)
                            if 0 <= idx_g < len(suite) and pos_in_g < glyphe_w:
                                ch = suite[idx_g]
                                if GLYPHES_DIGITAIS[ch][rel_row][pos_in_g] == "#":
                                    if ch == ":":
                                        est_deux_points = True
                                        allume = points_allumes
                                    else:
                                        allume = True

                    if allume:
                        c_chiffre = melanger(ROUGE_SANG, ROUGE_ECLAT, 0.55)
                        c_chiffre = (
                            min(255, int(c_chiffre[0] * pulse)),
                            min(255, int(c_chiffre[1] * pulse)),
                            min(255, int(c_chiffre[2] * pulse)),
                        )
                        c_ecran = c_chiffre
                    elif est_deux_points and not points_allumes:
                        # Deux points éteints : reste discret sur le fond sombre de l'écran
                        c_ecran = melanger((6, 3, 4), ROUGE_ETEINT, 0.45)
                    else:
                        # Petit halo rouge autour des deux points quand ils s'allument
                        if points_allumes:
                            d_col = math.hypot((x - colon_x) * 0.7, y - colon_y)
                            if d_col < max(2.2, scale * 1.4):
                                h_col = (1.0 - d_col / max(2.2, scale * 1.4)) ** 1.5
                                c_ecran = melanger(c_ecran, ROUGE_SANG, h_col * 0.45)

                    c_boit = c_ecran

                col = c_boit

            pixels[y][x] = col

    lignes = []
    for y in range(0, h_px - 1, 2):
        haut = pixels[y]
        bas = pixels[y + 1]
        lignes.append(
            "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur)) + RESET
        )
    return lignes


def jouer_reveil_7h07(duree: float = 4.0, fps: float = 18.0) -> None:
    """
    Affiche le réveil digital "7:07" en rouge avec les deux points clignotants
    pendant environ `duree` secondes (4.0 s par défaut).
    """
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
            maintenant = time.perf_counter()
            temps = maintenant - debut
            if temps >= duree:
                break

            cadre = rendre_reveil_7h07(temps, largeur, hauteur_lignes_ansi)
            sys.stdout.write("\033[H" + "\n".join(cadre) + "\n")
            sys.stdout.flush()

            reste = cible_frame - (time.perf_counter() - maintenant)
            if reste > 0:
                time.sleep(reste)
    finally:
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()


if __name__ == "__main__":
    if couleurs_disponibles():
        jouer_reveil_7h07(duree=4.0, fps=18.0)