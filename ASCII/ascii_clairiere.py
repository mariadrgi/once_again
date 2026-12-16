"""
ascii_clairiere_foret_sombre : animation ANSI demi-blocs "▀" (sans texte) :
point de vue d'une personne entrant dans une clairière au milieu d'une forêt sombre,
avec un grand arbre ancien au centre, des arbres inquiétants et des feuilles/particules
emportées par le vent.

Palette : vert sombre, forêt profonde, mousse, écorce sombre + accents d'automne/brume.
"""

import math
import os
import random
import sys
import time

# Palette vert sombre & forêt inquiétante
VERT_ABIME = (6, 15, 10)
VERT_FORET_NOIR = (11, 28, 17)
VERT_SOMBRE = (18, 46, 26)
VERT_MOUSSE_FONCE = (28, 68, 36)
VERT_MOUSSE = (44, 96, 48)
VERT_BRUME = (62, 112, 78)
ECORCE_SOMBRE = (16, 19, 14)
ECORCE_MOUSSE = (24, 42, 26)
FEUILLE_SOMBRE = (92, 58, 22)
FEUILLE_MOUSSE = (68, 115, 42)
LUEUR_FAIBLE = (118, 156, 98)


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


class FeuilleClairiere:
    """Feuille ou débris végétal emporté par le vent dans la clairière."""

    def __init__(
        self, largeur: int, h_px: int, rng: random.Random, initial: bool = False
    ) -> None:
        self.reset(largeur, h_px, rng, initial=initial)

    def reset(
        self, largeur: int, h_px: int, rng: random.Random, initial: bool = False
    ) -> None:
        if initial:
            self.x = rng.uniform(largeur * 0.03, largeur * 0.97)
            self.y = rng.uniform(h_px * 0.08, h_px * 0.92)
        else:
            self.x = rng.uniform(1.0, largeur * 0.22)
            self.y = rng.uniform(h_px * 0.14, h_px * 0.88)
        self.vx = rng.uniform(8.5, 19.5)
        self.vy = rng.uniform(-4.5, 4.5)
        self.phase = rng.uniform(0.0, math.tau)
        self.v_tournoi = rng.uniform(5.0, 11.8)
        self.mousse = rng.random() < 0.58

    def avancer(
        self,
        dt: float,
        temps: float,
        vent: float,
        largeur: int,
        h_px: int,
        rng: random.Random,
    ) -> None:
        rafale = vent * (0.75 + 0.45 * math.sin(temps * 2.1 + self.phase))
        self.x += (self.vx * rafale + 3.2 * math.cos(temps * 4.5 + self.phase)) * dt
        self.y += (
            self.vy
            + 6.4 * math.sin(temps * self.v_tournoi + self.phase)
            - 1.6 * rafale
        ) * dt

        if self.x > largeur - 1 or self.y < 1 or self.y > h_px - 1:
            self.reset(largeur, h_px, rng, initial=False)


def dessiner_arbre_lisiere(
    pixels: list[list[tuple[int, int, int]]],
    base_x: float,
    base_y: int,
    hauteur: float,
    epaisseur_base: float,
    penchant_x: float,
    temps: float,
    profondeur: float = 0.5,
    sens: float = 1.0,
) -> None:
    """Dessine un arbre sombre et noueux de la lisière de la clairière."""
    largeur_px = len(pixels[0])
    hauteur_px = len(pixels)
    balancement = math.sin(temps * 1.4 + base_x * 0.09) * (0.8 + 0.8 * profondeur)

    pas = max(1, int(hauteur))
    for i in range(pas + 1):
        t = i / pas
        y = int(round(base_y - t * hauteur))
        if y < 1 or y >= hauteur_px:
            continue

        x = (
            base_x
            + penchant_x * (t ** 1.35)
            + math.sin(t * math.pi * 2.0 + sens) * (1.8 * t)
            + balancement * (t ** 1.6)
        )
        ep = max(0.7, epaisseur_base * (1.0 - t * 0.82))

        x0 = max(1, int(math.floor(x - ep)))
        x1 = min(largeur_px - 2, int(math.ceil(x + ep)))
        for ix in range(x0, x1 + 1):
            dist = abs(ix - x)
            if dist <= ep:
                c_tr = melanger(ECORCE_SOMBRE, VERT_SOMBRE, 0.25 + 0.25 * profondeur)
                if dist > ep * 0.72:
                    c_tr = melanger(c_tr, VERT_MOUSSE, 0.32)
                # Brume légère en bas du tronc
                brume_bas = max(0.0, 1.0 - t * 3.2) * (0.25 + 0.25 * profondeur)
                pixels[y][ix] = melanger(c_tr, VERT_BRUME, brume_bas)

    # Ramures tordues
    niveaux = (0.38, 0.58, 0.76, 0.90)
    for idx, frac in enumerate(niveaux):
        y_dep = base_y - frac * hauteur
        x_dep = (
            base_x
            + penchant_x * (frac ** 1.35)
            + math.sin(frac * math.pi * 2.0 + sens) * (1.8 * frac)
            + balancement * (frac ** 1.6)
        )
        for dir_b in (-1.0, 1.0):
            if idx == 3 and dir_b * sens < 0:
                continue
            long_b = max(2.5, hauteur * (0.22 - idx * 0.025))
            angle_b = dir_b * (0.48 + 0.13 * ((idx + (1 if dir_b > 0 else 0)) % 3))
            etapes = max(3, int(long_b * 1.3))
            for s in range(1, etapes + 1):
                u = s / etapes
                courbe = math.sin(u * math.pi) * 0.9 - (u ** 1.5) * 1.8
                bx = x_dep + math.sin(angle_b) * long_b * u + balancement * (u ** 1.4) * 0.6
                by = y_dep - math.cos(angle_b) * long_b * u + courbe
                ix, iy = int(round(bx)), int(round(by))
                if 1 <= ix < largeur_px - 1 and 1 <= iy < hauteur_px:
                    c_br = melanger(VERT_FORET_NOIR, VERT_MOUSSE_FONCE, 0.35 if u > 0.5 else 0.15)
                    pixels[iy][ix] = c_br


def dessiner_grand_arbre_central(
    pixels: list[list[tuple[int, int, int]]],
    cx: float,
    sol_y: int,
    h_px: int,
    temps: float,
    avance_pas: float,
) -> None:
    """
    Dessine le grand arbre ancien au centre de la clairière, vu depuis
    l'entrée de la clairière (effet de profondeur et légère approche).
    """
    largeur_px = len(pixels[0])
    # Légère approche respirante comme quelqu'un qui avance prudemment dans la clairière
    zoom = 1.0 + 0.04 * math.sin(avance_pas * 0.8)
    hauteur_arbre = h_px * 0.77 * zoom
    sommet_y = max(1, int(round(sol_y - hauteur_arbre)))
    base_y = min(h_px - 1, sol_y + 1)

    demi_tronc_base = max(3.6, largeur_px * 0.068 * zoom)
    balancement_cime = math.sin(temps * 1.15) * 1.6

    # 1. Tronc massif et racines noueuses ancrées dans le sol
    for y in range(sommet_y, base_y + 1):
        t = (y - sommet_y) / max(1.0, base_y - sommet_y)  # 0 en haut -> 1 au sol
        # Évasement marqué des racines près du sol
        racines = (max(0.0, t - 0.68) / 0.32) ** 2.2 * (demi_tronc_base * 1.15)
        torsion = math.sin(t * math.pi * 1.7) * 1.4 + balancement_cime * (t ** 1.4)
        cx_tronc = cx + torsion
        demi_w = max(1.4, demi_tronc_base * (0.34 + 0.66 * (t ** 0.85))) + racines

        x_min = max(1, int(math.floor(cx_tronc - demi_w - 1)))
        x_max = min(largeur_px - 2, int(math.ceil(cx_tronc + demi_w + 1)))

        for x in range(x_min, x_max + 1):
            dx = x - cx_tronc
            # Ondulation des racines au ras du sol
            ond_rac = 0.0
            if t > 0.78:
                ond_rac = math.sin(dx * 1.35 + t * 5.0) * ((t - 0.78) / 0.22) * 1.35

            if abs(dx) <= demi_w + ond_rac:
                norm_x = dx / max(1.0, demi_w)
                # Rainures verticales d'écorce sombre
                sillon = math.sin(dx * 2.1 + math.sin(y * 0.25) * 1.5)
                if sillon > 0.55:
                    c_ec = melanger(VERT_ABIME, VERT_SOMBRE, 0.45)
                elif norm_x < -0.35:
                    c_ec = melanger(ECORCE_MOUSSE, VERT_MOUSSE, 0.38)
                elif norm_x > 0.35:
                    c_ec = melanger(ECORCE_SOMBRE, VERT_ABIME, 0.55)
                else:
                    c_ec = melanger(ECORCE_SOMBRE, VERT_MOUSSE_FONCE, 0.42)

                # Taches de mousse vert sombre
                mousse_val = math.sin(x * 0.85 + y * 0.45) * math.cos(y * 0.32 - x * 0.2)
                if mousse_val > 0.42:
                    c_ec = melanger(c_ec, VERT_MOUSSE, 0.52)

                pixels[y][x] = c_ec

    # 2. Grosses branches maîtresses et canopée sombre en vert profond
    branches_principales = [
        (0.22, -1.0, 0.34, 0.58),
        (0.26, 1.0, 0.32, 0.54),
        (0.38, -1.0, 0.42, 0.44),
        (0.42, 1.0, 0.40, 0.42),
        (0.54, -1.0, 0.30, 0.34),
        (0.58, 1.0, 0.28, 0.32),
    ]

    for frac_y, dir_b, long_rel, angle in branches_principales:
        y_dep = sommet_y + (base_y - sommet_y) * frac_y
        t_dep = frac_y
        x_dep = (
            cx
            + math.sin(t_dep * math.pi * 1.7) * 1.4
            + balancement_cime * (t_dep ** 1.4)
            + dir_b * demi_tronc_base * 0.45
        )
        longueur = largeur_px * long_rel * zoom
        etapes = max(8, int(longueur * 1.5))

        for s in range(1, etapes + 1):
            u = s / etapes
            # Branche qui s'étale et s'arque légèrement sous son poids
            affaisse = (u ** 1.5) * (h_px * 0.055) - math.sin(u * math.pi) * 1.5
            bx = x_dep + dir_b * math.sin(angle) * longueur * u + balancement_cime * (u ** 1.3) * 0.7
            by = y_dep - math.cos(angle) * longueur * 0.25 * u + affaisse

            ep_b = max(0.8, (1.0 - u * 0.72) * 2.2 * zoom)
            ix0 = max(1, int(math.floor(bx - ep_b)))
            ix1 = min(largeur_px - 2, int(math.ceil(bx + ep_b)))
            iy = int(round(by))

            if 1 <= iy < h_px:
                for ix in range(ix0, ix1 + 1):
                    c_b = melanger(ECORCE_SOMBRE, VERT_SOMBRE, 0.45)
                    pixels[iy][ix] = c_b

            # Feuillage dense et sombre autour de l'extrémité et du dessus des branches
            if u > 0.25:
                rayon_feuillage = (1.6 + 2.8 * math.sin(u * math.pi * 0.85)) * zoom
                ry_int = max(1, int(math.ceil(rayon_feuillage * 0.65)))
                rx_int = max(1, int(math.ceil(rayon_feuillage * 1.25)))
                for dy in range(-ry_int, ry_int + 1):
                    for dx in range(-rx_int, rx_int + 1):
                        dist_norm = math.sqrt(
                            (dx / max(1.0, rayon_feuillage * 1.25)) ** 2
                            + (dy / max(1.0, rayon_feuillage * 0.65)) ** 2
                        )
                        if dist_norm <= 1.05:
                            fx = int(round(bx + dx + math.sin(temps * 1.8 + dy) * 0.45))
                            fy = int(round(by + dy - 1.2))
                            if 1 <= fx < largeur_px - 1 and 1 <= fy < h_px:
                                bruit = math.sin(fx * 1.15 + fy * 0.9) * math.cos(fx * 0.5 - fy * 1.3)
                                if bruit > -0.45:
                                    if dist_norm < 0.45:
                                        c_f = melanger(VERT_ABIME, VERT_SOMBRE, 0.5)
                                    elif bruit > 0.35:
                                        c_f = melanger(VERT_MOUSSE, VERT_MOUSSE_FONCE, 0.45)
                                    else:
                                        c_f = melanger(VERT_SOMBRE, VERT_MOUSSE_FONCE, 0.55)
                                    pixels[fy][fx] = c_f

def rendre_clairiere_foret_sombre(
    temps: float,
    feuilles: list[FeuilleClairiere],
    largeur: int,
    hauteur_lignes_ansi: int,
) -> list[str]:
    """
    Rend une vue depuis l'entrée d'une clairière entourée d'une forêt sombre,
    avec un grand arbre ancien au milieu, des brumes rampantes et du vent.
    """
    h_px = hauteur_lignes_ansi * 2
    pixels = [[VERT_ABIME for _ in range(largeur)] for _ in range(h_px)]

    sol_y = int(round(h_px * 0.74))
    cx = largeur * 0.5
    vent = 0.85 + 0.40 * math.sin(temps * 1.4)
    avance_pas = temps * 0.75

    # 1. Voûte forestière haute, ciel étouffé vert sombre et sol de clairière
    for y in range(h_px):
        for x in range(largeur):
            nx = x / max(1, largeur - 1)
            dist_centre = abs(nx - 0.5) * 2.0  # 0 au centre de la clairière, 1 sur les bords

            if y < sol_y:
                t_haut = y / max(1, sol_y)
                # Ciel sombre et lourd en haut, éclairci d'une brume verte au fond de la clairière
                ciel = melanger(VERT_ABIME, VERT_SOMBRE, t_haut * 0.65)
                # Ouverture relative de la clairière au centre
                clairiere_ouv = max(0.0, 1.0 - (dist_centre ** 1.35)) * (0.35 + 0.45 * t_haut)
                brume_fond = math.sin(nx * 5.0 + temps * 0.18) * 0.5 + 0.5
                col = melanger(ciel, VERT_BRUME, clairiere_ouv * (0.22 + 0.18 * brume_fond))

                # Feuillage dense de la voûte sur les côtés et tout en haut
                canopee_bord = (dist_centre ** 1.6) * (1.0 - t_haut * 0.55)
                canopee_haut = max(0.0, 0.35 - t_haut) * (0.4 + 0.6 * dist_centre)
                bruit_cime = math.sin(x * 0.65 + temps * 0.7) * math.cos(y * 0.55)
                if canopee_bord + canopee_haut + bruit_cime * 0.25 > 0.42:
                    c_cime = melanger(VERT_FORET_NOIR, VERT_MOUSSE_FONCE, max(0.0, bruit_cime))
                    col = melanger(col, c_cime, 0.75)
            else:
                # Sol de la clairière : herbe sombre, mousse, racines et brume au sol
                prof = (y - sol_y) / max(1, h_px - sol_y)  # 0 (ligne d'horizon) -> 1 (premier plan)
                sol_base = melanger(VERT_SOMBRE, VERT_ABIME, 0.25 + 0.55 * prof)

                # Sentier étroit et sinueux venant de l'entrée vers le grand arbre central
                sentier_x = cx + math.sin(prof * math.pi * 1.5 + 0.4) * (largeur * 0.06)
                largeur_sentier = largeur * (0.04 + 0.14 * prof)
                if abs(x - sentier_x) < largeur_sentier:
                    sol_base = melanger(sol_base, ECORCE_MOUSSE, 0.36)

                # Touffes d'herbe sombre et mousse
                herbe = math.sin(x * 1.4 + y * 0.9) * math.cos(x * 0.6 - y * 1.2 + temps * 1.6)
                if herbe > 0.32:
                    sol_base = melanger(sol_base, VERT_MOUSSE, 0.42)
                elif herbe < -0.55:
                    sol_base = melanger(sol_base, FEUILLE_SOMBRE, 0.35)

                # Nappe de brume rampante qui glisse sur la clairière
                brume_sol = (
                    0.5
                    + 0.5 * math.sin(x * 0.14 - temps * 0.55 + prof * 3.0)
                    * math.cos(prof * 5.0 + temps * 0.25)
                )
                attenuation_brume = (1.0 - prof * 0.72) * brume_sol * 0.35
                col = melanger(sol_base, VERT_BRUME, attenuation_brume)

            pixels[y][x] = col

    # 2. Arbres d'arrière-plan / lisière de la clairière (encadrant l'entrée et le fond)
    arbres_arriere = [
        (largeur * 0.14, sol_y + 1, h_px * 0.66, 2.2, 2.2, 0.45, 1.0),
        (largeur * 0.26, sol_y, h_px * 0.58, 1.8, 1.5, 0.35, -1.0),
        (largeur * 0.36, sol_y - 1, h_px * 0.50, 1.5, 1.0, 0.25, 1.0),
        (largeur * 0.64, sol_y - 1, h_px * 0.52, 1.5, -1.1, 0.25, -1.0),
        (largeur * 0.75, sol_y, h_px * 0.60, 1.9, -1.7, 0.35, 1.0),
        (largeur * 0.87, sol_y + 1, h_px * 0.68, 2.3, -2.4, 0.45, -1.0),
    ]
    for bx, by, haut, ep, pench, prof_a, sens_a in arbres_arriere:
        dessiner_arbre_lisiere(
            pixels,
            base_x=bx,
            base_y=int(round(by)),
            hauteur=haut,
            epaisseur_base=ep,
            penchant_x=pench,
            temps=temps,
            profondeur=prof_a,
            sens=sens_a,
        )

    # 3. Grand arbre ancien au milieu de la clairière
    dessiner_grand_arbre_central(
        pixels,
        cx=cx,
        sol_y=sol_y,
        h_px=h_px,
        temps=temps,
        avance_pas=avance_pas,
    )

    # 4. Deux troncs/branches sombres au tout premier plan (point de vue de la personne qui entre)
    dessiner_arbre_lisiere(
        pixels,
        base_x=max(1.5, largeur * 0.04),
        base_y=h_px - 1,
        hauteur=h_px * 0.92,
        epaisseur_base=max(2.2, largeur * 0.045),
        penchant_x=3.5,
        temps=temps,
        profondeur=0.95,
        sens=1.0,
    )
    dessiner_arbre_lisiere(
        pixels,
        base_x=min(largeur - 2.5, largeur * 0.96),
        base_y=h_px - 1,
        hauteur=h_px * 0.94,
        epaisseur_base=max(2.2, largeur * 0.045),
        penchant_x=-3.5,
        temps=temps,
        profondeur=0.95,
        sens=-1.0,
    )

    # 5. Feuilles et brins emportés par le vent dans la clairière
    for f in feuilles:
        ix = int(round(f.x))
        iy = int(round(f.y))
        if 0 <= ix < largeur and 0 <= iy < h_px:
            c_part = FEUILLE_MOUSSE if f.mousse else FEUILLE_SOMBRE
            if (ix + iy) % 9 == 0:
                c_part = melanger(c_part, LUEUR_FAIBLE, 0.35)
            pixels[iy][ix] = c_part
            dx_aile = 1 if math.cos(temps * 9.0 + f.phase) >= 0 else -1
            ax = ix + dx_aile
            if 0 <= ax < largeur:
                pixels[iy][ax] = melanger(c_part, VERT_ABIME, 0.35)

    lignes = []
    for y in range(0, h_px - 1, 2):
        haut = pixels[y]
        bas = pixels[y + 1]
        lignes.append(
            "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur)) + RESET
        )
    return lignes


def jouer_clairiere_foret_sombre(duree: float = 6.0, fps: float = 18.0) -> None:
    """
    Joue l'animation du point de vue d'une personne entrant dans une clairière
    au milieu d'une forêt sombre avec un grand arbre central.
    """
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 26

    largeur = min(84, max(44, cols - 2))
    hauteur_lignes_ansi = max(12, min(26, rows - 2))
    h_px = hauteur_lignes_ansi * 2

    rng = random.Random(108)
    feuilles = [FeuilleClairiere(largeur, h_px, rng, initial=True) for _ in range(28)]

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

            vent = 0.85 + 0.40 * math.sin(temps * 1.4)
            for f in feuilles:
                f.avancer(dt, temps, vent, largeur, h_px, rng)

            cadre = rendre_clairiere_foret_sombre(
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
        jouer_clairiere_foret_sombre(duree=6.0, fps=18.0)