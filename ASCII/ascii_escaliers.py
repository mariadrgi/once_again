""" ATTENTION : 100 % FAIT PAR IA """

"""
escaliers_sombres_1_nov_ansi : image fixe ANSI demi-blocs "▀" (sans texte extérieur) :
escalier menaçant montant vers un abîme sombre (rouge sang, bordeaux, os/cendres).
"""

import math
import os
import sys

# Palette sombre / macabre : abîme, rouge sang, bordeaux, os/cendres
FOND_ABIME = (8, 4, 6)
ABIME_HAUT = (3, 1, 3)
ROUGE_SANG = (215, 22, 36)
ROUGE_ECLAT = (255, 62, 72)
BORDEAUX = (102, 10, 18)
ROUGE_PROFOND = (48, 5, 10)
OS_CLAIR = (224, 216, 206)
OS_SOMBRE = (118, 104, 96)
PIERRE_CLAIRE = (178, 168, 158)
PIERRE_USEE = (110, 98, 92)
OMBRE_MARCHE = (28, 10, 14)


def couleurs_disponibles() -> bool:
    """True si le terminal gère les couleurs ANSI 24 bits."""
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


def rendre_escaliers_sombres(
    largeur: int,
    hauteur_lignes_ansi: int,
) -> list[str]:
    """
    Rend une image fixe d'un escalier en perspective montante vers une obscurité
    menaçante, avec cendres/braises, bords irréguliers et lueur bordeaux/sang.
    """
    h_px = hauteur_lignes_ansi * 2
    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    cx = largeur * 0.5
    sommet_y = h_px * 0.16
    base_y = h_px * 0.94

    # Particules de cendre et braises autour de l'escalier
    cendres = []
    for i in range(28):
        t = ((0.09 + i * 0.033) % 1.0)
        cote = -1.0 if i % 2 == 0 else 1.0
        offset_x = cote * (largeur * (0.14 + 0.24 * (i % 5) / 4.0) + math.sin(i * 1.7) * 2.5)
        px = cx + offset_x
        py = base_y - t * (base_y - sommet_y * 0.5)
        est_braise = (i % 4 == 0)
        cendres.append((px, py, est_braise))

    # Pré-calcul des marches de bas (proche, large) vers haut (loin, étroit)
    nb_marches = max(9, min(18, hauteur_lignes_ansi // 2 + 5))
    marches = []
    for m in range(nb_marches):
        # prof = 0.0 en bas (proche), prof -> 1.0 en haut (sommet sombre)
        prof0 = m / nb_marches
        prof1 = (m + 1) / nb_marches
        # Perspective non linéaire : marches plus hautes/larges en bas
        p0_persp = prof0 ** 1.28
        p1_persp = prof1 ** 1.28

        y_top = int(base_y - p1_persp * (base_y - sommet_y))
        y_bot = int(base_y - p0_persp * (base_y - sommet_y))

        # Largeur de la marche rétrécissant vers le haut
        demi_w_bot = largeur * (0.36 * (1.0 - 0.72 * p0_persp))
        demi_w_top = largeur * (0.36 * (1.0 - 0.72 * p1_persp))

        # Légère dérive sinusoïdale pour un aspect inquiétant / tordu
        derive_bot = math.sin(p0_persp * math.pi * 1.15) * (largeur * 0.045)
        derive_top = math.sin(p1_persp * math.pi * 1.15) * (largeur * 0.045)

        marches.append(
            {
                "prof": (prof0 + prof1) * 0.5,
                "y_top": y_top,
                "y_bot": y_bot,
                "x0_bot": cx + derive_bot - demi_w_bot,
                "x1_bot": cx + derive_bot + demi_w_bot,
                "x0_top": cx + derive_top - demi_w_top,
                "x1_top": cx + derive_top + demi_w_top,
            }
        )

    for y in range(h_px):
        ny = y / max(1, h_px - 1)
        for x in range(largeur):
            # Fond abîme : plus noir en haut (sommet inquiétant), lueur bordeaux en bas
            col = melanger(ABIME_HAUT, ROUGE_PROFOND, (ny ** 1.4) * 0.42)
            if ny > 0.76:
                col = melanger(col, BORDEAUX, ((ny - 0.76) / 0.24) * 0.35)

            # Lueur rouge sang diffuse au centre / en contre-jour derrière les marches
            dist = math.hypot((x - cx) * 0.72, (y - h_px * 0.48) * 0.95)
            rayon = max(8.0, largeur * 0.46)
            if dist < rayon:
                lueur = ((1.0 - dist / rayon) ** 2.0) * 0.26
                col = melanger(col, ROUGE_SANG, lueur)

            # Murs latéraux sombres / contreforts d'ombre encadrant l'ascension
            bord_gauche = cx - largeur * (0.44 - 0.22 * (1.0 - ny))
            bord_droite = cx + largeur * (0.44 - 0.22 * (1.0 - ny))
            if x < bord_gauche or x > bord_droite:
                mur_t = min(1.0, abs(x - (bord_gauche if x < bord_gauche else bord_droite)) / 10.0)
                col = melanger(col, FOND_ABIME, 0.35 + 0.45 * mur_t)

            # Cendres et braises flottantes
            for cx_p, cy_p, est_braise in cendres:
                if abs(x - cx_p) < 0.75 and abs(y - cy_p) < 0.75:
                    if est_braise:
                        col = melanger(ROUGE_SANG, ROUGE_ECLAT, 0.55)
                    else:
                        col = OS_SOMBRE

            # Dessin des marches de la plus lointaine à la plus proche
            for idx, m in enumerate(marches):
                y_top = m["y_top"]
                y_bot = m["y_bot"]
                if y_top <= y <= y_bot and y_bot > y_top:
                    v = (y - y_top) / max(1, y_bot - y_top)
                    x_gauche = m["x0_top"] + (m["x0_bot"] - m["x0_top"]) * v
                    x_droite = m["x1_top"] + (m["x1_bot"] - m["x1_top"]) * v

                    # Bords irréguliers / érodés par l'usure et les cendres
                    erod_g = math.sin(y * 1.7 + idx * 2.3) * 0.85
                    erod_d = math.cos(y * 1.9 + idx * 1.7) * 0.85
                    xg = x_gauche + erod_g
                    xd = x_droite + erod_d

                    if xg <= x <= xd:
                        prof = m["prof"]
                        # Dessus de la marche (v proche de 0) vs contremarche / face verticale (v plus grand)
                        hauteur_nez = max(1, (y_bot - y_top) // 3)
                        est_nez = (y - y_top) < hauteur_nez

                        # Grain de pierre / os / cendre
                        grain = 0.5 + 0.5 * math.sin(x * 1.45 + y * 2.1 + idx)
                        base_pierre = melanger(PIERRE_USEE, PIERRE_CLAIRE, grain * 0.65)
                        base_pierre = melanger(base_pierre, OS_CLAIR, 0.25 * (1.0 - prof))

                        if est_nez:
                            # Arête supérieure éclairée faiblement par le rouge / os
                            c_marche = melanger(base_pierre, OS_CLAIR, 0.32)
                            if y == y_top:
                                c_marche = melanger(c_marche, ROUGE_SANG, 0.22 * (1.0 - prof * 0.6))
                        else:
                            # Face avant de la marche plus sombre et marquée de bordeaux / ombre
                            c_marche = melanger(base_pierre, OMBRE_MARCHE, 0.55)
                            if (x + idx * 3) % 7 == 0 and grain > 0.65:
                                c_marche = melanger(c_marche, ROUGE_SANG, 0.35)

                        # Bordure extérieure des marches (bords rouges/bordeaux menaçants)
                        if abs(x - xg) < 1.1 or abs(x - xd) < 1.1:
                            c_marche = melanger(c_marche, BORDEAUX, 0.65)

                        # Enfoncement dans l'obscurité en montant (prof -> 1.0)
                        assombrissement = (prof ** 1.35) * 0.86
                        c_marche = melanger(c_marche, FOND_ABIME, assombrissement)

                        col = c_marche

            # Voile d'ombre tout en haut (le sommet se perd dans le néant)
            if y < int(h_px * 0.22):
                voile = 1.0 - (y / max(1.0, h_px * 0.22))
                col = melanger(col, FOND_ABIME, voile * 0.78)

            pixels[y][x] = col

    lignes = []
    for y in range(0, h_px - 1, 2):
        haut = pixels[y]
        bas = pixels[y + 1]
        lignes.append(
            "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur)) + RESET
        )
    return lignes


def afficher_escaliers_sombres() -> None:
    """Affiche l'image fixe des escaliers sombres en demi-blocs ANSI."""
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 26

    largeur = min(84, max(44, cols - 2))
    hauteur_lignes_ansi = max(12, min(26, rows - 2))

    cadre = rendre_escaliers_sombres(largeur, hauteur_lignes_ansi)
    sys.stdout.write("\n".join(cadre) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    if couleurs_disponibles():
        afficher_escaliers_sombres()