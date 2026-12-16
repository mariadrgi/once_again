""" ATTENTION : 100 % FAIT PAR IA """


"""
ascii_maison_bois_jour : animation ANSI demi-blocs "▀" (sans texte) :
vue de jour devant une grande maison en bois très haute, biscornue et effrayante,
entourée d'arbres inquiétants avec feuilles d'automne emportées par le vent.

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
            self.x = rng.uniform(largeur * 0.04, largeur * 0.96)
            self.y = rng.uniform(h_px * 0.08, h_px * 0.92)
        else:
            self.x = rng.uniform(1.0, largeur * 0.25)
            self.y = rng.uniform(h_px * 0.12, h_px * 0.88)
        self.vx = rng.uniform(9.0, 21.0)
        self.vy = rng.uniform(-5.5, 4.0)
        self.phase = rng.uniform(0.0, math.tau)
        self.v_tournoi = rng.uniform(5.4, 12.2)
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
        self.x += (self.vx * rafale + 3.4 * math.cos(temps * 4.8 + self.phase)) * dt
        self.y += (
            self.vy
            + 7.0 * math.sin(temps * self.v_tournoi + self.phase)
            - 1.9 * rafale
        ) * dt

        if self.x > largeur - 1 or self.y < 1 or self.y > h_px - 1:
            self.reset(largeur, h_px, rng, initial=False)


def decalage_facade(y: int, corniche_y: int, maison_base_y: int, temps: float) -> float:
    """Affaissement et dévers biscornu de la façade en bois selon la hauteur."""
    h = max(1.0, maison_base_y - corniche_y)
    t = max(0.0, min(1.2, (y - corniche_y) / h))
    # Le haut penche légèrement vers la droite et se tord comme une vieille charpente
    penchent = (0.55 - t) * 4.2
    affaissement = math.sin(t * math.pi * 1.35 + 0.4) * 1.5
    fremissement = 0.25 * math.sin(temps * 1.7 + y * 0.12) * (1.0 - t * 0.5)
    return penchent + affaissement + fremissement


def dessiner_fenetre_biscornue(
    pixels: list[list[tuple[int, int, int]]],
    cx_f: float,
    cy_f: float,
    demi_w: float,
    demi_h: float,
    inclinaison: float,
    lueur_rouge: float = 0.25,
) -> None:
    """Dessine une fenêtre de travers / légèrement bancale avec croisillons."""
    largeur_px = len(pixels[0])
    hauteur_px = len(pixels)

    x_min = max(1, int(math.floor(cx_f - demi_w - abs(inclinaison) * demi_h - 2)))
    x_max = min(largeur_px - 1, int(math.ceil(cx_f + demi_w + abs(inclinaison) * demi_h + 2)))
    y_min = max(1, int(math.floor(cy_f - demi_h - 2)))
    y_max = min(hauteur_px - 1, int(math.ceil(cy_f + demi_h + 2)))

    for y in range(y_min, y_max + 1):
        dy = y - cy_f
        # Légère courbure du cadre de bois
        courbe_x = inclinaison * dy + 0.18 * math.sin(dy * 0.9)
        for x in range(x_min, x_max + 1):
            dx = (x - cx_f) - courbe_x
            if abs(dx) <= demi_w + 0.45 and abs(dy) <= demi_h + 0.45:
                est_bord = abs(abs(dx) - demi_w) < 0.75 or abs(abs(dy) - demi_h) < 0.75
                est_croisillon = (
                    abs(dx) < 0.65
                    or abs(dy + demi_h * 0.22) < 0.60
                )
                if est_bord or est_croisillon:
                    c_fen = melanger(BOIS_NOIR, OS_SOMBRE, 0.34 if est_bord else 0.18)
                else:
                    c_fen = melanger(FOND_ABIME, ROUGE_SANG, lueur_rouge)
                    if (x * 3 + y * 5) % 7 == 0:
                        c_fen = melanger(c_fen, OS_SOMBRE, 0.16)
                pixels[y][x] = c_fen


def dessiner_arbre_horreur(
    pixels: list[list[tuple[int, int, int]]],
    base_x: float,
    base_y: int,
    hauteur: float,
    penchant_x: float,
    temps: float,
    sens: float = 1.0,
) -> None:
    """Dessine un arbre tordu et noueux d'horreur avec quelques feuilles d'automne accrochées."""
    largeur_px = len(pixels[0])
    hauteur_px = len(pixels)
    vent_arbre = math.sin(temps * 1.5 + base_x * 0.08) * 1.4

    # Tronc sinueux qui monte vers le ciel
    pas = max(1, int(hauteur))
    points_tronc: list[tuple[int, float, float]] = []
    for i in range(pas + 1):
        t = i / pas
        y = int(round(base_y - t * hauteur))
        if y < 1 or y >= hauteur_px:
            continue
        # Courbe biscornue en S
        x = (
            base_x
            + penchant_x * (t ** 1.3)
            + math.sin(t * math.pi * 2.1 + sens) * (2.6 * t)
            + vent_arbre * (t ** 1.6)
        )
        epaisseur = max(0.8, (1.0 - t * 0.78) * 2.1)
        points_tronc.append((y, x, epaisseur))

        x0 = max(1, int(math.floor(x - epaisseur)))
        x1 = min(largeur_px - 2, int(math.ceil(x + epaisseur)))
        for ix in range(x0, x1 + 1):
            dist = abs(ix - x)
            if dist <= epaisseur:
                c_tr = melanger(BOIS_NOIR, BORDEAUX, 0.25 if dist < epaisseur * 0.4 else 0.08)
                if dist > epaisseur * 0.75:
                    c_tr = melanger(c_tr, OS_SOMBRE, 0.22)
                pixels[y][ix] = c_tr

    # Branches tordues et effrayantes
    niveaux_branches = [0.42, 0.60, 0.76, 0.89]
    for idx, frac in enumerate(niveaux_branches):
        y_depart = base_y - frac * hauteur
        x_depart = (
            base_x
            + penchant_x * (frac ** 1.3)
            + math.sin(frac * math.pi * 2.1 + sens) * (2.6 * frac)
            + vent_arbre * (frac ** 1.6)
        )
        for dir_b in (-1.0, 1.0):
            if idx == 3 and dir_b * sens < 0:
                continue
            longueur_b = hauteur * (0.24 - idx * 0.03) * (1.15 if dir_b * sens > 0 else 0.85)
            angle_b = dir_b * (0.52 + 0.14 * ((idx + (1 if dir_b > 0 else 0)) % 3))
            longueur_b = max(3.0, longueur_b)
            etapes = max(4, int(longueur_b * 1.4))

            for s in range(1, etapes + 1):
                u = s / etapes
                # Branche qui plonge un peu puis se relève en griffe
                courbe_b = math.sin(u * math.pi) * 1.2 - (u ** 1.6) * 2.2
                bx = x_depart + math.sin(angle_b) * longueur_b * u + vent_arbre * (u ** 1.4) * 0.7
                by = y_depart - math.cos(angle_b) * longueur_b * u + courbe_b

                ix = int(round(bx))
                iy = int(round(by))
                if 1 <= ix < largeur_px - 1 and 1 <= iy < hauteur_px:
                    c_br = melanger(BOIS_NOIR, OS_SOMBRE, 0.14 if u > 0.6 else 0.06)
                    pixels[iy][ix] = c_br
                    # Touffe de feuilles d'automne clairsemée au bout de certaines branches
                    if u > 0.72 and (idx + int(dir_b)) % 2 == 0:
                        for ox, oy in ((0, 0), (1, 0), (0, -1)):
                            fx, fy = ix + ox, iy + oy
                            if 1 <= fx < largeur_px - 1 and 1 <= fy < hauteur_px:
                                if (fx + fy + idx) % 3 != 0:
                                    c_f = FEUILLE_CLAIRE if (fx + fy) % 2 == 0 else FEUILLE_FONCEE
                                    pixels[fy][fx] = melanger(c_f, BORDEAUX, 0.25)


def rendre_maison_bois_jour(
    temps: float,
    feuilles: list[FeuilleAutomne],
    largeur: int,
    hauteur_lignes_ansi: int,
) -> list[str]:
    """
    Rend une vue de jour devant une grande maison en bois très haute, biscornue
    et effrayante, entourée d'arbres et de feuilles d'automne emportées par le vent.
    """
    h_px = hauteur_lignes_ansi * 2
    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    sol_y = int(round(h_px * 0.80))
    cx = largeur * 0.5
    vent = 0.85 + 0.45 * math.sin(temps * 1.5)

    # Grande maison en bois très haute et légèrement excentrée / biscornue
    maison_w = max(18.0, min(largeur * 0.50, sol_y * 0.66))
    maison_base_y = sol_y + 1

    toit_pointe_y = max(1, int(round(h_px * 0.03)))
    corniche_y = max(toit_pointe_y + 5, int(round(h_px * 0.21)))

    # 1. Ciel de jour et sol d'automne
    for y in range(h_px):
        ny = y / max(1, h_px - 1)
        for x in range(largeur):
            nx = x / max(1, largeur - 1)

            if y < sol_y:
                t_ciel = y / max(1, sol_y)
                ciel = melanger(OS_CLAIR, OS_DOUX, t_ciel * 0.65)
                nuage = 0.5 + 0.5 * math.sin(nx * 6.0 + temps * 0.12) * math.cos(y * 0.14)
                ciel = melanger(ciel, OS_SOMBRE, nuage * 0.22)
                col = ciel
            else:
                prof = (y - sol_y) / max(1, h_px - sol_y)
                sol = melanger(
                    OS_SOMBRE,
                    melanger(BORDEAUX, FOND_ABIME, 0.55),
                    0.35 + 0.45 * prof,
                )
                # Allée tortueuse menant à l'entrée haute
                centre_allee = cx + math.sin(prof * math.pi * 1.4) * (maison_w * 0.08)
                if abs(x - centre_allee) < (maison_w * 0.17 + prof * maison_w * 0.16):
                    sol = melanger(sol, OS_DOUX, 0.28)
                motif_sol = math.sin(x * 0.72 + y * 1.1) * math.cos(x * 0.36 - y * 0.85)
                if motif_sol > 0.68:
                    sol = melanger(sol, FEUILLE_FONCEE, 0.65)
                col = sol

            pixels[y][x] = col

    # 2. Arbres d'arrière-plan / flancs de la maison (avant la façade ou autour)
    dessiner_arbre_horreur(
        pixels,
        base_x=max(3.0, cx - maison_w * 0.76),
        base_y=sol_y + 1,
        hauteur=h_px * 0.68,
        penchant_x=3.5,
        temps=temps,
        sens=-1.0,
    )
    dessiner_arbre_horreur(
        pixels,
        base_x=min(largeur - 4.0, cx + maison_w * 0.78),
        base_y=sol_y + 1,
        hauteur=h_px * 0.72,
        penchant_x=-3.2,
        temps=temps,
        sens=1.0,
    )
    if largeur >= 56:
        dessiner_arbre_horreur(
            pixels,
            base_x=max(2.0, cx - maison_w * 1.05),
            base_y=sol_y + 2,
            hauteur=h_px * 0.54,
            penchant_x=2.2,
            temps=temps,
            sens=-1.0,
        )
        dessiner_arbre_horreur(
            pixels,
            base_x=min(largeur - 3.0, cx + maison_w * 1.06),
            base_y=sol_y + 2,
            hauteur=h_px * 0.56,
            penchant_x=-2.5,
            temps=temps,
            sens=1.0,
        )

    # 3. Cheminée haute et bancale sur le toit
    chem_cx = cx + maison_w * 0.24
    chem_bas_y = corniche_y + 2
    chem_haut_y = max(1, toit_pointe_y - 1)
    for y in range(chem_haut_y, min(h_px, chem_bas_y + 1)):
        t_ch = (y - chem_haut_y) / max(1.0, chem_bas_y - chem_haut_y)
        pench_ch = (0.5 - t_ch) * 2.2
        demi_ch = max(1.2, maison_w * 0.065)
        for x in range(max(1, int(chem_cx + pench_ch - demi_ch - 1)), min(largeur - 1, int(chem_cx + pench_ch + demi_ch + 2))):
            if abs(x - (chem_cx + pench_ch)) <= demi_ch:
                c_ch = melanger(BOIS_NOIR, OS_SOMBRE, 0.25 if y == chem_haut_y else 0.12)
                if y % 2 == 0:
                    c_ch = melanger(c_ch, BORDEAUX, 0.25)
                pixels[y][x] = c_ch

    # 4. Toit très pentu, pointu et légèrement affaissé / biscornu
    for y in range(toit_pointe_y, min(h_px, corniche_y + 1)):
        t_toit = (y - toit_pointe_y) / max(1.0, corniche_y - toit_pointe_y)
        # Pointe légèrement décalée et creux au milieu du toit
        creux_toit = math.sin(t_toit * math.pi) * 1.4
        cx_toit = cx + 1.8 * (1.0 - t_toit) + 0.2 * math.sin(temps * 1.6 + y * 0.2)
        demi_w = (maison_w * 0.58) * (t_toit ** 0.90) + creux_toit * 0.35
        for x in range(
            max(1, int(round(cx_toit - demi_w)) - 1),
            min(largeur - 1, int(round(cx_toit + demi_w)) + 2),
        ):
            dx = x - cx_toit
            vague_y = y + (abs(dx) / max(1.0, demi_w)) * 1.1 - creux_toit * 0.4
            if abs(dx) <= demi_w:
                c_toit = melanger(BOIS_NOIR, BORDEAUX, 0.35)
                if int(round(vague_y)) % 2 == 0:
                    c_toit = melanger(c_toit, OS_SOMBRE, 0.16)
                if abs(abs(dx) - demi_w) < 1.15:
                    c_toit = melanger(c_toit, OS_CLAIR, 0.40)
                pixels[y][x] = c_toit

    # 5. Façade en bois très haute et biscornue avec planches irrégulières
    etage_1_y = corniche_y + int((maison_base_y - corniche_y) * 0.33)
    etage_2_y = corniche_y + int((maison_base_y - corniche_y) * 0.66)

    for y in range(corniche_y, min(h_px, maison_base_y + 1)):
        dec = decalage_facade(y, corniche_y, maison_base_y, temps)
        # Rétrécissement subtil vers le haut ou évasement inquiétant
        elarg = math.sin(((y - corniche_y) / max(1.0, maison_base_y - corniche_y)) * math.pi) * 1.3
        x0 = int(round(cx - maison_w * 0.5 + dec - elarg))
        x1 = int(round(cx + maison_w * 0.5 + dec + elarg))

        for x in range(max(1, x0), min(largeur - 1, x1 + 1)):
            rel_x = (x - x0) / max(1.0, x1 - x0)
            rel_y = (y - corniche_y) / max(1.0, maison_base_y - corniche_y)

            ondulation = math.sin(y * 0.22 + rel_x * 5.0) * 0.55 + math.cos(rel_x * 9.0) * 0.25
            planche_joint = (int(round(x + ondulation)) % 3) == 0

            c_bois = melanger(BORDEAUX, BOIS_NOIR, 0.58 + 0.22 * rel_y)
            if planche_joint:
                c_bois = melanger(FOND_ABIME, BOIS_NOIR, 0.85)
            elif rel_x < 0.08 or y == corniche_y:
                c_bois = melanger(c_bois, OS_SOMBRE, 0.28)
            elif rel_x > 0.92:
                c_bois = melanger(c_bois, FOND_ABIME, 0.35)

            # Linteaux / séparations d'étages légèrement affaissés
            aff_etage = int(round(math.sin(rel_x * math.pi) * 1.2))
            if y in (etage_1_y + aff_etage, etage_2_y + aff_etage):
                c_bois = melanger(BOIS_NOIR, OS_SOMBRE, 0.34)

            pixels[y][x] = c_bois

    # 6. Fenêtres biscornues sur 3 étages + haute porte sombre de travers
    h_facade = max(9, maison_base_y - corniche_y)
    demi_fw = max(1.5, maison_w * 0.085)
    demi_fh = max(1.5, h_facade * 0.092)

    for idx_et, frac_y in enumerate((0.14, 0.44)):
        cy_et = corniche_y + h_facade * frac_y
        dec_et = decalage_facade(int(round(cy_et)), corniche_y, maison_base_y, temps)
        lueur = 0.22 + 0.08 * math.sin(temps * 2.4 + frac_y * 10.0)

        # Fenêtre gauche (légèrement inclinée dans un sens)
        dessiner_fenetre_biscornue(
            pixels,
            cx_f=cx - maison_w * 0.25 + dec_et - 0.5,
            cy_f=cy_et + (0.6 if idx_et == 0 else -0.5),
            demi_w=demi_fw,
            demi_h=demi_fh,
            inclinaison=0.14 if idx_et == 0 else -0.11,
            lueur_rouge=lueur,
        )
        # Fenêtre droite (inclinée en sens inverse pour accentuer l'effet biscornu)
        dessiner_fenetre_biscornue(
            pixels,
            cx_f=cx + maison_w * 0.25 + dec_et + 0.6,
            cy_f=cy_et - (0.5 if idx_et == 0 else 0.7),
            demi_w=demi_fw * 0.95,
            demi_h=demi_fh * 1.04,
            inclinaison=-0.16 if idx_et == 0 else 0.13,
            lueur_rouge=lueur,
        )

    # Fenêtre étroite sous le pignon (3e niveau très haut)
    pignon_cy = (toit_pointe_y + corniche_y) * 0.5 + 1.0
    dessiner_fenetre_biscornue(
        pixels,
        cx_f=cx + 1.1,
        cy_f=pignon_cy,
        demi_w=max(1.1, demi_fw * 0.72),
        demi_h=max(1.3, (corniche_y - toit_pointe_y) * 0.22),
        inclinaison=0.12,
        lueur_rouge=0.30,
    )

    # Rez-de-chaussée : deux fenêtres basses + haute porte sombre bancale
    cy_bas = corniche_y + h_facade * 0.75
    dec_bas = decalage_facade(int(round(cy_bas)), corniche_y, maison_base_y, temps)
    dessiner_fenetre_biscornue(
        pixels,
        cx_f=cx - maison_w * 0.27 + dec_bas,
        cy_f=cy_bas + 0.4,
        demi_w=demi_fw * 0.92,
        demi_h=demi_fh * 0.92,
        inclinaison=-0.09,
        lueur_rouge=0.20,
    )
    dessiner_fenetre_biscornue(
        pixels,
        cx_f=cx + maison_w * 0.27 + dec_bas,
        cy_f=cy_bas - 0.4,
        demi_w=demi_fw * 0.92,
        demi_h=demi_fh * 0.92,
        inclinaison=0.10,
        lueur_rouge=0.20,
    )

    porte_w = max(4, int(round(maison_w * 0.19)))
    porte_h = max(4, int(round(h_facade * 0.26)))
    dec_porte = decalage_facade(maison_base_y, corniche_y, maison_base_y, temps)
    porte_cx = cx + dec_porte
    porte_y1 = maison_base_y
    porte_y0 = porte_y1 - porte_h

    for y in range(max(1, porte_y0), min(h_px, porte_y1 + 1)):
        rel_p = (y - porte_y0) / max(1.0, porte_y1 - porte_y0)
        pench_p = (0.5 - rel_p) * 1.4
        px0 = int(round(porte_cx + pench_p - porte_w * 0.5))
        px1 = int(round(porte_cx + pench_p + porte_w * 0.5))
        for x in range(max(1, px0), min(largeur - 1, px1 + 1)):
            c_porte = melanger(FOND_ABIME, ROUGE_PROFOND, 0.35)
            if x in (px0, px1) or y == porte_y0:
                c_porte = melanger(BOIS_NOIR, OS_SOMBRE, 0.35)
            elif abs(x - (porte_cx + pench_p)) < 0.65:
                c_porte = BOIS_NOIR
            pixels[y][x] = c_porte

    # 7. Feuilles d'automne emportées par le vent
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
    Joue l'animation de jour devant une grande maison en bois très haute, biscornue
    et effrayante entourée d'arbres, avec feuilles d'automne emportées par le vent.
    """
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 26

    largeur = min(84, max(44, cols - 2))
    hauteur_lignes_ansi = max(12, min(26, rows - 2))
    h_px = hauteur_lignes_ansi * 2

    rng = random.Random(91)
    feuilles = [FeuilleAutomne(largeur, h_px, rng, initial=True) for _ in range(30)]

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