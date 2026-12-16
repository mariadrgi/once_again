""" ATTENTION : 100 % FAIT PAR IA """


"""
ascii_derriere_les_yeux : animation ANSI demi-blocs "▀" (sans texte) :
POV depuis la tête d'une personne, comme derrière ses yeux ; elle tient dans sa main
une barre de céréales et ses yeux clignent de plus en plus lentement avant de se fermer.

Palette : abîme sombre, rouge sang, bordeaux, os/cendres.
"""

import math
import os
import sys
import time

# Palette macabre sombre : abîme, rouge sang, bordeaux, os/cendres
FOND_ABIME = (10, 5, 7)
ROUGE_SANG = (220, 28, 42)
BORDEAUX = (105, 12, 20)
ROUGE_PROFOND = (58, 7, 12)
OS_CLAIR = (228, 220, 210)
OS_SOMBRE = (135, 118, 108)
PEAU_SOMBRE = (72, 34, 38)
PEAU_ECLAIREE = (165, 118, 108)
CEREALE_CLAIRE = (218, 185, 130)
CEREALE_FONCEE = (120, 62, 34)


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


def fermeture_paupieres(prog: float) -> float:
    """
    Retourne le degré de fermeture des paupières entre 0.0 (ouvert) et 1.0 (fermé).
    Les clignements deviennent de plus en plus lents et espacés, puis la paupière
    retombe définitivement jusqu'à 1.0.
    """
    # Fin de l'animation : fermeture complète définitive sur les derniers 18 %
    if prog >= 0.82:
        t_fin = (prog - 0.82) / 0.18
        return min(1.0, 0.25 + 0.75 * (t_fin ** 1.7))

    # Phases de clignement de plus en plus lentes :
    # Clignement 1 (rapide) : ~0.16..0.24
    # Clignement 2 (plus lent) : ~0.38..0.50
    # Clignement 3 (très lent / lourd) : ~0.62..0.80
    clignements = [
        (0.16, 0.24, 0.72),
        (0.38, 0.50, 0.85),
        (0.62, 0.80, 0.96),
    ]

    # Fatigue générale qui alourdit progressivement la vue
    fatigue = 0.25 * (prog ** 1.6)
    fermeture = fatigue

    for debut_c, fin_c, pic in clignements:
        if debut_c <= prog <= fin_c:
            u = (prog - debut_c) / (fin_c - debut_c)
            # Montée plus lente que l'ouverture (paupières lourdes)
            if u < 0.62:
                forme = math.sin((u / 0.62) * (math.pi * 0.5)) ** 1.3
            else:
                forme = math.cos(((u - 0.62) / 0.38) * (math.pi * 0.5)) ** 1.1
            fermeture = max(fermeture, fatigue + (pic - fatigue) * forme)

    return min(1.0, fermeture)


def rendre_vue_yeux_et_barre(
    temps: float,
    prog: float,
    largeur: int,
    hauteur_lignes_ansi: int,
) -> list[str]:
    """
    Rend la vue subjective depuis l'intérieur de la tête / derrière les yeux :
    - pièce / couloir sombre macabre en arrière-plan
    - main tendue tenant une barre de céréales qui vacille légèrement avec la fatigue
    - bord orbitaire / contour crânien subtil et paupières qui se ferment progressivement
    """
    h_px = hauteur_lignes_ansi * 2
    fermeture = fermeture_paupieres(prog)
    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    # Léger affaissement de la tête et de la main à mesure que les yeux se ferment
    affaisse_y = fermeture * (h_px * 0.14) + math.sin(temps * 1.6) * (0.8 * (1.0 - fermeture * 0.6))
    tanguage_x = math.cos(temps * 1.1) * (1.2 * (1.0 - fermeture * 0.5))

    cx = largeur * 0.5 + tanguage_x
    cy = h_px * 0.5 + affaisse_y

    # 1. Environnement sombre vu depuis l'intérieur de la tête
    for y in range(h_px):
        ny = y / max(1, h_px - 1)
        for x in range(largeur):
            nx = x / max(1, largeur - 1)

            # Fond sombre bordeaux / abîme avec une faible lueur d'os / cendre en haut
            lueur_haute = max(0.0, 0.55 - ny) * 0.45
            col = melanger(FOND_ABIME, ROUGE_PROFOND, 0.25 + 0.35 * ny)
            col = melanger(col, OS_SOMBRE, lueur_haute * 0.35)

            # Silhouettes verticales sombres / barreaux ou ombres de pièce
            onde_mur = 0.5 + 0.5 * math.sin(x * 0.22 + tanguage_x * 0.2)
            col = melanger(col, BORDEAUX, onde_mur * 0.22)

            pixels[y][x] = col

    # 2. Main tenue devant soi + barre de céréales
    # Position de la main (légèrement à droite et vers le bas, s'abaissant avec la fatigue)
    main_cx = cx + largeur * 0.10
    main_cy = cy + h_px * 0.14

    barre_w = max(8.0, largeur * 0.20)
    barre_h = max(3.0, h_px * 0.085)
    barre_x0 = main_cx - barre_w * 0.52
    barre_x1 = barre_x0 + barre_w
    barre_y0 = main_cy - barre_h * 0.65
    barre_y1 = barre_y0 + barre_h

    for y in range(h_px):
        for x in range(largeur):
            # Barre de céréales (graines, flocons, éclats clairs et foncés)
            if barre_x0 <= x <= barre_x1 and barre_y0 <= y <= barre_y1:
                tx = (x - barre_x0) / max(1.0, barre_w)
                ty = (y - barre_y0) / max(1.0, barre_h)
                grain = math.sin(x * 1.9 + y * 2.7) * math.cos(x * 1.1 - y * 2.1)

                if grain > 0.25:
                    c_barre = melanger(CEREALE_CLAIRE, OS_CLAIR, 0.45)
                elif grain < -0.25:
                    c_barre = melanger(CEREALE_FONCEE, BORDEAUX, 0.45)
                else:
                    c_barre = melanger(CEREALE_FONCEE, CEREALE_CLAIRE, 0.55)

                # Ombre sur le bord inférieur de la barre
                if ty > 0.78 or tx < 0.08:
                    c_barre = melanger(c_barre, FOND_ABIME, 0.45)
                pixels[y][x] = c_barre
                continue

            # Doigts repliés autour de la barre + main / poignet descendant vers le bas
            doigt_touche = False
            for idx_d in range(4):
                dy_cible = barre_y0 + barre_h * (0.22 + idx_d * 0.22)
                dx_cible = barre_x0 + barre_w * (0.15 + idx_d * 0.12)
                if abs(y - dy_cible) <= max(0.7, barre_h * 0.11) and (dx_cible - 2.2) <= x <= (dx_cible + 1.2):
                    doigt_touche = True
                    break

            # Paume et avant-bras / poignet vers le bas-droit
            dist_paume = math.hypot((x - (main_cx + 1.5)) * 0.75, (y - (main_cy + barre_h * 0.65)) * 1.15)
            rayon_paume = max(3.5, min(largeur * 0.14, h_px * 0.16))
            bras = (
                x >= main_cx - rayon_paume * 0.45
                and x <= largeur * 0.86
                and y >= main_cy + barre_h * 0.45
            )

            if doigt_touche or dist_paume <= rayon_paume or bras:
                # Éclairage discret os / rouge bordeaux sur la main
                ombre_main = 0.35 + 0.35 * min(1.0, max(0.0, (y - main_cy) / max(1.0, h_px * 0.35)))
                c_main = melanger(PEAU_ECLAIREE, PEAU_SOMBRE, ombre_main)
                c_main = melanger(c_main, BORDEAUX, 0.32)
                if doigt_touche:
                    c_main = melanger(c_main, OS_CLAIR, 0.22)
                pixels[y][x] = c_main

    # 3. Contour subtil "derrière les yeux" (bord de l'orbite / tête)
    for y in range(h_px):
        for x in range(largeur):
            dx = (x - cx) / max(1.0, largeur * 0.52)
            dy = (y - cy) / max(1.0, h_px * 0.52)
            r_bord = math.sqrt(dx * dx + dy * dy)
            if r_bord > 0.78:
                vignettage = min(1.0, (r_bord - 0.78) / 0.25) ** 1.5
                pixels[y][x] = melanger(pixels[y][x], FOND_ABIME, vignettage * 0.85)

    # 4. Paupières supérieure et inférieure qui se ferment de plus en plus lentement
    # Quand fermeture == 0 : paupières écartées (ligne supérieure tout en haut, inférieure tout en bas)
    # Quand fermeture == 1 : elles se rejoignent au centre et plongent dans le noir/rouge sombre
    ligne_fermeture = h_px * 0.52 + affaisse_y * 0.5
    paupiere_sup_y = fermeture * ligne_fermeture
    paupiere_inf_y = h_px - fermeture * (h_px - ligne_fermeture)

    if fermeture > 0.005:
        for y in range(h_px):
            au_dessus = y <= paupiere_sup_y
            en_dessous = y >= paupiere_inf_y
            if au_dessus or en_dessous:
                # Bord interne de la paupière (cils / bord rouge sang-bordeaux avant fermeture totale)
                dist_bord = (paupiere_sup_y - y) if au_dessus else (y - paupiere_inf_y)
                if fermeture < 0.98 and dist_bord < 2.2:
                    t_bord = 1.0 - (dist_bord / 2.2)
                    c_paup = melanger(FOND_ABIME, ROUGE_SANG, t_bord * 0.55)
                else:
                    c_paup = FOND_ABIME

                for x in range(largeur):
                    pixels[y][x] = c_paup

    lignes = []
    for y in range(0, h_px - 1, 2):
        haut = pixels[y]
        bas = pixels[y + 1]
        lignes.append(
            "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur)) + RESET
        )
    return lignes


def jouer_derriere_les_yeux(duree: float = 5.0, fps: float = 18.0) -> None:
    """
    Joue la scène POV depuis la tête / derrière les yeux avec la barre de céréales
    et le clignement de plus en plus lent jusqu'à fermeture complète pendant `duree` s.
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

            prog = min(1.0, temps / max(0.001, duree))
            cadre = rendre_vue_yeux_et_barre(
                temps, prog, largeur, hauteur_lignes_ansi
            )
            sys.stdout.write("\033[H" + "\n".join(cadre) + "\n")
            sys.stdout.flush()

            reste = cible_frame - (time.perf_counter() - maintenant)
            if reste > 0:
                time.sleep(reste)

        # Dernière image : yeux complètement fermés
        cadre_clos = rendre_vue_yeux_et_barre(
            duree, 1.0, largeur, hauteur_lignes_ansi
        )
        sys.stdout.write("\033[H" + "\n".join(cadre_clos) + "\n")
        sys.stdout.flush()
    finally:
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()


if __name__ == "__main__":
    if couleurs_disponibles():
        jouer_derriere_les_yeux(duree=5.0, fps=18.0)