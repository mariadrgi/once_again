""" ATTENTION : 100 % FAIT PAR IA """

"""
ascii_face_a_face : animation ANSI demi-blocs "▀" (sans texte) :
POV du conducteur d'une voiture sur une route sombre effrayante ;
un camion surgit en face, se rapproche à toute vitesse et percute de face.

Palette : abîme sombre, rouge sang, bordeaux, os/cendres et phares aveuglants.
"""

import math
import os
import random
import sys
import time

# Palette macabre sombre : abîme, rouge sang, bordeaux, os/cendres
FOND_ABIME = (10, 5, 7)
ROUGE_SANG = (220, 28, 42)
BORDEAUX = (105, 12, 20)
ROUGE_PROFOND = (58, 7, 12)
OS_CLAIR = (228, 220, 210)
BRUME_ROUTE = (74, 66, 70)
CARROSSERIE_SOMBRE = (24, 10, 14)
PHARE_COEUR = (255, 235, 205)
PHARE_HALO = (220, 35, 45)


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


def rendre_pov_face_a_face(
    temps: float,
    duree: float,
    largeur: int,
    hauteur_lignes_ansi: int,
    rng: random.Random,
) -> list[str]:
    """
    Rend la vue POV du conducteur :
    - pare-brise / montants sombres de la voiture + léger tremblement
    - route sombre qui défile vers le bas avec lignes centrales et bordures inquiétantes
    - camion qui approche en face (progression de 0 à 0.84) puis collision frontale (0.84 à 1.0)
    """
    h_px = hauteur_lignes_ansi * 2
    prog = min(1.0, max(0.0, temps / max(0.001, duree)))

    # L'approche du camion occupe les 84 % du temps, puis l'impact frontal éclate
    seuil_impact = 0.84
    en_approche = prog < seuil_impact
    t_appro = min(1.0, prog / seuil_impact)
    # Accélération exponentielle : le camion bondit d'un coup vers le pare-brise
    zoom = (t_appro ** 2.65) if en_approche else 1.0

    # Tremblement du véhicule qui s'intensifie à l'approche puis explose à l'impact
    if en_approche:
        amp_secousse = 0.2 + 2.4 * (t_appro ** 2.0)
    else:
        t_imp = (prog - seuil_impact) / (1.0 - seuil_impact)
        amp_secousse = 4.5 * ((1.0 - t_imp) ** 1.4)

    sec_x = int(round(math.sin(temps * 47.0) * amp_secousse))
    sec_y = int(round(math.cos(temps * 59.0) * amp_secousse * 0.7))

    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    horizon_y = int(h_px * 0.44)
    cx = largeur * 0.5
    vitesse_route = 18.0 + 38.0 * (zoom ** 1.5)

    # 1. Ciel macabre / brume et route qui défile en perspective
    for y in range(h_px):
        sy = y + sec_y
        if sy < 0 or sy >= h_px:
            continue

        if y < horizon_y:
            t_ciel = y / max(1, horizon_y)
            col = melanger(FOND_ABIME, BORDEAUX, 0.22 + 0.25 * (1.0 - t_ciel))
            # Silhouettes d'arbres / poteaux défilant sur les côtés de l'horizon
            for k in range(-3, 4):
                arbre_x = cx + k * (largeur * 0.24) - math.sin(temps * 1.1) * 3.0
                if abs((x_center := arbre_x) - (largeur * 0.5)) > largeur * 0.14:
                    if abs(0 - 0) == 0:
                        pass
            col = melanger(col, BRUME_ROUTE, 0.18 * t_ciel)
            for x in range(largeur):
                sx = x + sec_x
                if 0 <= sx < largeur:
                    pixels[sy][x] = col
        else:
            # Perspective de la route : plus y est grand, plus on est proche de la voiture
            prof = (y - horizon_y) / max(1, h_px - horizon_y)
            demi_largeur_route = (largeur * 0.09) + (prof ** 1.25) * (largeur * 0.52)
            # Légère courbe / déport de la voie
            centre_route = cx + math.sin(temps * 1.3 + prof * 2.2) * (2.0 * (1.0 - prof))

            # Défilement des marquages au sol
            defile = (temps * vitesse_route * (0.35 + prof * 1.4)) % 12.0
            marque_active = (int((y + defile) // 4) % 3) == 0

            for x in range(largeur):
                sx = x + sec_x
                if not (0 <= sx < largeur):
                    continue

                dx = abs(x - centre_route)
                if dx > demi_largeur_route:
                    # Bas-côté sombre et menaçant
                    t_cote = min(1.0, (dx - demi_largeur_route) / max(1.0, largeur * 0.25))
                    c_cote = melanger(BORDEAUX, FOND_ABIME, 0.4 + 0.6 * t_cote)
                    pixels[sy][x] = c_cote
                else:
                    # Asphalte sombre avec reflets rouge sang / os
                    asphalte = melanger(FOND_ABIME, (28, 13, 18), 0.45 + 0.45 * prof)
                    if dx < demi_largeur_route * 0.06 and marque_active:
                        asphalte = melanger(asphalte, OS_CLAIR, 0.45 + 0.45 * prof)
                    elif abs(dx - demi_largeur_route * 0.92) < max(0.8, prof * 2.2):
                        asphalte = melanger(asphalte, ROUGE_PROFOND, 0.55)
                    pixels[sy][x] = asphalte

    # 2. Camion qui arrive en face dans la voie opposée
    if en_approche:
        # Position du camion : démarre loin à l'horizon, se rapproche et se déporte vers nous
        cam_y = horizon_y + (zoom ** 1.35) * (h_px * 0.46)
        cam_x = cx - (largeur * 0.04) * (1.0 - zoom * 0.65) + math.sin(temps * 2.5) * (0.8 * zoom)

        # Dimensions du camion (calandre, pare-brise, cabine, remorque sombre)
        cam_w = max(2.0, (1.5 + zoom * (largeur * 0.44)))
        cam_h = max(2.0, (1.2 + zoom * (h_px * 0.38)))

        left = int(cam_x - cam_w * 0.5)
        right = int(cam_x + cam_w * 0.5)
        top = int(cam_y - cam_h)
        bottom = int(cam_y)

        # Halo menaçant des phares qui grandit
        halo_rayon = max(3.0, cam_w * 0.95)
        for py in range(max(0, int(top - halo_rayon * 0.5)), min(h_px, int(bottom + halo_rayon * 0.4))):
            sy = py + sec_y
            if not (0 <= sy < h_px):
                continue
            for px in range(max(0, int(left - halo_rayon)), min(largeur, int(right + halo_rayon))):
                sx = px + sec_x
                if not (0 <= sx < largeur):
                    continue

                # Corps du camion
                if left <= px <= right and top <= py <= bottom:
                    rel_x = (px - left) / max(1.0, cam_w)
                    rel_y = (py - top) / max(1.0, cam_h)

                    # Partie haute = cabine / pare-brise sombre ; partie basse = calandre / pare-chocs
                    if rel_y < 0.45:
                        c_cam = melanger(CARROSSERIE_SOMBRE, BORDEAUX, 0.35 + 0.3 * rel_x)
                        # Reflet inquiétant sur le pare-brise du camion
                        if 0.18 < rel_x < 0.82 and 0.14 < rel_y < 0.38:
                            c_cam = melanger(c_cam, FOND_ABIME, 0.55)
                    else:
                        c_cam = melanger(CARROSSERIE_SOMBRE, ROUGE_PROFOND, 0.5)
                        # Barres de calandre
                        if int(rel_y * 12) % 2 == 0 and 0.15 < rel_x < 0.85:
                            c_cam = melanger(c_cam, OS_CLAIR, 0.25 * zoom)

                    # Contour rouge sang menaçant
                    if px in (left, right) or py in (top, bottom):
                        c_cam = melanger(c_cam, ROUGE_SANG, 0.65)

                    pixels[sy][sx] = c_cam

                # Deux phares puissants qui éblouissent à mesure que le camion approche
                for cote in (-0.34, 0.34):
                    ph_x = cam_x + cote * cam_w
                    ph_y = bottom - cam_h * 0.22
                    dist = math.hypot((px - ph_x) * 0.65, py - ph_y)
                    r_phare = max(1.1, cam_w * 0.14)
                    if dist <= r_phare * 2.8:
                        intens = max(0.0, 1.0 - dist / (r_phare * 2.8)) ** 1.6
                        # Léger vacillement électrique du camion
                        vac = 0.88 + 0.12 * math.sin(temps * 29.0 + cote)
                        intens = min(1.0, intens * vac * (0.35 + 0.85 * zoom))
                        c_ph = melanger(PHARE_HALO, PHARE_COEUR, intens ** 1.3)
                        pixels[sy][sx] = melanger(pixels[sy][sx], c_ph, intens * 0.92)

    # 3. Impact frontal / collision avec la voiture
    if not en_approche:
        t_imp = (prog - seuil_impact) / max(0.001, 1.0 - seuil_impact)
        # Flash aveuglant puis explosion rouge sang et os
        flash = max(0.0, 1.0 - t_imp * 2.2)
        sang_onde = max(0.0, 1.0 - abs(t_imp - 0.35) * 2.5)
        for y in range(h_px):
            for x in range(largeur):
                dx = (x - cx) / max(1.0, largeur * 0.5)
                dy = (y - h_px * 0.52) / max(1.0, h_px * 0.5)
                dist = math.sqrt(dx * dx + dy * dy)
                # Fissures / éclats rayonnants depuis le centre de l'impact
                angle = math.atan2(dy, dx)
                fissure = abs(math.sin(angle * 7.0 + dist * 4.0)) < (0.14 + 0.18 * t_imp)

                col = melanger(FOND_ABIME, ROUGE_SANG, max(0.0, (1.0 - dist * 0.85)) * (1.0 - t_imp * 0.6))
                if fissure and dist < 1.25:
                    col = melanger(col, OS_CLAIR, max(0.0, 1.0 - t_imp * 1.1) * 0.85)
                if flash > 0.01:
                    col = melanger(col, PHARE_COEUR, flash * max(0.0, 1.0 - dist * 0.55))
                if sang_onde > 0.01 and dist < 0.95:
                    col = melanger(col, ROUGE_SANG, sang_onde * 0.55)
                pixels[y][x] = col

    # 4. Cadre intérieur de la voiture (montants de pare-brise et tableau de bord sombre)
    ep_cote = max(2, int(largeur * 0.06))
    ep_haut = max(2, int(h_px * 0.07))
    ep_bas = max(3, int(h_px * 0.13))

    for y in range(h_px):
        for x in range(largeur):
            # Montants inclinés du pare-brise + bord inférieur du tableau de bord
            montant_g = x < ep_cote + max(0, int((h_px - y) * 0.08))
            montant_d = x >= largeur - ep_cote - max(0, int((h_px - y) * 0.08))
            bord_h = y < ep_haut
            tableau_bord = y >= h_px - ep_bas

            if montant_g or montant_d or bord_h or tableau_bord:
                c_voiture = melanger(FOND_ABIME, CARROSSERIE_SOMBRE, 0.75)
                # Voyant / reflet rouge sang discret sur le tableau de bord
                if tableau_bord and y == h_px - ep_bas and abs(x - cx) < largeur * 0.25:
                    c_voiture = melanger(c_voiture, ROUGE_SANG, 0.35)
                pixels[y][x] = c_voiture

    lignes = []
    for y in range(0, h_px - 1, 2):
        haut = pixels[y]
        bas = pixels[y + 1]
        lignes.append(
            "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur)) + RESET
        )
    return lignes


def jouer_face_a_face(duree: float = 5.0, fps: float = 18.0) -> None:
    """
    Joue la scène POV de collision frontale avec un camion pendant environ `duree` secondes.
    """
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 26

    largeur = min(84, max(44, cols - 2))
    hauteur_lignes_ansi = max(12, min(26, rows - 2))

    rng = random.Random(13)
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

            cadre = rendre_pov_face_a_face(
                temps, duree, largeur, hauteur_lignes_ansi, rng
            )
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
        jouer_face_a_face(duree=5.0, fps=18.0)