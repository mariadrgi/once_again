"""
ascii_calendrier_1_novembre : animation ANSI demi-blocs "▀" (sans texte extérieur) :
scène sombre macabre avec un calendrier papier sur la date du "1" novembre
(feuillets déchirés / cendres, rouge sang, bordeaux, os/cendres), pendant 4 secondes.
"""

import math
import os
import sys
import time

# Palette macabre sombre : abîme, rouge sang, bordeaux, os/cendres
FOND_ABIME = (10, 5, 7)
ROUGE_SANG = (225, 26, 40)
ROUGE_ECLAT = (255, 65, 75)
BORDEAUX = (105, 12, 20)
ROUGE_PROFOND = (58, 7, 12)
OS_CLAIR = (228, 220, 210)
OS_SOMBRE = (120, 106, 98)
PAPIER_CENDRE = (196, 186, 174)
PAPIER_USE = (146, 132, 122)
BOITIER_SOMBRE = (24, 11, 15)

# Glyphes 5x7 pour afficher "1" et "NOV" sur le feuillet
GLYPHES = {
    "1": [
        "..#..",
        ".##..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        ".###.",
    ],
    "N": [
        "#...#",
        "##..#",
        "#.#.#",
        "#..##",
        "#...#",
        "#...#",
        "#...#",
    ],
    "O": [
        ".###.",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        ".###.",
    ],
    "V": [
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        ".#.#.",
        "..#..",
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


def rendre_calendrier_1_nov(
    temps: float,
    largeur: int,
    hauteur_lignes_ansi: int,
) -> list[str]:
    """
    Rend un calendrier papier macabre figé sur le 1er novembre, avec légère
    ondulation, cendres/braises en arrière-plan et pulsation rouge sang.
    """
    h_px = hauteur_lignes_ansi * 2
    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    pulse = 0.88 + 0.12 * math.sin(temps * 4.2)
    brise = math.sin(temps * 2.6)

    cx = largeur * 0.5
    cy = h_px * 0.52

    # Dimensions du bloc-calendrier papier
    bloc_w = max(28, min(largeur - 12, int(largeur * 0.48)))
    bloc_h = max(18, min(h_px - 8, int(h_px * 0.62)))
    x0 = int(cx - bloc_w * 0.5)
    x1 = x0 + bloc_w
    y0 = int(cy - bloc_h * 0.5)
    y1 = y0 + bloc_h

    # Bandeau supérieur rouge sang / bordeaux ("NOV")
    bandeau_h = max(5, int(bloc_h * 0.25))
    by1 = y0 + bandeau_h

    # Glyphes "NOV" avec espacement clair de 2 px entre chaque lettre
    nov_chars = ["N", "O", "V"]
    gw, gh, esp = 5, 7, 2
    nov_w_px = len(nov_chars) * gw + (len(nov_chars) - 1) * esp  # 19 px
    scale_nov = max(1.0, min((bloc_w - 6) / nov_w_px, (bandeau_h - 1) / gh))
    nov_dessin_w = nov_w_px * scale_nov
    nov_dessin_h = gh * scale_nov
    nx0 = cx - nov_dessin_w * 0.5
    ny0 = y0 + (bandeau_h - nov_dessin_h) * 0.5

    # Grand chiffre "1" centré dans le corps du feuillet
    corps_y0 = by1 + 1
    corps_h = max(7, y1 - corps_y0 - 2)
    scale_1 = max(1.0, min((bloc_w - 10) / gw, (corps_h - 2) / gh))
    un_dessin_w = gw * scale_1
    un_dessin_h = gh * scale_1
    ux0 = cx - un_dessin_w * 0.5
    uy0 = corps_y0 + (corps_h - un_dessin_h) * 0.5

    # Cendres et braises flottant autour du calendrier (hors du bloc principal)
    cendres = []
    for i in range(16):
        phase = (temps * (0.16 + 0.03 * (i % 4)) + i * 0.19) % 1.0
        cote = -1.0 if i % 2 == 0 else 1.0
        px = cx + cote * (bloc_w * 0.58 + (i % 5) * 2.2 + math.sin(temps * 1.8 + i) * 2.5)
        py = (h_px * 0.88) - phase * (h_px * 0.76)
        cendres.append((px, py, i % 3 == 0))

    for y in range(h_px):
        ny = y / max(1, h_px - 1)
        for x in range(largeur):
            # Fond abîme et table sombre en bas
            col = melanger(FOND_ABIME, ROUGE_PROFOND, 0.20 + 0.26 * ny)
            if y > int(h_px * 0.78):
                col = melanger(col, BORDEAUX, 0.25)

            # Lueur rouge diffuse derrière le calendrier
            dist = math.hypot((x - cx) * 0.65, (y - cy) * 0.85)
            rayon = max(9.0, bloc_w * 0.82)
            if dist < rayon:
                lueur = ((1.0 - dist / rayon) ** 1.8) * 0.28 * pulse
                col = melanger(col, ROUGE_SANG, lueur)

            # Cendres / braises d'arrière-plan
            for cx_p, cy_p, est_braise in cendres:
                if abs(x - cx_p) < 0.75 and abs(y - cy_p) < 0.75:
                    if est_braise:
                        col = melanger(ROUGE_SANG, ROUGE_ECLAT, 0.5 * pulse)
                    else:
                        col = OS_SOMBRE

            # Feuillets décalés en arrière-plan pour donner l'épaisseur du bloc
            for couche, decal, teinte in (
                (2, 3, PAPIER_USE),
                (1, 2, OS_SOMBRE),
            ):
                if (x0 + decal) <= x <= (x1 + decal) and (y0 + decal) <= y <= (y1 + decal):
                    col = melanger(col, teinte, 0.45)

            # Feuillet principal (bords droits et propres)
            if x0 <= x <= x1 and y0 <= y <= y1:
                bord_dx = min(x - x0, x1 - x)
                bord_dy = min(y - y0, y1 - y)
                usure = 0.25 if (bord_dx == 0 or bord_dy == 0) else 0.0
                c_page = melanger(PAPIER_CENDRE, OS_CLAIR, 0.68 - usure)

                if x in (x0, x1) or y == y1:
                    c_page = melanger(c_page, BORDEAUX, 0.55)

                # Bandeau supérieur rouge sang / bordeaux
                if y <= by1:
                    c_page = melanger(BORDEAUX, ROUGE_SANG, 0.45)
                    if y == y0:
                        c_page = melanger(c_page, BOITIER_SOMBRE, 0.65)

                    # Lettres "NOV"
                    if nx0 <= x < nx0 + nov_dessin_w and ny0 <= y < ny0 + nov_dessin_h:
                        rc = (x - nx0) / scale_nov
                        rr = int((y - ny0) / scale_nov)
                        if 0 <= rr < gh:
                            stride = gw + esp
                            idx = int(rc // stride)
                            pos = int(rc % stride)
                            if 0 <= idx < len(nov_chars) and pos < gw:
                                if GLYPHES[nov_chars[idx]][rr][pos] == "#":
                                    c_page = OS_CLAIR
                else:
                    # Séparation sous le bandeau
                    if y == by1 + 1:
                        c_page = melanger(c_page, BORDEAUX, 0.65)

                    # Grand chiffre "1" en rouge sang avec légère ondulation verticale
                    uy_courant = uy0 + brise * 0.35
                    if ux0 <= x < ux0 + un_dessin_w and uy_courant <= y < uy_courant + un_dessin_h:
                        rc = int((x - ux0) / scale_1)
                        rr = int((y - uy_courant) / scale_1)
                        if 0 <= rr < gh and 0 <= rc < gw:
                            if GLYPHES["1"][rr][rc] == "#":
                                r_col = melanger(ROUGE_SANG, ROUGE_ECLAT, 0.45)
                                c_page = (
                                    min(255, int(r_col[0] * pulse)),
                                    min(255, int(r_col[1] * pulse)),
                                    min(255, int(r_col[2] * pulse)),
                                )

                # Anneaux / reliure sombre en haut du calendrier
                pas_anneau = max(5, bloc_w // 4)
                if y == y0 - 1 and (x - x0) % pas_anneau == 2:
                    c_page = OS_SOMBRE

                col = c_page

            pixels[y][x] = col

    lignes = []
    for y in range(0, h_px - 1, 2):
        haut = pixels[y]
        bas = pixels[y + 1]
        lignes.append(
            "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur)) + RESET
        )
    return lignes


def jouer_calendrier_1_nov(duree: float = 4.0, fps: float = 18.0) -> None:
    """
    Affiche le calendrier papier sur le 1er novembre pendant environ `duree`
    secondes (4.0 s par défaut).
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

            cadre = rendre_calendrier_1_nov(temps, largeur, hauteur_lignes_ansi)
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
        jouer_calendrier_1_nov(duree=4.0, fps=18.0)