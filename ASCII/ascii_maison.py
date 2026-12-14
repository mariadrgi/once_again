"""
ascii_maison_bois_jour : animation ANSI demi-blocs "▀" (sans texte) :
vue de jour devant une grande maison en bois très haute et effrayante,
avec feuilles d'automne emportées par le vent.

Palette : abîme, rouge sang, bordeaux, os/cendres + feuilles d'automne.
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
BOIS_NOIR = (18, 8, 12)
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
    """Feuille d'automne emportée par le vent devant la haute maison en bois."""

    def __init__(
        self, largeur: int, h_px: int, rng: random.Random, initial: bool = False
    ) -> None:
        self.reset(largeur, h_px, rng, initial=initial)

    def reset(
        self, largeur: int, h_px: int, rng: random.Random, initial: bool = False
    ) -> None:
        if initial:
            self.x = rng.uniform(largeur * 0.05, largeur * 0.95)
            self.y = rng.uniform(h_px * 0.10, h_px * 0.92)
        else:
            self.x = rng.uniform(2.0, largeur * 0.28)
            self.y = rng.uniform(h_px * 0.14, h_px * 0.88)
        self.vx = rng.uniform(8.5, 19.5)
        self.vy = rng.uniform(-5.0, 4.0)
        self.phase = rng.uniform(0.0, math.tau)
        self.v_tournoi = rng.uniform(5.2, 11.8)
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
        self.x += (self.vx * rafale + 3.2 * math.cos(temps * 4.8 + self.phase)) * dt
        self.y += (
            self.vy
            + 6.8 * math.sin(temps * self.v_tournoi + self.phase)
            - 1.8 * rafale
        ) * dt

        if self.x > largeur - 2 or self.y < 2 or self.y > h_px - 2:
            self.reset(largeur, h_px, rng, initial=False)


def dessiner_fenetre(
    pixels: list[list[tuple[int, int, int]]],
    x0: int,
    y0: int,
    x1: int,
    y1: int,
    lueur_rouge: float = 0.25,
) -> None:
    """Dessine une fenêtre haute et inquiétante avec encadrement et croisillons."""
    largeur_px = len(pixels[0])
    hauteur_px = len(pixels)
    cx_f = (x0 + x1) * 0.5
    cy_f = (y0 + y1) * 0.5

    for y in range(max(1, y0), min(hauteur_px, y1 + 1)):
        for x in range(max(1, x0), min(largeur_px, x1 + 1)):
            est_bord = x in (x0, x1) or y in (y0, y1)
            est_croisillon = (
                abs(x - cx_f) < 0.75
                or abs(y - cy_f) < 0.75
                or abs(y - (y0 + (y1 - y0) * 0.35)) < 0.65
            )
            if est_bord or est_croisillon:
                c_fen = melanger(BOIS_NOIR, OS_SOMBRE, 0.32 if est_bord else 0.18)
            else:
                # Vitre sombre / profonde avec léger reflet rouge sang inquiétant
                c_fen = melanger(FOND_ABIME, ROUGE_SANG, lueur_rouge)
                if (x + y) % 5 == 0:
                    c_fen = melanger(c_fen, OS_SOMBRE, 0.15)
            pixels[y][x] = c_fen


def rendre_maison_bois_jour(
    temps: float,
    feuilles: list[FeuilleAutomne],
    largeur: int,
    hauteur_lignes_ansi: int,
) -> list[str]:
    """
    Rend une vue de jour devant une grande maison en bois très haute et effrayante :
    - ciel diurne dans les tons os / cendres claires
    - façade en bois haute, étroite et menaçante avec planches verticales,
      pignon pointu, multiples étages de fenêtres et porche/porte sombre
    - allée et sol d'automne avec feuilles sèches dans le vent
    """
    h_px = hauteur_lignes_ansi * 2
    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    sol_y = int(round(h_px * 0.80))
    cx = largeur * 0.5
    vent = 0.85 + 0.45 * math.sin(temps * 1.5)

    # Grande maison en bois très haute (monte presque jusqu'en haut du cadre)
    maison_w = max(18.0, min(largeur * 0.56, sol_y * 0.72))
    maison_x0 = int(round(cx - maison_w * 0.5))
    maison_x1 = int(round(cx + maison_w * 0.5))
    maison_base_y = sol_y + 1

    toit_pointe_y = max(1, int(round(h_px * 0.04)))
    corniche_y = max(toit_pointe_y + 4, int(round(h_px * 0.20)))

    # 1. Ciel de jour et sol d'automne
    for y in range(h_px):
        ny = y / max(1, h_px - 1)
        for x in range(largeur):
            nx = x / max(1, largeur - 1)

            if y < sol_y:
                # Jour : ciel lumineux os / cendres claires
                t_ciel = y / max(1, sol_y)
                ciel = melanger(OS_CLAIR, OS_DOUX, t_ciel * 0.65)
                nuage = 0.5 + 0.5 * math.sin(nx * 6.0 + temps * 0.12) * math.cos(y * 0.14)
                ciel = melanger(ciel, OS_SOMBRE, nuage * 0.22)
                col = ciel
            else:
                # Sol / cour devant la maison en plein jour
                prof = (y - sol_y) / max(1, h_px - sol_y)
                sol = melanger(OS_SOMBRE, melanger(BORDEAUX, FOND_ABIME, 0.55), 0.35 + 0.45 * prof)
                # Allée menant à l'entrée haute de la maison
                if abs(x - cx) < (maison_w * 0.18 + prof * maison_w * 0.16):
                    sol = melanger(sol, OS_DOUX, 0.30)
                motif_sol = math.sin(x * 0.72 + y * 1.1) * math.cos(x * 0.36 - y * 0.85)
                if motif_sol > 0.68:
                    sol = melanger(sol, FEUILLE_FONCEE, 0.65)
                col = sol

            pixels[y][x] = col

    # 2. Toit très pentu / pignon pointu de la maison haute
    for y in range(toit_pointe_y, min(h_px, corniche_y + 1)):
        t_toit = (y - toit_pointe_y) / max(1.0, corniche_y - toit_pointe_y)
        demi_w = (maison_w * 0.58) * (t_toit ** 0.92)
        for x in range(max(1, int(round(cx - demi_w)) - 1), min(largeur - 1, int(round(cx + demi_w)) + 2)):
            dx = x - cx
            if abs(dx) <= demi_w:
                c_toit = melanger(BOIS_NOIR, BORDEAUX, 0.35)
                # Tuiles / bardeaux horizontaux
                if y % 2 == 0:
                    c_toit = melanger(c_toit, OS_SOMBRE, 0.16)
                # Arête vive du toit éclairée de jour
                if abs(abs(dx) - demi_w) < 1.1:
                    c_toit = melanger(c_toit, OS_CLAIR, 0.40)
                pixels[y][x] = c_toit

    # 3. Façade en bois très haute avec planches verticales et liserés sombres/bordeaux
    for y in range(corniche_y, min(h_px, maison_base_y + 1)):
        for x in range(max(1, maison_x0), min(largeur - 1, maison_x1 + 1)):
            rel_x = (x - maison_x0) / max(1.0, maison_x1 - maison_x0)
            rel_y = (y - corniche_y) / max(1.0, maison_base_y - corniche_y)

            # Planches de bois verticales + légère irrégularité effrayante
            ondulation = math.sin(y * 0.18 + rel_x * 4.0) * 0.35
            planche_joint = (int(round(x + ondulation)) % 3) == 0

            c_bois = melanger(BORDEAUX, BOIS_NOIR, 0.58 + 0.22 * rel_y)
            if planche_joint:
                c_bois = melanger(FOND_ABIME, BOIS_NOIR, 0.85)
            elif rel_x < 0.08 or y == corniche_y:
                c_bois = melanger(c_bois, OS_SOMBRE, 0.28)
            elif rel_x > 0.92:
                c_bois = melanger(c_bois, FOND_ABIME, 0.35)

            # Séparations horizontales d'étages (maison à 3 niveaux)
            if y in (
                corniche_y + int((maison_base_y - corniche_y) * 0.33),
                corniche_y + int((maison_base_y - corniche_y) * 0.66),
            ):
                c_bois = melanger(BOIS_NOIR, OS_SOMBRE, 0.32)

            pixels[y][x] = c_bois

    # 4. Fenêtres sur 3 étages + haute porte d'entrée sombre
    h_facade = max(9, maison_base_y - corniche_y)
    fen_w = max(3, int(round(maison_w * 0.16)))
    fen_h = max(3, int(round(h_facade * 0.18)))

    gauche_fx0 = maison_x0 + max(2, int(round(maison_w * 0.16)))
    gauche_fx1 = gauche_fx0 + fen_w
    droite_fx1 = maison_x1 - max(2, int(round(maison_w * 0.16)))
    droite_fx0 = droite_fx1 - fen_w

    # Étage 1 (haut) et Étage 2 (milieu) : 2 fenêtres par étage
    for frac_y in (0.14, 0.44):
        fy0 = corniche_y + int(round(h_facade * frac_y))
        fy1 = fy0 + fen_h
        lueur = 0.22 + 0.08 * math.sin(temps * 2.4 + frac_y * 10.0)
        dessiner_fenetre(pixels, gauche_fx0, fy0, gauche_fx1, fy1, lueur)
        dessiner_fenetre(pixels, droite_fx0, fy0, droite_fx1, fy1, lueur)

    # Fenêtre étroite sous le pignon (3e niveau très haut)
    pignon_fy0 = max(toit_pointe_y + 2, corniche_y - max(3, int(round((corniche_y - toit_pointe_y) * 0.52))))
    pignon_fy1 = corniche_y - 1
    pignon_fw = max(2, fen_w - 1)
    dessiner_fenetre(
        pixels,
        int(round(cx - pignon_fw * 0.5)),
        pignon_fy0,
        int(round(cx + pignon_fw * 0.5)),
        pignon_fy1,
        0.30,
    )

    # Rez-de-chaussée : haute porte sombre au centre + deux fenêtres basses
    porte_w = max(4, int(round(maison_w * 0.20)))
    porte_h = max(4, int(round(h_facade * 0.26)))
    porte_x0 = int(round(cx - porte_w * 0.5))
    porte_x1 = porte_x0 + porte_w
    porte_y1 = maison_base_y
    porte_y0 = porte_y1 - porte_h

    bas_fy0 = corniche_y + int(round(h_facade * 0.72))
    bas_fy1 = bas_fy0 + fen_h
    dessiner_fenetre(pixels, gauche_fx0, bas_fy0, gauche_fx1, bas_fy1, 0.20)
    dessiner_fenetre(pixels, droite_fx0, bas_fy0, droite_fx1, bas_fy1, 0.20)

    for y in range(max(1, porte_y0), min(h_px, porte_y1 + 1)):
        for x in range(max(1, porte_x0), min(largeur - 1, porte_x1 + 1)):
            c_porte = melanger(FOND_ABIME, ROUGE_PROFOND, 0.35)
            if x in (porte_x0, porte_x1) or y == porte_y0:
                c_porte = melanger(BOIS_NOIR, OS_SOMBRE, 0.35)
            elif abs(x - cx) < 0.65:
                c_porte = BOIS_NOIR
            pixels[y][x] = c_porte

    # 5. Feuilles d'automne emportées par le vent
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


def jouer_maison_bois_jour(duree: float = 5.0, fps: float = 18.0) -> None:
    """
    Joue l'animation de jour devant une grande maison en bois très haute et effrayante
    avec des feuilles d'automne emportées par le vent.
    """
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 26

    largeur = min(84, max(44, cols - 2))
    hauteur_lignes_ansi = max(12, min(26, rows - 2))
    h_px = hauteur_lignes_ansi * 2

    rng = random.Random(91)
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

            cadre = rendre_maison_bois_jour(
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
        jouer_maison_bois_jour(duree=5.0, fps=18.0)