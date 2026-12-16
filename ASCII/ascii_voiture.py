""" ATTENTION : 100 % FAIT PAR IA """


"""
ascii_garage_capot : animation ANSI demi-blocs "▀" (sans texte) :
1) une voiture détaillée vue de profil dans un garage (avant à gauche,
   arrière à droite, toit/vitres/montants, passages de roues, jantes,
   poignées/baguettes, phare/feu, poutres/étagère/bidons/outils/lampe,
   sol dallé en perspective avec reflets),
2) le capot avant qui se soulève de profil pour dévoiler la batterie
   et ses cosses, le bloc moteur nervuré + poulie/courroie, les durites
   et des fils sectionnés (bouts dénudés + étincelles rouge sang) entre
   la batterie et le moteur.

Palette : abîme, rouge sang, bordeaux, os/cendres.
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


def rendre_voiture_profil_garage(
    temps: float, largeur: int, hauteur_lignes_ansi: int
) -> list[str]:
    """
    Scène 1 détaillée : voiture vue de profil latéral dans un garage
    (avant à gauche, arrière à droite, toit/vitres/montants, passages de roues,
    jantes détaillées, lignes de caisse, phare/feu, poutres/étagère/bidons/outils,
    sol dallé en perspective et reflets).
    """
    h_px = hauteur_lignes_ansi * 2
    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    sol_y = int(h_px * 0.68)
    mur_y0 = int(h_px * 0.11)
    etagere_y = int(h_px * 0.33)
    lampe_y = int(h_px * 0.18)

    pulsation = 0.65 + 0.35 * math.sin(temps * 4.4)

    # 1. Garage : mur du fond, poutres, étagère, bidons/outils, lampe et sol
    for y in range(h_px):
        for x in range(largeur):
            if y < sol_y:
                ny = (y - mur_y0) / max(1.0, sol_y - mur_y0)
                grain = 0.5 + 0.5 * math.sin(x * 0.42) * math.cos(y * 0.52)
                col = melanger(OS_SOMBRE, BORDEAUX, 0.46 + 0.14 * grain)

                # Poutres verticales et traverse haute
                for px_ratio in (0.09, 0.48, 0.90):
                    if abs(x - largeur * px_ratio) < 1.1 and y >= mur_y0:
                        col = melanger(FER_NOIR, BORDEAUX, 0.34)
                if abs(y - mur_y0) < 1.1 and largeur * 0.06 <= x <= largeur * 0.94:
                    col = melanger(OS_DOUX, FER_NOIR, 0.45)

                # Étagère, bidon, caisse, pièce et outils suspendus
                if y == etagere_y and largeur * 0.08 <= x <= largeur * 0.92:
                    col = melanger(OS_DOUX, OS_CLAIR, 0.38)
                elif y == etagere_y + 1 and largeur * 0.09 <= x <= largeur * 0.91:
                    col = melanger(FER_NOIR, BORDEAUX, 0.4)
                elif etagere_y - 4 <= y < etagere_y:
                    if int(largeur * 0.14) <= x <= int(largeur * 0.18):
                        col = melanger(BORDEAUX, ROUGE_PROFOND, 0.45)
                        if y == etagere_y - 4 and x == int(largeur * 0.16):
                            col = OS_DOUX
                        elif y == etagere_y - 2 and x == int(largeur * 0.16):
                            col = OS_SOMBRE
                    elif int(largeur * 0.24) <= x <= int(largeur * 0.34):
                        col = melanger(OS_SOMBRE, OS_DOUX, 0.4)
                        if x in (int(largeur * 0.24), int(largeur * 0.34)) or y == etagere_y - 4:
                            col = melanger(col, OS_CLAIR, 0.32)
                        elif y == etagere_y - 2 and int(largeur * 0.27) <= x <= int(largeur * 0.31):
                            col = melanger(BORDEAUX, ROUGE_SANG, 0.35)
                    elif int(largeur * 0.76) <= x <= int(largeur * 0.82):
                        col = melanger(OS_SOMBRE, BORDEAUX, 0.48)
                        if y == etagere_y - 4:
                            col = melanger(col, OS_DOUX, 0.35)

                if (
                    etagere_y + 2 <= y <= etagere_y + 4
                    and int(round(x)) % 5 == 0
                    and largeur * 0.55 <= x <= largeur * 0.82
                ):
                    col = melanger(OS_DOUX, OS_CLAIR, 0.38)

                # Rampe lumineuse au fond
                if y == lampe_y and abs(x - largeur * 0.48) <= largeur * 0.17:
                    col = melanger(OS_DOUX, ROUGE_SANG, pulsation * 0.72)
                elif y == lampe_y + 1 and abs(x - largeur * 0.48) <= largeur * 0.15:
                    col = melanger(col, ROUGE_SANG, pulsation * 0.35)

                col = melanger(col, FOND_ABIME, 0.28 * (1.0 - ny))
            else:
                prof = (y - sol_y) / max(1, h_px - sol_y)
                col = melanger(
                    melanger(BORDEAUX, FOND_ABIME, 0.58),
                    OS_SOMBRE,
                    0.22 * (1.0 - prof),
                )
                if y % 3 == 0 or (x % 9 < 0.8):
                    col = melanger(col, FOND_ABIME, 0.35)
                if prof < 0.44 and largeur * 0.18 <= x <= largeur * 0.82:
                    col = melanger(col, BORDEAUX, (0.44 - prof) * 0.36)
                    if largeur * 0.19 <= x <= largeur * 0.36:
                        col = melanger(col, ROUGE_SANG, (0.44 - prof) * 0.24 * pulsation)

            pixels[y][x] = col

    # 2. Silhouette détaillée de profil latéral (avant à gauche, arrière à droite)
    base_y = sol_y + 1.0
    toit_y = sol_y - h_px * 0.34
    capot_y = sol_y - h_px * 0.18
    ceinture_y = sol_y - h_px * 0.13
    bas_caisse_y = base_y - 1.4

    avant_x = largeur * 0.20
    arriere_x = largeur * 0.80
    capot_fin_x = largeur * 0.38
    toit_debut_x = largeur * 0.45
    toit_fin_x = largeur * 0.71
    roue_av_x = largeur * 0.31
    roue_ar_x = largeur * 0.69

    for y in range(max(1, int(round(toit_y - 1))), min(h_px, int(round(base_y)) + 1)):
        for x in range(max(1, int(round(avant_x - 1))), min(largeur - 1, int(round(arriere_x + 2)))):
            # Contour supérieur : capot, pare-brise incliné, toit, lunette arrière
            if x < capot_fin_x:
                t_cap = max(0.0, (x - avant_x) / max(1.0, capot_fin_x - avant_x))
                y_haut = capot_y + (1.0 - t_cap) * 1.4
            elif x < toit_debut_x:
                t_pb = (x - capot_fin_x) / max(1.0, toit_debut_x - capot_fin_x)
                y_haut = capot_y - t_pb * (capot_y - toit_y)
            elif x <= toit_fin_x:
                y_haut = toit_y
            else:
                t_ar = min(1.0, (x - toit_fin_x) / max(1.0, arriere_x - toit_fin_x))
                y_haut = toit_y + t_ar * (ceinture_y - toit_y)

            # Arc des passages de roues
            d_av = math.hypot(x - roue_av_x, y - base_y)
            d_ar = math.hypot(x - roue_ar_x, y - base_y)
            dans_passage_roue = (d_av < 3.4 or d_ar < 3.4) and y <= base_y

            if y_haut <= y <= base_y - 0.8 and not dans_passage_roue:
                c_prof = melanger(FER_NOIR, BORDEAUX, 0.36)

                # Arêtes, bas de caisse et ligne de ceinture
                if abs(y - y_haut) < 1.1:
                    c_prof = melanger(OS_DOUX, OS_CLAIR, 0.46)
                elif abs(y - ceinture_y) < 0.85:
                    c_prof = melanger(c_prof, OS_SOMBRE, 0.44)
                elif abs(y - bas_caisse_y) < 0.75:
                    c_prof = melanger(c_prof, OS_SOMBRE, 0.35)
                elif abs(x - avant_x) < 1.0 or abs(x - arriere_x) < 1.0:
                    c_prof = melanger(c_prof, OS_SOMBRE, 0.38)

                # Sourcils / bordure de passage de roue
                if (3.4 <= d_av <= 4.1) or (3.4 <= d_ar <= 4.1):
                    c_prof = melanger(c_prof, OS_DOUX, 0.35)

                # Vitres et montants (pilier A, B, C)
                vitre_y0 = toit_y + 1.5
                vitre_y1 = capot_y - 0.8
                if vitre_y0 <= y <= vitre_y1 and capot_fin_x + 1.2 <= x <= toit_fin_x - 0.8:
                    c_prof = melanger(FOND_ABIME, OS_SOMBRE, 0.32)
                    if abs((x - y * 0.55) % 9.0 - 2.0) < 0.85:
                        c_prof = melanger(c_prof, OS_CLAIR, 0.46)
                    if abs(x - largeur * 0.57) < 0.9:
                        c_prof = melanger(FER_NOIR, BORDEAUX, 0.46)

                # Joints de portières et poignées
                if abs(x - largeur * 0.55) < 0.7 and y >= capot_y:
                    c_prof = melanger(c_prof, FOND_ABIME, 0.42)
                if abs(x - largeur * 0.52) <= 1.0 and abs(y - (ceinture_y + 1.4)) <= 0.65:
                    c_prof = melanger(OS_DOUX, OS_CLAIR, 0.36)
                if abs(x - largeur * 0.66) <= 1.0 and abs(y - (ceinture_y + 1.4)) <= 0.65:
                    c_prof = melanger(OS_DOUX, OS_CLAIR, 0.36)

                pixels[y][x] = c_prof

    # 3. Phare avant (gauche) et feu arrière (droite)
    phare_x = int(round(avant_x + 1.0))
    phare_y = int(round(ceinture_y - 0.5))
    for dy in range(-1, 2):
        for dx in range(-1, 2):
            xx = phare_x + dx
            yy = phare_y + dy
            if 0 <= xx < largeur and 0 <= yy < h_px:
                d = math.hypot(dx, dy)
                if d <= 0.9:
                    pixels[yy][xx] = melanger(OS_CLAIR, ROUGE_SANG, 0.25 * pulsation)
                elif d <= 2.4:
                    pixels[yy][xx] = melanger(
                        pixels[yy][xx], ROUGE_SANG, (1.0 - d / 2.4) * 0.4 * pulsation
                    )

    feu_ar_x = int(round(arriere_x - 1.0))
    feu_ar_y = int(round(ceinture_y - 0.5))
    for dy in range(-1, 2):
        for dx in range(-1, 1):
            xx = feu_ar_x + dx
            yy = feu_ar_y + dy
            if 0 <= xx < largeur and 0 <= yy < h_px:
                pixels[yy][xx] = melanger(BORDEAUX, ROUGE_SANG, 0.68 * pulsation)

    # 4. Deux roues détaillées de profil (avant et arrière)
    for rx in (int(round(roue_av_x)), int(round(roue_ar_x))):
        ry = int(round(base_y))
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                xx = rx + dx
                yy = ry + dy
                r2 = dx * dx + dy * dy
                if 0 <= xx < largeur and 0 <= yy < h_px and r2 <= 5:
                    if r2 <= 1:
                        c_roue = melanger(OS_CLAIR, BORDEAUX, 0.32)
                    elif r2 <= 3:
                        c_roue = melanger(OS_SOMBRE, FER_NOIR, 0.45)
                    else:
                        c_roue = melanger(FER_NOIR, OS_SOMBRE, 0.22)
                    pixels[yy][xx] = c_roue

    return pixels_vers_lignes(pixels, largeur, h_px)


def rendre_capot_profil_et_fils_sectionnes(
    ouverture: float, temps: float, largeur: int, hauteur_lignes_ansi: int
) -> list[str]:
    """
    Scène 2 détaillée : plan rapproché de profil sur l'avant de la voiture dont le capot
    se soulève (`ouverture` 0.0 -> 1.0), révélant la batterie et ses cosses, le bloc moteur
    nervuré + poulie/courroie, les durites et des fils sectionnés entre la batterie
    et le moteur (bouts dénudés + étincelles rouge sang).
    """
    ouverture = max(0.0, min(1.0, ouverture))
    h_px = hauteur_lignes_ansi * 2
    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    pulsation = 0.6 + 0.4 * math.sin(temps * 5.2)
    rot_poulie = temps * 7.5

    # Fond de garage sombre / bordeaux avec légère lueur d'atelier
    for y in range(h_px):
        for x in range(largeur):
            pixels[y][x] = melanger(FOND_ABIME, BORDEAUX, 0.17 * (1.0 - y / max(1, h_px)))

    baie_x0 = int(largeur * 0.14)
    baie_x1 = int(largeur * 0.86)
    baie_y0 = int(h_px * 0.46)
    baie_y1 = int(h_px * 0.85)
    baie_w = max(1.0, baie_x1 - baie_x0)
    baie_h = max(1.0, baie_y1 - baie_y0)

    mot_x0 = baie_x0 + baie_w * 0.12
    mot_x1 = baie_x0 + baie_w * 0.44
    mot_y0 = baie_y0 + max(2.0, baie_h * 0.24)
    mot_y1 = baie_y1 - max(2.0, baie_h * 0.14)

    bat_x0 = baie_x0 + baie_w * 0.64
    bat_x1 = baie_x0 + baie_w * 0.86
    bat_y0 = baie_y0 + max(2.0, baie_h * 0.30)
    bat_y1 = baie_y1 - max(2.0, baie_h * 0.18)

    if ouverture > 0.03:
        # 1. Baie moteur détaillée
        for y in range(baie_y0, baie_y1 + 1):
            for x in range(baie_x0, baie_x1 + 1):
                c_baie = melanger(FOND_ABIME, METAL_SOMBRE, 0.68)
                if x in (baie_x0, baie_x1) or y in (baie_y0, baie_y1):
                    c_baie = melanger(c_baie, OS_SOMBRE, 0.44)
                if y == baie_y1 - 1:
                    c_baie = melanger(c_baie, OS_DOUX, 0.32)
                pixels[y][x] = c_baie

        # 2. Bloc moteur nervuré + bouchon + durite supérieure + courroie/poulie
        for y in range(max(0, int(round(mot_y0))), min(h_px, int(round(mot_y1)) + 1)):
            for x in range(max(0, int(round(mot_x0))), min(largeur, int(round(mot_x1)) + 1)):
                c_m = melanger(OS_SOMBRE, BORDEAUX, 0.44)
                if abs(x - mot_x0) < 1.1 or abs(x - mot_x1) < 1.1 or abs(y - mot_y0) < 1.1:
                    c_m = melanger(c_m, OS_CLAIR, 0.44)
                elif y % 2 == 0 and mot_x0 + 2 <= x <= mot_x1 - 2:
                    c_m = melanger(c_m, OS_DOUX, 0.50)
                if abs(x - (mot_x0 + (mot_x1 - mot_x0) * 0.45)) <= 1.1 and abs(y - (mot_y0 + 2)) <= 0.9:
                    c_m = melanger(OS_CLAIR, BORDEAUX, 0.36)
                pixels[y][x] = c_m

        # Durite supérieure bordeaux/os au-dessus du moteur
        tracer_segment(
            pixels,
            baie_x0 + 2.0,
            baie_y0 + 2.0,
            mot_x1,
            mot_y0 + 1.2,
            melanger(BORDEAUX, OS_SOMBRE, 0.35),
            0.65,
        )

        poulie_cx = mot_x0 - 2.5
        poulie_cy = (mot_y0 + mot_y1) * 0.55
        for dy in range(-3, 4):
            for dx in range(-3, 4):
                xx = int(round(poulie_cx + dx))
                yy = int(round(poulie_cy + dy))
                d = math.hypot(dx, dy)
                if 0 <= xx < largeur and 0 <= yy < h_px and d <= 3.0:
                    if d >= 2.1:
                        pixels[yy][xx] = melanger(FER_NOIR, OS_SOMBRE, 0.38)
                    else:
                        r_anim = 0.7 + 0.6 * math.cos(rot_poulie)
                        pixels[yy][xx] = melanger(OS_DOUX, OS_CLAIR, 0.46 if d <= r_anim else 0.12)

        # 3. Batterie détaillée + bornes + et -
        for y in range(max(0, int(round(bat_y0))), min(h_px, int(round(bat_y1)) + 1)):
            for x in range(max(0, int(round(bat_x0))), min(largeur, int(round(bat_x1)) + 1)):
                c_b = melanger(FER_NOIR, OS_SOMBRE, 0.36)
                if abs(y - bat_y0) < 1.1 or abs(x - bat_x0) < 1.1:
                    c_b = melanger(c_b, OS_DOUX, 0.46)
                elif abs(x - bat_x1) < 1.1:
                    c_b = melanger(c_b, BORDEAUX, 0.42)
                pixels[y][x] = c_b

        borne_g_x = bat_x0 + (bat_x1 - bat_x0) * 0.25
        borne_d_x = bat_x0 + (bat_x1 - bat_x0) * 0.75
        borne_y = bat_y0 - 1.2
        tracer_segment(pixels, borne_g_x - 0.8, borne_y, borne_g_x + 0.8, borne_y, ROUGE_SANG, 0.7)
        tracer_segment(pixels, borne_d_x - 0.8, borne_y, borne_d_x + 0.8, borne_y, OS_CLAIR, 0.7)

        # 4. Fils sectionnés entre la batterie (droite) et le moteur (gauche)
        zone_coupe_x = (mot_x1 + bat_x0) * 0.5
        niveaux_y = [
            bat_y0 + 1.2,
            bat_y0 + 3.2,
            bat_y0 + 5.2,
        ]
        couleurs_fils = [ROUGE_SANG, BORDEAUX, OS_DOUX]

        for idx, fy in enumerate(niveaux_y):
            c_fil = couleurs_fils[idx]
            fin_d_x = zone_coupe_x + 1.8 + (idx - 1) * 1.1
            fin_d_y = fy + 0.6 * math.sin(temps * 3.0 + idx)
            tracer_segment(pixels, borne_g_x, borne_y, fin_d_x, fin_d_y, c_fil, 0.65)
            tracer_segment(pixels, fin_d_x, fin_d_y, fin_d_x - 1.1, fin_d_y + 0.2, OS_CLAIR, 0.5)

            dep_g_x = mot_x1 - 1.0
            dep_g_y = fy + 1.2
            fin_g_x = zone_coupe_x - 2.0 + (idx - 1) * 0.9
            fin_g_y = fy + 1.5 + 0.6 * math.cos(temps * 2.7 + idx)
            tracer_segment(pixels, dep_g_x, dep_g_y, fin_g_x, fin_g_y, c_fil, 0.65)
            tracer_segment(pixels, fin_g_x, fin_g_y, fin_g_x + 1.1, fin_g_y - 0.2, OS_CLAIR, 0.5)

            etincelle_phase = 0.5 + 0.5 * math.sin(temps * 11.0 + idx * 2.1)
            if etincelle_phase > 0.55:
                ex = int(round((fin_g_x + fin_d_x) * 0.5))
                ey = int(round((fin_g_y + fin_d_y) * 0.5))
                for dy in range(-1, 2):
                    for dx in range(-1, 2):
                        xx = ex + dx
                        yy = ey + dy
                        if 0 <= xx < largeur and 0 <= yy < h_px and abs(dx) + abs(dy) <= 1:
                            c_et = OS_CLAIR if (dx == 0 and dy == 0) else ROUGE_SANG
                            pixels[yy][xx] = melanger(pixels[yy][xx], c_et, pulsation * 0.85)

    # 5. Capot de profil qui pivote vers le haut autour de sa charnière arrière (droite)
    hauteur_capot_proj = max(1.0, baie_h * (1.0 - 0.72 * ouverture))
    decalage_haut = ouverture * (h_px * 0.31)
    releve_avant = (h_px * 0.08) * ouverture

    for y in range(max(1, int(round(baie_y0 - decalage_haut - releve_avant - 3))), min(h_px, baie_y1 + 2)):
        for x in range(max(1, baie_x0 - 1), min(largeur - 1, baie_x1 + 2)):
            t_x = (x - baie_x0) / baie_w
            pente_profil = (1.0 - t_x) * releve_avant
            arche = (1.0 - (2.0 * t_x - 1.0) ** 2) * (1.3 * ouverture)
            y_haut = baie_y0 - decalage_haut - pente_profil - arche
            y_bas = y_haut + hauteur_capot_proj

            if y_haut <= y <= y_bas:
                c_cap = melanger(FER_NOIR, BORDEAUX, 0.36)
                if abs(y - y_haut) < 1.1:
                    c_cap = melanger(OS_DOUX, OS_CLAIR, 0.48)
                elif abs(y - y_bas) < 1.1:
                    c_cap = melanger(OS_SOMBRE, BORDEAUX, 0.45)
                elif abs(t_x - 0.25) < 0.035 or abs(t_x - 0.65) < 0.035:
                    c_cap = melanger(c_cap, OS_SOMBRE, 0.42)
                pixels[y][x] = c_cap

    return pixels_vers_lignes(pixels, largeur, h_px)


def jouer_garage_et_capot(
    duree_garage: float = 2.6,
    duree_capot: float = 3.8,
    fps: float = 18.0,
) -> None:
    """
    Joue l'animation complète :
    1) voiture détaillée vue de profil dans le garage,
    2) capot de profil qui se soulève sur le moteur, la batterie et les fils sectionnés.
    """
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 26

    largeur = min(84, max(44, cols - 2))
    hauteur_lignes_ansi = max(12, min(26, rows - 2))
    cible_frame = 1.0 / max(1.0, fps)
    duree_totale = duree_garage + duree_capot

    sys.stdout.write("\033[?25l")
    effacer_ecran()
    try:
        debut = time.perf_counter()
        while True:
            temps = time.perf_counter() - debut
            if temps >= duree_totale:
                break

            t_frame = time.perf_counter()
            if temps < duree_garage:
                cadre = rendre_voiture_profil_garage(temps, largeur, hauteur_lignes_ansi)
            else:
                t_capot = temps - duree_garage
                u = min(1.0, t_capot / max(0.1, duree_capot * 0.75))
                ouverture = 0.5 - 0.5 * math.cos(math.pi * u)
                cadre = rendre_capot_profil_et_fils_sectionnes(
                    ouverture, temps, largeur, hauteur_lignes_ansi
                )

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
        jouer_garage_et_capot()
