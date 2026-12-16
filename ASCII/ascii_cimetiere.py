""" ATTENTION : 100 % FAIT PAR IA """

"""
ascii_cimetiere_jour : animation ANSI demi-blocs "▀" (sans texte) :
entrée d'un cimetière en plein jour avec un beau portail noir, des tombes
visibles derrière le portail, une petite cabane à droite du portail et des
feuilles d'automne dans le vent.

Palette : abîme, rouge sang, bordeaux, os/cendres (scène de jour).
"""

import math
import os
import random
import sys
import time

# Palette macabre : abîme, rouge sang, bordeaux, os blanc cassé
FOND_ABIME = (10, 5, 7)
ROUGE_SANG = (220, 28, 42)
BORDEAUX = (105, 12, 20)
ROUGE_PROFOND = (80, 10, 16)
OS_CLAIR = (225, 215, 205)
OS_DOUX = (185, 172, 158)
OS_SOMBRE = (135, 118, 108)
FER_NOIR = (16, 8, 11)
FEUILLE_CLAIRE = (215, 118, 36)
FEUILLE_FONCEE = (120, 42, 22)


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


class FeuilleAutomne:
    """Feuille d'automne balayée par le vent devant le portail de jour."""

    def __init__(
        self, largeur: int, h_px: int, rng: random.Random, initial: bool = False
    ) -> None:
        self.reset(largeur, h_px, rng, initial=initial)

    def reset(
        self, largeur: int, h_px: int, rng: random.Random, initial: bool = False
    ) -> None:
        if initial:
            self.x = rng.uniform(largeur * 0.05, largeur * 0.95)
            self.y = rng.uniform(h_px * 0.12, h_px * 0.92)
        else:
            self.x = rng.uniform(2.0, largeur * 0.28)
            self.y = rng.uniform(h_px * 0.16, h_px * 0.86)
        self.vx = rng.uniform(8.0, 18.5)
        self.vy = rng.uniform(-4.5, 4.0)
        self.phase = rng.uniform(0.0, math.tau)
        self.v_tournoi = rng.uniform(5.0, 11.5)
        self.claire = rng.random() < 0.65

    def avancer(
        self,
        dt: float,
        temps: float,
        vent: float,
        largeur: int,
        h_px: int,
        rng: random.Random,
    ) -> None:
        rafale = vent * (0.75 + 0.45 * math.sin(temps * 2.2 + self.phase))
        self.x += (self.vx * rafale + 3.0 * math.cos(temps * 4.8 + self.phase)) * dt
        self.y += (
            self.vy
            + 6.5 * math.sin(temps * self.v_tournoi + self.phase)
            - 1.8 * rafale
        ) * dt

        if self.x > largeur - 2 or self.y < 2 or self.y > h_px - 2:
            self.reset(largeur, h_px, rng, initial=False)


def dessiner_tombe(
    pixels: list[list[tuple[int, int, int]]],
    cx: float,
    base_y: float,
    w: float,
    h: float,
    forme: str,
    profondeur: float,
) -> None:
    """
    Dessine une tombe explicite (croix latine, stèle arrondie ou à fronton)
    avec dalle au sol, relief diurne et gravures sombres.
    """
    largeur_px = len(pixels[0])
    hauteur_px = len(pixels)

    x0 = int(round(cx - w * 0.5))
    x1 = int(round(cx + w * 0.5))
    y_base = int(round(base_y))
    y_top = int(round(base_y - h))

    # Dalle / bordure au pied de la tombe
    dalle_h = max(1, int(round(h * 0.18)))
    for y in range(max(0, y_base - dalle_h), min(hauteur_px, y_base + 1)):
        for x in range(max(0, x0 - 1), min(largeur_px, x1 + 2)):
            est_bord = y in (y_base - dalle_h, y_base) or x in (x0 - 1, x1 + 1)
            c_dalle = melanger(OS_DOUX, OS_SOMBRE, 0.45 + 0.35 * profondeur)
            if est_bord:
                c_dalle = melanger(c_dalle, OS_CLAIR, 0.35)
            else:
                c_dalle = melanger(c_dalle, BORDEAUX, 0.25)
            pixels[y][x] = c_dalle

    # Corps de la stèle ou croix
    for y in range(max(0, y_top), min(hauteur_px, y_base - dalle_h + 1)):
        rel_y = (y - y_top) / max(1.0, (y_base - dalle_h) - y_top)
        for x in range(max(0, x0), min(largeur_px, x1 + 1)):
            rel_x = (x - cx) / max(0.5, w * 0.5)

            dans_forme = False
            if forme == "croix":
                montant = abs(rel_x) <= 0.34
                traverse = (0.18 <= rel_y <= 0.42) and (abs(rel_x) <= 0.95)
                dans_forme = montant or traverse
            elif forme == "ronde":
                if rel_y < 0.35:
                    ny_arc = (0.35 - rel_y) / 0.35
                    dans_forme = (rel_x * rel_x + ny_arc * ny_arc) <= 1.02
                else:
                    dans_forme = abs(rel_x) <= 1.0
            else:
                if rel_y < 0.22:
                    dans_forme = abs(rel_x) <= (rel_y / 0.22)
                else:
                    dans_forme = abs(rel_x) <= 1.0

            if dans_forme:
                if rel_x < -0.72:
                    c_pierre = melanger(OS_DOUX, OS_CLAIR, 0.45)
                elif rel_x > 0.72 or rel_y > 0.88:
                    c_pierre = melanger(OS_SOMBRE, BORDEAUX, 0.45)
                else:
                    c_pierre = melanger(OS_SOMBRE, OS_DOUX, 0.55)

                # Gravure sombre sur la pierre
                if forme != "croix" and 0.35 <= rel_y <= 0.78 and abs(rel_x) < 0.55:
                    ligne_grav = int((rel_y - 0.35) / 0.14)
                    if ligne_grav in (0, 2) and abs(rel_x) < 0.45 and int(x) % 2 == 0:
                        c_pierre = melanger(c_pierre, BORDEAUX, 0.65)
                    elif ligne_grav == 1 and abs(rel_x) < 0.30:
                        c_pierre = melanger(c_pierre, BORDEAUX, 0.65)

                c_pierre = melanger(c_pierre, FOND_ABIME, profondeur * 0.22)
                pixels[y][x] = c_pierre


def rendre_cimetiere_jour(
    temps: float,
    feuilles: list[FeuilleAutomne],
    largeur: int,
    hauteur_lignes_ansi: int,
) -> list[str]:
    """
    Rend l'entrée d'un cimetière en plein jour (avec la palette abîme / rouge sang /
    bordeaux / os-cendres) :
    - ciel de jour clair (tons os / cendres lumineuses) et arbres d'automne
    - tombes explicites derrière le portail (dans l'enclos du cimetière)
    - grand et beau portail noir travaillé (piliers, couronnement, barreaux, volutes)
    - petite cabane à droite du portail (toit en pente, murs, porte et fenêtre)
    - feuilles sèches dans le vent
    """
    h_px = hauteur_lignes_ansi * 2
    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    horizon_y = int(h_px * 0.44)
    sol_y = int(h_px * 0.62)
    vent = 0.85 + 0.45 * math.sin(temps * 1.5)

    # Portail positionné légèrement à gauche pour laisser la place à la cabane à droite
    portail_cx = largeur * 0.39
    portail_w = max(18.0, largeur * 0.38)
    portail_h = max(9.0, h_px * 0.33)
    portail_base_y = sol_y + 1
    portail_top_y = max(2.0, portail_base_y - portail_h)

    # 1. Ciel de jour, arbres en arrière-plan et sol
    for y in range(h_px):
        ny = y / max(1, h_px - 1)
        for x in range(largeur):
            nx = x / max(1, largeur - 1)

            if y < horizon_y:
                # Jour : ciel lumineux dans les tons os / cendres claires avec légère brume bordeaux
                t_ciel = y / max(1, horizon_y)
                ciel_jour = melanger(OS_CLAIR, OS_DOUX, t_ciel * 0.65)
                nuage = 0.5 + 0.5 * math.sin(nx * 6.5 + temps * 0.15) * math.cos(y * 0.12)
                ciel_jour = melanger(ciel_jour, OS_SOMBRE, nuage * 0.25)
                col = ciel_jour

                # Arbres d'automne derrière le cimetière
                for tx_ratio in (0.08, 0.22, 0.53, 0.66):
                    tx = largeur * tx_ratio
                    tronc_w = max(1.0, largeur * 0.02)
                    if abs(x - tx) <= tronc_w and y > horizon_y - int(h_px * 0.24):
                        col = melanger(col, BORDEAUX, 0.55)
                    if horizon_y - int(h_px * 0.28) < y < horizon_y - int(h_px * 0.06):
                        branche = math.sin(y * 0.5 + tx_ratio * 8.0) * (largeur * 0.05)
                        if abs((x - tx) - branche) < 1.0:
                            col = melanger(col, FEUILLE_FONCEE, 0.45)

            elif y < sol_y:
                # Intérieur du cimetière (derrière le portail) : allée et pelouse d'automne de jour
                prof_int = (y - horizon_y) / max(1, sol_y - horizon_y)
                col = melanger(OS_DOUX, OS_SOMBRE, 0.35 + 0.4 * prof_int)
                # Muret d'enceinte en pierre claire/cendrée de part et d'autre du portail
                if x < portail_cx - portail_w * 0.52 or x > portail_cx + portail_w * 0.52:
                    col = melanger(OS_SOMBRE, BORDEAUX, 0.28)
                    if y == horizon_y + 1:
                        col = OS_CLAIR

            else:
                # Sol de jour devant l'entrée du cimetière
                prof_sol = (y - sol_y) / max(1, h_px - sol_y)
                sol = melanger(OS_SOMBRE, melanger(BORDEAUX, FOND_ABIME, 0.55), 0.35 + 0.45 * prof_sol)

                # Chemin menant au portail
                if abs(x - portail_cx) < (largeur * 0.05 + prof_sol * largeur * 0.11):
                    sol = melanger(sol, OS_DOUX, 0.32)

                # Feuilles sèches posées au sol
                motif_sol = math.sin(x * 0.72 + y * 1.1) * math.cos(x * 0.36 - y * 0.85)
                if motif_sol > 0.68:
                    sol = melanger(sol, FEUILLE_FONCEE, 0.65)
                col = sol

            pixels[y][x] = col

    # 2. Tombes explicites DERRIÈRE le portail (visibles à travers la grille du portail)
    tombes_derriere = [
        # (cx, base_y, w, h, forme, profondeur)
        (portail_cx - portail_w * 0.34, sol_y - 1.5, max(3.5, portail_w * 0.15), max(4.5, portail_h * 0.46), "croix", 0.35),
        (portail_cx - portail_w * 0.12, sol_y - 2.5, max(3.5, portail_w * 0.14), max(4.0, portail_h * 0.40), "ronde", 0.55),
        (portail_cx + portail_w * 0.12, sol_y - 2.5, max(3.5, portail_w * 0.14), max(4.0, portail_h * 0.40), "croix", 0.55),
        (portail_cx + portail_w * 0.34, sol_y - 1.5, max(3.5, portail_w * 0.15), max(4.5, portail_h * 0.46), "fronton", 0.35),
        # Rangée un peu plus proche derrière le portail
        (portail_cx - portail_w * 0.24, sol_y + 0.5, max(4.0, portail_w * 0.16), max(4.5, portail_h * 0.44), "ronde", 0.20),
        (portail_cx + portail_w * 0.24, sol_y + 0.5, max(4.0, portail_w * 0.16), max(4.5, portail_h * 0.44), "croix", 0.20),
    ]
    for t_cx, t_by, t_w, t_h, t_forme, t_prof in tombes_derriere:
        dessiner_tombe(pixels, t_cx, t_by, t_w, t_h, t_forme, t_prof)

    # 3. Petite cabane à DROITE du portail
    cab_w = max(8.0, largeur * 0.20)
    cab_h_mur = max(5.0, h_px * 0.16)
    cab_h_toit = max(3.5, h_px * 0.11)
    cab_base_y = sol_y + 1.0
    cab_mur_top_y = cab_base_y - cab_h_mur
    cab_toit_top_y = cab_mur_top_y - cab_h_toit

    cab_x0 = int(round(portail_cx + portail_w * 0.56))
    cab_x1 = min(largeur - 2, int(round(cab_x0 + cab_w)))
    cab_cx = (cab_x0 + cab_x1) * 0.5

    for y in range(max(1, int(round(cab_toit_top_y))), min(h_px, int(round(cab_base_y)) + 1)):
        for x in range(max(0, cab_x0 - 1), min(largeur, cab_x1 + 2)):
            # Toit en pente triangulaire
            if y < cab_mur_top_y:
                t_toit = (y - cab_toit_top_y) / max(1.0, cab_mur_top_y - cab_toit_top_y)
                demi_toit = (cab_w * 0.58) * t_toit
                if abs(x - cab_cx) <= demi_toit:
                    c_toit = melanger(BORDEAUX, FER_NOIR, 0.55)
                    if abs(abs(x - cab_cx) - demi_toit) < 1.1:
                        c_toit = melanger(c_toit, OS_CLAIR, 0.35)
                    pixels[y][x] = c_toit
            else:
                # Murs de la petite cabane
                if cab_x0 <= x <= cab_x1:
                    c_mur = melanger(OS_DOUX, OS_SOMBRE, 0.5)
                    if x == cab_x0 or y == cab_mur_top_y:
                        c_mur = melanger(c_mur, OS_CLAIR, 0.35)
                    elif x == cab_x1:
                        c_mur = melanger(c_mur, BORDEAUX, 0.35)

                    # Petite porte sombre à gauche du mur de la cabane
                    porte_x0 = cab_x0 + max(1, int(round((cab_x1 - cab_x0) * 0.16)))
                    porte_x1 = porte_x0 + max(2, int(round((cab_x1 - cab_x0) * 0.26)))
                    porte_y0 = int(round(cab_base_y - cab_h_mur * 0.68))
                    if porte_x0 <= x <= porte_x1 and y >= porte_y0:
                        c_mur = melanger(FER_NOIR, BORDEAUX, 0.35)
                        if x == porte_x0 or y == porte_y0:
                            c_mur = melanger(c_mur, OS_SOMBRE, 0.3)

                    # Petite fenêtre à droite du mur de la cabane
                    fen_x0 = cab_x0 + max(3, int(round((cab_x1 - cab_x0) * 0.54)))
                    fen_x1 = fen_x0 + max(2, int(round((cab_x1 - cab_x0) * 0.26)))
                    fen_y0 = int(round(cab_mur_top_y + cab_h_mur * 0.24))
                    fen_y1 = fen_y0 + max(2, int(round(cab_h_mur * 0.32)))
                    if fen_x0 <= x <= fen_x1 and fen_y0 <= y <= fen_y1:
                        c_mur = melanger(FOND_ABIME, ROUGE_SANG, 0.22)
                        if x in (fen_x0, fen_x1) or y in (fen_y0, fen_y1):
                            c_mur = melanger(c_mur, OS_SOMBRE, 0.45)

                    pixels[y][x] = c_mur

    # 4. Grand et beau portail noir en fer forgé
    pilier_w = max(3, int(round(largeur * 0.042)))
    pilier_h = int(round(portail_h + 2))
    pilier_base_y = int(round(portail_base_y))
    pilier_top_y = max(2, pilier_base_y - pilier_h)

    pilier_g_cx = int(round(portail_cx - portail_w * 0.5))
    pilier_d_cx = int(round(portail_cx + portail_w * 0.5))

    grille_x0 = pilier_g_cx + pilier_w // 2 + 1
    grille_x1 = pilier_d_cx - pilier_w // 2 - 1
    grille_top_y = pilier_top_y + 2

    # Battants du portail : barreaux verticaux espacés pour laisser voir les tombes derrière,
    # traverses horizontales, arche/couronnement supérieur et pointes noires
    for y in range(max(1, grille_top_y - 2), min(h_px, pilier_base_y)):
        for x in range(max(0, grille_x0), min(largeur, grille_x1 + 1)):
            rel_x_portail = (x - portail_cx) / max(1.0, (grille_x1 - grille_x0) * 0.5)
            # Légère arche décorative en haut du portail
            arche_offset = int(round((1.0 - rel_x_portail * rel_x_portail) * 1.5))
            top_courant = grille_top_y - arche_offset

            if y < top_courant - 2:
                continue

            dx_g = x - grille_x0
            # Barreaux verticaux réguliers (tous les 2 px) + pilier central de jonction des deux battants
            est_milieu = abs(x - int(round(portail_cx))) <= 0
            est_barreau = (dx_g % 2 == 0) or est_milieu

            # Traverses horizontales décoratives (haut, milieu, bas)
            est_traverse = y in (
                top_courant + 1,
                (top_courant + pilier_base_y) // 2,
                pilier_base_y - 2,
            )

            # Pointes de fer noir au sommet des barreaux
            est_pointe = est_barreau and (top_courant - 2 <= y < top_courant)

            if est_pointe:
                pixels[y][x] = melanger(FER_NOIR, ROUGE_SANG, 0.35)
            elif est_barreau or est_traverse:
                c_fer = melanger(FER_NOIR, BORDEAUX, 0.22)
                if est_traverse and y == top_courant + 1:
                    c_fer = melanger(c_fer, OS_SOMBRE, 0.25)
                pixels[y][x] = c_fer

    # Deux grands piliers noirs couronnés de chapiteaux clairs/os
    for p_cx in (pilier_g_cx, pilier_d_cx):
        px0 = p_cx - pilier_w // 2
        px1 = p_cx + pilier_w // 2
        for y in range(pilier_top_y, min(h_px, pilier_base_y + 1)):
            for x in range(max(0, px0), min(largeur, px1 + 1)):
                c_pil = melanger(FER_NOIR, BORDEAUX, 0.28)
                if y == pilier_top_y:
                    c_pil = melanger(OS_DOUX, OS_CLAIR, 0.45)
                elif y == pilier_top_y + 1 or x == px0:
                    c_pil = melanger(c_pil, OS_SOMBRE, 0.30)
                pixels[y][x] = c_pil

    # 5. Feuilles d'automne sèches emportées par le vent
    for f in feuilles:
        ix = int(round(f.x))
        iy = int(round(f.y))
        if 0 <= ix < largeur and 0 <= iy < h_px:
            c_feuille = FEUILLE_CLAIRE if f.claire else FEUILLE_FONCEE
            pixels[iy][ix] = c_feuille
            dx_aile = 1 if math.cos(temps * 9.5 + f.phase) >= 0 else -1
            ax = ix + dx_aile
            if 0 <= ax < largeur:
                pixels[iy][ax] = melanger(c_feuille, BORDEAUX, 0.35)

    lignes = []
    for y in range(0, h_px - 1, 2):
        haut = pixels[y]
        bas = pixels[y + 1]
        lignes.append(
            "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur)) + RESET
        )
    return lignes


def jouer_cimetiere_jour(duree: float = 5.0, fps: float = 18.0) -> None:
    """
    Joue l'animation de l'entrée d'un cimetière en plein jour avec grand portail noir,
    tombes visibles derrière, petite cabane à droite et feuilles d'automne.
    """
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 26

    largeur = min(84, max(44, cols - 2))
    hauteur_lignes_ansi = max(12, min(26, rows - 2))
    h_px = hauteur_lignes_ansi * 2

    rng = random.Random(77)
    feuilles = [FeuilleAutomne(largeur, h_px, rng, initial=True) for _ in range(28)]

    cible_frame = 1.0 / max(1.0, fps)

    sys.stdout.write("\033[?25l")
    effacer_ecran()
    try:
        debut = time.perf_counter()
        dernier = debut
        while True:
            maintenant = time.perf_counter()
            temps = maintenant - debut
            if temps >= duree:
                break

            dt = min(0.1, max(0.005, maintenant - dernier))
            dernier = maintenant

            vent = 0.85 + 0.45 * math.sin(temps * 1.5)
            for f in feuilles:
                f.avancer(dt, temps, vent, largeur, h_px, rng)

            cadre = rendre_cimetiere_jour(
                temps, feuilles, largeur, hauteur_lignes_ansi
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
        jouer_cimetiere_jour(duree=5.0, fps=18.0)