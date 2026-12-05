"""
ascii_gameover : écran GAME OVER du moteur : crâne 3D allongé et effrayant
qui ricane (ouverture/fermeture de la mâchoire + lueur dans les orbites)
+ révélation de "TU AS PERDU".

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import math
import os
import random
import sys
import time

# Palette (R, V, B) : fond sombre, rouge sang, bordeaux/ombre, os blanc cassé
PALETTE_MORT = [
    (8, 3, 5),
    (225, 22, 36),
    (95, 8, 15),
    (225, 215, 205),
]

POLICE = {
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "S": [".###.", "#...#", "#....", ".###.", "....#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
}

FOND_TEXTE = PALETTE_MORT[0]
DEGRADE_TEXTE = [
    (245, 232, 222),  # reflet clair
    PALETTE_MORT[1],  # rouge sang
    PALETTE_MORT[2],  # bordeaux
    (70, 6, 12),      # rouge profond
]
COULEUR_BRUIT = (82, 12, 18)
SIGNES = "#@$%&*+!/"

VERSION_SIMPLE = """
  #####  #   #      ###    ###     ####   #####  ####   ####   #   #
    #    #   #     #   #  #        #   #  #      #   #  #   #  #   #
    #    #   #     #####   ###     ####   ####   ####   #   #  #   #
    #    #   #     #   #      #    #      #      #  #   #   #  #   #
    #     ###      #   #   ###     #      #####  #   #  ####    ###
"""

# Matières :
# 0 = os normal, 1 = orbites/nez/cavité (sombre), 2 = dents, 3 = lueur effrayante au fond des orbites
MATIERE_OS = 0
MATIERE_CAVITE = 1
MATIERE_DENT = 2
MATIERE_LUEUR = 3

# Parties :
# 0 = crâne / maxillaire supérieur (fixe), 1 = mandibule / mâchoire inférieure (articulée)
PARTIE_CRANE = 0
PARTIE_MACHOIRE = 1

# Pivot d'articulation de la mâchoire (condyle temporo-mandibulaire)
PIVOT_Y = 0.22
PIVOT_Z = -0.06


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


def teinter(couleur: tuple[int, int, int], facteur: float) -> tuple[int, int, int]:
    return tuple(max(0, min(255, int(c * facteur))) for c in couleur)


def effacer_ecran() -> None:
    """Efface l'écran et place le curseur en haut à gauche (ligne 1, colonne 1)."""
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


def generer_points_crane() -> list[tuple[float, float, float, float, float, float, int, int]]:
    """
    Génère un nuage de points 3D haute résolution d'un crâne plus long et plus effrayant :
      (x, y, z, nx, ny, nz, matiere, partie)
    """
    points = []

    # 1. Boîte crânienne allongée + face supérieure étirée (y de -1.32 à +0.38)
    n_lat = 128
    n_lon = 188
    for i in range(n_lat):
        v = (i + 0.5) / n_lat
        phi = v * math.pi  # 0 (sommet) -> pi (base)
        y = -1.32 * math.cos(phi)

        if y > 0.38:
            continue

        sin_phi = math.sin(phi)
        for j in range(n_lon):
            theta = (j / n_lon) * 2.0 * math.pi
            sx = math.sin(theta)
            sz = math.cos(theta)

            # Silhouette plus étroite et élancée pour accentuer la longueur du crâne
            rx = 0.78 * sin_phi
            rz = 1.04 * sin_phi
            rx *= 1.0 - 0.065 * max(0.0, y + 0.15)
            relief = 0.010 * math.sin(theta * 7.0 + phi * 3.0) * sin_phi
            rx += relief
            rz += relief * 0.7

            if sz < 0:
                rx *= 1.0 + 0.07 * (-sz)
                rz *= 1.08
            else:
                if -0.55 < y < 0.05:
                    rx *= 1.0 - 0.12 * abs(sx) * sz

            x = rx * sx
            z = rz * sz

            # Aplatissement de la face avant
            if z > 0.24:
                z = 0.24 + (z - 0.24) * 0.76

            # Arcades sourcilières saillantes et froncées (regard sévère / menaçant)
            if -0.26 < y < -0.05 and z > 0.40:
                arcade = math.exp(-((y + 0.15) ** 2) / 0.0045) * max(0.0, sz)
                z += 0.15 * arcade
                if abs(x) < 0.22:
                    y += 0.025 * arcade  # froncement central

            # Pommettes (os zygomatiques) saillantes et anguleuses
            if 0.02 < y < 0.32 and 0.20 < abs(x) < 0.72 and z > 0.08:
                pommette = (
                    math.exp(-((y - 0.16) ** 2) / 0.013)
                    * math.exp(-((abs(x) - 0.45) ** 2) / 0.028)
                )
                x += math.copysign(0.12 * pommette, x)
                z += 0.16 * pommette

            # Arcades zygomatiques
            if 0.06 < y < 0.24 and -0.35 < z < 0.20 and abs(x) > 0.50:
                x += math.copysign(0.07, x)

            matiere = MATIERE_OS

            # Orbites oculaires plus creuses, inclinées de façon menaçante
            if z > 0.32 and -0.10 < y < 0.24 and 0.11 < abs(x) < 0.50:
                dx = (abs(x) - 0.295) / 0.175
                dy = (y - 0.065) / 0.155
                # Inclinaison vers l'intérieur/bas pour un regard plus inquiétant
                dy += 0.18 * dx
                d_orbite = dx * dx + dy * dy
                if d_orbite < 1.0:
                    profondeur = (1.0 - d_orbite) ** 0.55
                    z -= 0.38 * profondeur
                    # Point rouge vif au fond de chaque orbite
                    if d_orbite < 0.085 and sz > 0.2:
                        matiere = MATIERE_LUEUR
                    else:
                        matiere = MATIERE_CAVITE
                elif d_orbite < 1.25:
                    z += 0.045 * (1.25 - d_orbite) / 0.25

            # Cavité nasale triangulaire plus marquée
            if z > 0.38 and 0.06 < y < 0.38 and abs(x) < 0.17:
                largeur_max = 0.035 + 0.135 * ((y - 0.06) / 0.32)
                if abs(x) < largeur_max:
                    z -= 0.34 * (1.0 - abs(x) / largeur_max)
                    matiere = MATIERE_CAVITE

            # Arête du nez
            if z > 0.42 and -0.10 < y < 0.09 and abs(x) < 0.085:
                z += 0.13 * (1.0 - abs(x) / 0.085)

            # Nuque
            if y > 0.12 and z < 0.0:
                facteur_nuque = max(0.35, 1.0 - (y - 0.12) * 1.35)
                x *= facteur_nuque
                z *= facteur_nuque

            nx, ny, nz = x, y * 0.85, z
            if matiere in (MATIERE_CAVITE, MATIERE_LUEUR):
                nx *= 0.25
                ny *= 0.25
                nz = -0.6

            norme = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
            points.append(
                (x, y, z, nx / norme, ny / norme, nz / norme, matiere, PARTIE_CRANE)
            )

    # 2. Maxillaire supérieur + canines/dents supérieures (fixes)
    for k in range(24):
        t = k / 23.0
        y = 0.34 + t * 0.24
        for j in range(68):
            ang = -0.82 * math.pi + (j / 67.0) * 1.64 * math.pi
            rx = 0.34 - 0.035 * t
            rz = 0.44 - 0.02 * t
            x = rx * math.sin(ang)
            z = 0.24 + rz * math.cos(ang)

            matiere = MATIERE_OS
            if y > 0.48 and z > 0.18:
                creux_dent = abs(math.sin(ang * 9.0))
                if creux_dent < 0.28:
                    matiere = MATIERE_CAVITE
                else:
                    matiere = MATIERE_DENT
                    # Canines légèrement plus longues pour un rictus plus cruel
                    if abs(abs(ang) - 0.48) < 0.09:
                        y += 0.035
                    z += 0.018

            nx, ny, nz = math.sin(ang), 0.15, math.cos(ang)
            norme = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
            points.append(
                (x, y, z, nx / norme, ny / norme, nz / norme, matiere, PARTIE_CRANE)
            )

    # 3. Mandibule allongée + menton pointu + dents inférieures (articulée)
    for k in range(38):
        t = k / 37.0
        y = 0.58 + t * 0.56  # mâchoire plus longue (descend jusqu'à y ≈ 1.14)
        for j in range(76):
            ang = -0.85 * math.pi + (j / 75.0) * 1.70 * math.pi
            rx = 0.41 * (1.0 - 0.44 * (t ** 1.25))
            rz = 0.45 * (1.0 - 0.24 * (t ** 1.15))
            x = rx * math.sin(ang)
            z = 0.20 + rz * math.cos(ang)

            # Menton plus proéminent et anguleux
            if t > 0.62 and abs(ang) < 0.50:
                menton = ((t - 0.62) / 0.38) * math.cos(ang * 2.2)
                z += 0.09 * menton
                x *= 1.0 - 0.12 * ((t - 0.62) / 0.38)

            matiere = MATIERE_OS
            if y < 0.67 and z > 0.18:
                creux_dent = abs(math.sin(ang * 9.0))
                if creux_dent < 0.28:
                    matiere = MATIERE_CAVITE
                else:
                    matiere = MATIERE_DENT
                    z += 0.014

            nx, ny, nz = math.sin(ang), 0.25 * t, math.cos(ang)
            norme = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
            points.append(
                (x, y, z, nx / norme, ny / norme, nz / norme, matiere, PARTIE_MACHOIRE)
            )

    # 4. Branches montantes allongées de la mandibule (articulées)
    for cote in (-1.0, 1.0):
        for k in range(28):
            t = k / 27.0
            y = 0.20 + t * 0.62
            for w in range(10):
                wt = (w / 9.0) - 0.5
                x = cote * (0.46 - 0.08 * t)
                z = -0.06 + wt * 0.16 + 0.08 * t
                nx, ny, nz = cote, 0.0, wt * 0.4
                norme = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
                points.append(
                    (x, y, z, nx / norme, ny / norme, nz / norme, MATIERE_OS, PARTIE_MACHOIRE)
                )

    return points


def couleur_pixel_3d(
    intensite: float,
    matiere: int,
    z_cam: float,
    lueur_yeux: float,
) -> tuple[int, int, int]:
    """Calcule la couleur RGB d'un point éclairé selon sa matière, sa profondeur et la lueur."""
    if matiere == MATIERE_LUEUR:
        intensite_yeux = max(0.25, min(1.0, lueur_yeux))
        return (
            min(255, int(255 * intensite_yeux)),
            min(255, int(28 * intensite_yeux)),
            min(255, int(24 * intensite_yeux)),
        )

    if matiere == MATIERE_CAVITE:
        val = max(0.0, intensite)
        return (
            int(10 + 42 * val),
            int(3 + 10 * val),
            int(6 + 14 * val),
        )

    if matiere == MATIERE_DENT:
        eclairage = 0.28 + 0.72 * max(0.0, intensite)
        return (
            min(255, int(238 * eclairage)),
            min(255, int(220 * eclairage)),
            min(255, int(192 * eclairage)),
        )

    if intensite < 0.20:
        t = max(0.0, intensite / 0.20)
        return (
            int(105 + 95 * t),
            int(10 + 20 * t),
            int(16 + 22 * t),
        )

    t = min(1.0, (intensite - 0.20) / 0.80)
    r = int(122 + (242 - 122) * t)
    g = int(84 + (224 - 84) * t)
    b = int(72 + (200 - 72) * t)

    prof = max(0.72, min(1.06, 1.0 + z_cam * 0.12))
    return (
        min(255, int(r * prof)),
        min(255, int(g * prof)),
        min(255, int(b * prof)),
    )


def rendre_frame_crane_ricanant(
    points: list[tuple[float, float, float, float, float, float, int, int]],
    ouverture_machoire: float,
    ricanement_x: float,
    hochement_tete: float,
    lueur_yeux: float,
    largeur: int,
    hauteur_pixels: int,
) -> list[str]:
    """
    Projette le crâne allongé et effrayant de face (sans rotation) en haute résolution,
    avec ouverture/fermeture de la mâchoire et ricanement.
    """
    fond = PALETTE_MORT[0]
    buffer_couleur = [[fond for _ in range(largeur)] for _ in range(hauteur_pixels)]
    z_buffer = [[-999.0 for _ in range(largeur)] for _ in range(hauteur_pixels)]

    cos_m = math.cos(ouverture_machoire)
    sin_m = math.sin(ouverture_machoire)

    cos_t = math.cos(hochement_tete)
    sin_t = math.sin(hochement_tete)

    # Éclairage dramatique légèrement latéral et supérieur
    lx, ly, lz = -0.55, -0.50, 0.67
    norm_l = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx, ly, lz = lx / norm_l, ly / norm_l, lz / norm_l

    cx = largeur / 2.0
    cy = hauteur_pixels / 2.0 + 0.5
    # Légèrement plus élancé en hauteur pour mettre en valeur la longueur du crâne
    echelle_y = hauteur_pixels * 0.42
    echelle_x = min(largeur * 0.43, echelle_y * 1.12)
    distance_cam = 3.5

    for x, y, z, nx, ny, nz, matiere, partie in points:
        px_3d, py_3d, pz_3d = x, y, z
        pnx, pny, pnz = nx, ny, nz

        if partie == PARTIE_MACHOIRE:
            dy = py_3d - PIVOT_Y
            dz = pz_3d - PIVOT_Z
            py_3d = PIVOT_Y + dy * cos_m - dz * sin_m
            pz_3d = PIVOT_Z + dy * sin_m + dz * cos_m

            decalage_x = ricanement_x * max(0.0, (py_3d - PIVOT_Y) / 0.90)
            px_3d += decalage_x

            ny_rot = pny * cos_m - pnz * sin_m
            nz_rot = pny * sin_m + pnz * cos_m
            pny, pnz = ny_rot, nz_rot

        y_tete = py_3d * cos_t - pz_3d * sin_t
        z_tete = py_3d * sin_t + pz_3d * cos_t
        ny_tete = pny * cos_t - pnz * sin_t
        nz_tete = pny * sin_t + pnz * cos_t

        facteur = distance_cam / (distance_cam - z_tete)
        px = int(cx + px_3d * echelle_x * facteur)
        py = int(cy + y_tete * echelle_y * facteur)

        if 1 <= px < largeur - 1 and 1 <= py < hauteur_pixels - 1:
            ps = max(0.0, pnx * lx + ny_tete * ly + nz_tete * lz)
            reflet_bas = max(0.0, ny_tete * 0.7 + nz_tete * 0.3) * 0.15
            intensite = ps + reflet_bas
            col = couleur_pixel_3d(intensite, matiere, z_tete, lueur_yeux)

            rayon = 2 if matiere == MATIERE_LUEUR else 1
            for dy_off in range(rayon + 1):
                for dx_off in range(rayon + 1):
                    xx = px + dx_off
                    yy = py + dy_off
                    if 0 <= xx < largeur and 0 <= yy < hauteur_pixels:
                        if z_tete > z_buffer[yy][xx]:
                            z_buffer[yy][xx] = z_tete
                            buffer_couleur[yy][xx] = col

    bordure = PALETTE_MORT[1]
    pixels_finaux = [row[:] for row in buffer_couleur]
    for y in range(1, hauteur_pixels - 1):
        for x in range(1, largeur - 1):
            if z_buffer[y][x] == -999.0:
                if (
                    z_buffer[y - 1][x] > -900.0
                    or z_buffer[y + 1][x] > -900.0
                    or z_buffer[y][x - 1] > -900.0
                    or z_buffer[y][x + 1] > -900.0
                ):
                    pixels_finaux[y][x] = bordure

    lignes = []
    for y in range(0, hauteur_pixels - 1, 2):
        haut = pixels_finaux[y]
        bas = pixels_finaux[y + 1]
        ligne = "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur))
        lignes.append(ligne + RESET)
    return lignes


def ligne_vide(largeur: int) -> list[bool]:
    return [False for _ in range(largeur)]


def grille_texte(largeur: int, compact: bool = False) -> list[list[bool]]:
    """
    Retourne la grille des cases pleines (True) de TU AS / PERDU, centrée.
    Si compact=True (petit terminal), écrit 'TU AS PERDU' sur une seule ligne.
    """
    res = [ligne_vide(largeur)]
    mots = ["TU AS PERDU"] if compact else ["TU AS", "PERDU"]
    echelle_h = 2 if compact else 3

    for mot in mots:
        for rang in range(7):
            motif = ""
            for i, ch in enumerate(mot):
                if i > 0:
                    motif += "."
                motif += ".." if ch == " " else POLICE[ch][rang]
            large = "".join(c * echelle_h for c in motif)
            marge = max(0, (largeur - len(large)) // 2)
            large = "." * marge + large
            ligne = [x < len(large) and large[x] == "#" for x in range(largeur)]
            res.append(ligne)
        res.append(ligne_vide(largeur))
    return res


def image_texte(
    grille: list[list[bool]],
    signes: list[list[str]],
    seuils: list[list[float]],
    progression: float,
    pulsation: float = 1.0,
) -> list[str]:
    """Construit une image de TU AS PERDU ; progression va de 0 (bruit) à 1 (révélé)."""
    res = []
    nb_couleurs = len(DEGRADE_TEXTE)
    for y in range(len(grille)):
        base_col = DEGRADE_TEXTE[min(y * nb_couleurs // len(grille), nb_couleurs - 1)]
        couleur = teinter(base_col, pulsation)
        ligne = bg(FOND_TEXTE)
        for x in range(len(grille[y])):
            plein = grille[y][x]
            if plein and seuils[y][x] <= progression:
                ligne += fg(couleur) + signes[y][x]
            elif plein or random.random() > progression + 0.35:
                ligne += fg(teinter(COULEUR_BRUIT, pulsation)) + random.choice(SIGNES)
            else:
                ligne += " "
        res.append(ligne + RESET)
    return res


def ricanement_params(temps: float) -> tuple[float, float, float, float]:
    """
    Calcule l'ouverture de la mâchoire, le rictus latéral, le hochement de tête
    et l'intensité de la lueur dans les orbites à l'instant `temps`.
    """
    onde = 0.5 + 0.5 * math.sin(temps * 5.6)
    saccade = max(0.0, math.sin(temps * 11.2)) ** 2
    facteur_ouverture = min(1.0, onde * 0.72 + saccade * 0.40)

    # Ouverture plus ample (~22°) pour un ricanement marqué
    ouverture = 0.03 + 0.35 * facteur_ouverture
    ricanement_x = 0.075 * math.sin(temps * 5.6 + 0.35)
    hochement_tete = -0.055 * facteur_ouverture + 0.018 * math.sin(temps * 2.8)
    lueur_yeux = 0.45 + 0.55 * facteur_ouverture
    return ouverture, ricanement_x, hochement_tete, lueur_yeux


def afficher_ricanement_et_texte(
    duree_totale: float = 4.5,
) -> None:
    """Adapte automatiquement la taille au terminal et anime le ricanement + texte."""
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 96, 48

    largeur = min(120, max(52, cols - 2))
    mode_compact = rows < 36
    grille = grille_texte(largeur, compact=mode_compact)
    nb_lignes_texte = len(grille)

    lignes_crane_max = max(12, min(34, rows - nb_lignes_texte - 1))
    hauteur_pixels = lignes_crane_max * 2

    points = generer_points_crane()

    signes = []
    seuils = []
    for y in range(len(grille)):
        ligne_signes = []
        ligne_seuils = []
        for x in range(len(grille[y])):
            ligne_signes.append(random.choice(SIGNES))
            ligne_seuils.append(random.random() * 0.78 + (y / len(grille)) * 0.22)
        signes.append(ligne_signes)
        seuils.append(ligne_seuils)

    fps_cible = 20.0
    delai_min = 1.0 / fps_cible

    sys.stdout.write("\033[?25l")
    effacer_ecran()

    debut = time.monotonic()
    try:
        while True:
            temps = time.monotonic() - debut
            if temps >= duree_totale:
                temps = duree_totale

            ouverture, ricanement_x, hochement_tete, lueur_yeux = ricanement_params(temps)

            progression_brute = min(1.0, temps / (duree_totale * 0.80))
            progression = progression_brute * progression_brute * (3.0 - 2.0 * progression_brute)

            pulsation = 0.93 + 0.09 * math.sin(temps * 3.5)

            lignes_crane = rendre_frame_crane_ricanant(
                points,
                ouverture_machoire=ouverture,
                ricanement_x=ricanement_x,
                hochement_tete=hochement_tete,
                lueur_yeux=lueur_yeux,
                largeur=largeur,
                hauteur_pixels=hauteur_pixels,
            )
            lignes_texte = image_texte(
                grille, signes, seuils, progression, pulsation=pulsation
            )

            sys.stdout.write("\033[H" + "\n".join(lignes_crane + lignes_texte))
            sys.stdout.flush()

            if temps >= duree_totale:
                break

            ecoule = time.monotonic() - (debut + temps)
            if ecoule < delai_min:
                time.sleep(delai_min - ecoule)

        sys.stdout.write("\n")
        sys.stdout.flush()
    finally:
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()


def ascii_dead() -> None:
    """Affiche l'écran de mort avec crâne ricanant ou la version simple sans ANSI."""
    if couleurs_disponibles():
        afficher_ricanement_et_texte(duree_totale=4.5)
    else:
        print(VERSION_SIMPLE)
        time.sleep(5.0)


if __name__ == "__main__":
    ascii_dead()