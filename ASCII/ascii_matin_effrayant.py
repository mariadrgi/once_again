"""
ascii_matin_effrayant : animation ANSI demi-blocs "▀" (sans texte) :
vue depuis la fenêtre d'une chambre effrayante à l'aube blafarde/sombre,
sur une rue sombre éclairée par un vieux lampadaire jaune orangé où des feuilles
d'automne sèches tourbillonnent dans le vent.

Palette : abîme / ombres macabres, rouge sang / bordeaux, os / brume d'aube,
avec l'éclat chaud jaune-orangé du lampadaire et les feuilles sèches.
"""

import math
import os
import random
import sys
import time

# Palette macabre sombre + aube froide + halo jaune-orangé de lampadaire
FOND_ABIME = (10, 5, 7)
ROUGE_SANG = (220, 28, 42)
BORDEAUX = (105, 12, 20)
ROUGE_PROFOND = (58, 7, 12)
OS_AUBE = (210, 202, 194)
BRUME_MATIN = (78, 72, 76)
BOIS_SOMBRE = (32, 14, 16)
BOIS_ECLAIRE = (128, 68, 52)
LAMPADAIRE_COEUR = (255, 205, 95)
LAMPADAIRE_HALO = (235, 125, 32)
FEUILLE_SECHE = (215, 118, 36)
FEUILLE_BRUNIE = (125, 44, 24)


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
    """Feuille sèche emportée par le vent sous le lampadaire."""

    def __init__(self, largeur: int, h_px: int, rng: random.Random, initial: bool = False) -> None:
        self.reset(largeur, h_px, rng, initial=initial)

    def reset(self, largeur: int, h_px: int, rng: random.Random, initial: bool = False) -> None:
        # Zone de la rue sous le lampadaire
        rue_top = int(h_px * 0.44)
        rue_bot = int(h_px * 0.86)
        self.x = rng.uniform(largeur * 0.16, largeur * 0.84)
        self.y = rng.uniform(rue_top, rue_bot) if initial else rng.uniform(rue_top + 2, rue_bot - 1)
        self.vx = rng.uniform(6.0, 17.0)
        self.vy = rng.uniform(-5.5, 3.5)
        self.phase = rng.uniform(0.0, math.tau)
        self.v_tournoi = rng.uniform(4.5, 11.0)
        self.taille = rng.choice([0, 1])  # 0 = 1 px, 1 = petite feuille 2 px
        self.claire = rng.random() < 0.65

    def avancer(self, dt: float, temps: float, vent: float, largeur: int, h_px: int, rng: random.Random) -> None:
        rafale = vent * (0.7 + 0.5 * math.sin(temps * 2.1 + self.phase))
        self.x += (self.vx * rafale + 3.5 * math.cos(temps * 4.5 + self.phase)) * dt
        self.y += (
            self.vy
            + 7.5 * math.sin(temps * self.v_tournoi + self.phase)
            - 2.2 * rafale
        ) * dt

        rue_top = int(h_px * 0.42)
        rue_bot = int(h_px * 0.88)
        if self.x > largeur * 0.90 or self.x < largeur * 0.08 or self.y < rue_top or self.y > rue_bot:
            self.reset(largeur, h_px, rng, initial=False)


def rendre_scene_matin(
    temps: float,
    feuilles: list[FeuilleAutomne],
    largeur: int,
    hauteur_lignes_ansi: int,
) -> list[str]:
    """
    Rend la scène vue de l'intérieur d'une chambre effrayante à l'aube :
    - encadrement de fenêtre sombre, fissures/ombres menaçantes dans la chambre
    - rue sombre matinale avec brume froide et façades inquiétantes
    - vieux lampadaire jaune orangé vacillant légèrement
    - feuilles sèches d'automne emportées par le vent
    """
    h_px = hauteur_lignes_ansi * 2
    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    # Léger vacillement du vieux lampadaire
    vacillement = 0.92 + 0.08 * math.sin(temps * 7.3) * math.cos(temps * 2.7)
    if math.sin(temps * 13.7) > 0.94:
        vacillement *= 0.72

    # Position du lampadaire dans la rue (légèrement décalé vers la droite)
    lamp_x = largeur * 0.58
    lamp_y_tete = h_px * 0.24
    lamp_y_sol = h_px * 0.84

    # Ligne d'horizon de la rue (matin tôt)
    horizon_y = int(h_px * 0.43)
    sol_y = int(h_px * 0.58)

    # Vent d'automne
    vent = 0.85 + 0.45 * math.sin(temps * 1.4)

    for y in range(h_px):
        ny = y / max(1, h_px - 1)
        for x in range(largeur):
            nx = x / max(1, largeur - 1)

            # --- 1. EXTÉRIEUR : CIEL D'AUBE SOMBRE & RUE ---
            if y < horizon_y:
                # Ciel du matin tôt : brume sombre / gris-os très atténué + touches bordeaux
                t_ciel = y / max(1, horizon_y)
                ciel = melanger(BRUME_MATIN, ROUGE_PROFOND, 0.35 + 0.25 * (1.0 - t_ciel))
                ciel = melanger(FOND_ABIME, ciel, 0.45 + 0.20 * t_ciel)

                # Silhouettes de vieux toits / immeubles inquiétants en arrière-plan
                toit_g = horizon_y - int(h_px * (0.12 + 0.04 * math.sin(nx * 9.0)))
                toit_d = horizon_y - int(h_px * (0.15 + 0.05 * math.cos(nx * 7.5 + 1.1)))
                if nx < 0.36 and y > toit_g:
                    col = melanger(FOND_ABIME, BORDEAUX, 0.35)
                elif nx > 0.66 and y > toit_d:
                    col = melanger(FOND_ABIME, BORDEAUX, 0.35)
                else:
                    col = ciel

            elif y < sol_y:
                # Façades sombres / brume matinale basse
                brume_rue = 0.25 + 0.30 * math.sin(x * 0.08 + temps * 0.6 + y * 0.15)
                col = melanger(FOND_ABIME, melanger(BRUME_MATIN, BORDEAUX, 0.45), max(0.0, brume_rue))

                # Quelques fenêtres sombres / menaçantes sur les façades
                if 0.14 < nx < 0.33 or 0.70 < nx < 0.88:
                    if (y - horizon_y) % 4 == 1 and int(x) % 5 in (1, 2):
                        col = melanger(col, ROUGE_PROFOND, 0.5)

            else:
                # Chaussée / trottoir sombre
                prof_sol = (y - sol_y) / max(1, h_px - sol_y)
                asphalte = melanger(FOND_ABIME, (26, 14, 18), 0.55 + 0.35 * prof_sol)
                # Reflet humide du matin sur le sol
                reflet_matin = 0.18 * (1.0 - prof_sol) * (0.5 + 0.5 * math.sin(x * 0.25 - temps * 1.5))
                col = melanger(asphalte, OS_AUBE, max(0.0, reflet_matin))

            # --- 2. LUMIÈRE JAUNE ORANGÉE DU VIEUX LAMPADAIRE ---
            # Cône + halo chaud autour de la lanterne et sur le sol
            dx_l = (x - lamp_x) * 0.52
            dy_l = (y - lamp_y_tete)
            dist_tete = math.sqrt(dx_l * dx_l + dy_l * dy_l)

            # Cône de lumière descendant vers le sol
            cone = 0.0
            if y >= lamp_y_tete:
                h_rel = (y - lamp_y_tete) / max(1.0, lamp_y_sol - lamp_y_tete)
                if h_rel <= 1.15:
                    demi_largeur_cone = 1.5 + h_rel * (largeur * 0.22)
                    dx_cone = abs(x - lamp_x)
                    if dx_cone < demi_largeur_cone:
                        bord_cone = 1.0 - (dx_cone / demi_largeur_cone) ** 1.6
                        att_h = max(0.0, 1.0 - h_rel * 0.78)
                        cone = bord_cone * att_h * 0.82

            halo = max(0.0, 1.0 - dist_tete / max(6.0, largeur * 0.24)) ** 2.1 * 0.65
            lum_jaune = min(1.0, (cone + halo) * vacillement)

            if lum_jaune > 0.01:
                c_chaud = melanger(LAMPADAIRE_HALO, LAMPADAIRE_COEUR, lum_jaune ** 1.4)
                col = melanger(col, c_chaud, lum_jaune * 0.88)

            # --- 3. STRUCTURE DU VIEUX LAMPADAIRE ---
            # Mât vertical et potence courbée vers la gauche
            mat_x = int(round(lamp_x + 4.0))
            if mat_x - 1 <= x <= mat_x and int(lamp_y_tete - 2) <= y <= int(lamp_y_sol):
                col = melanger(BOIS_SOMBRE, LAMPADAIRE_HALO, lum_jaune * 0.45)

            # Bras de potence supérieur
            if int(lamp_y_tete - 2) <= y <= int(lamp_y_tete - 1) and int(lamp_x) <= x <= mat_x:
                col = BOIS_SOMBRE

            # Lanterne / ampoule jaune orangé
            if abs(x - lamp_x) <= 1.4 and abs(y - (lamp_y_tete + 0.5)) <= 1.2:
                col = LAMPADAIRE_COEUR if vacillement > 0.78 else LAMPADAIRE_HALO

            # --- 4. VUE DEPUIS LA FENÊTRE D'UNE CHAMBRE EFFRAYANTE ---
            # Cadre de fenêtre épais, croisée (meneaux) et bords intérieurs sombres de la chambre
            bord_g = max(4, int(largeur * 0.08))
            bord_d = largeur - bord_g
            bord_h = max(3, int(h_px * 0.09))
            bord_b = h_px - max(3, int(h_px * 0.08))

            meneau_v = int(largeur * 0.47)
            meneau_h = int(h_px * 0.50)

            est_cadre = (
                x < bord_g
                or x >= bord_d
                or y < bord_h
                or y >= bord_b
                or (abs(x - meneau_v) <= 1 and bord_h <= y < bord_b)
                or (abs(y - meneau_h) <= 1 and bord_g <= x < bord_d)
            )

            if est_cadre:
                # Bois sombre macabre avec léger reflet rouge sang / bordeaux et liseré d'aube
                onde_bois = 0.5 + 0.5 * math.sin(x * 0.3 + y * 0.25)
                col = melanger(FOND_ABIME, melanger(BOIS_SOMBRE, BORDEAUX, 0.35), 0.55 + 0.35 * onde_bois)
                # Bord biseauté éclairé par l'aube froide ou le lampadaire
                if x == bord_g or x == bord_d - 1 or y == bord_h or y == bord_b - 1:
                    col = melanger(col, OS_AUBE, 0.22)
            else:
                # Ombre inquiétante projetée sur les coins intérieurs de la chambre
                d_bord_x = min(x - bord_g, bord_d - 1 - x)
                d_bord_y = min(y - bord_h, bord_b - 1 - y)
                d_coin = min(d_bord_x, d_bord_y)
                if d_coin < 3:
                    ombre_chambre = (3 - d_coin) / 3.0 * 0.55
                    # Touche macabre rouge sombre dans les coins de la chambre
                    teinte_coin = melanger(FOND_ABIME, ROUGE_PROFOND, 0.45)
                    col = melanger(col, teinte_coin, ombre_chambre)

            pixels[y][x] = col

    # --- 5. FEUILLES SÈCHES D'AUTOMNE EMPORTÉES PAR LE VENT ---
    bord_g = max(4, int(largeur * 0.08))
    bord_d = largeur - bord_g
    bord_h = max(3, int(h_px * 0.09))
    bord_b = h_px - max(3, int(h_px * 0.08))
    meneau_v = int(largeur * 0.47)
    meneau_h = int(h_px * 0.50)

    for f in feuilles:
        ix = int(round(f.x))
        iy = int(round(f.y))
        if not (bord_g < ix < bord_d - 1 and bord_h < iy < bord_b - 1):
            continue
        if abs(ix - meneau_v) <= 1 or abs(iy - meneau_h) <= 1:
            continue

        # Les feuilles proches du cône du lampadaire brillent davantage en jaune-orangé / rouille
        dx_f = (ix - lamp_x) * 0.52
        dy_f = (iy - (lamp_y_tete + h_px * 0.22))
        proche_lampe = max(0.0, 1.0 - math.sqrt(dx_f * dx_f + dy_f * dy_f) / max(8.0, largeur * 0.26))

        base_feuille = FEUILLE_SECHE if f.claire else FEUILLE_BRUNIE
        coul_feuille = melanger(base_feuille, LAMPADAIRE_COEUR, proche_lampe * 0.55 * vacillement)
        pixels[iy][ix] = coul_feuille

        if f.taille == 1:
            dx_aile = 1 if math.cos(temps * 9.0 + f.phase) >= 0 else -1
            ax = ix + dx_aile
            if bord_g < ax < bord_d - 1 and abs(ax - meneau_v) > 1:
                pixels[iy][ax] = melanger(coul_feuille, BORDEAUX, 0.35)

    lignes = []
    for y in range(0, h_px - 1, 2):
        haut = pixels[y]
        bas = pixels[y + 1]
        lignes.append(
            "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur)) + RESET
        )
    return lignes


def jouer_rue_lampadaire(duree: float = 5.0, fps: float = 18.0) -> None:
  """
    Affiche l'animation continue (sans texte) pendant environ `duree` secondes en temps réel.
    """
  try:
    cols, rows = os.get_terminal_size()
  except OSError:
    cols, rows = 80, 26

  largeur = min(84, max(44, cols - 2))
  hauteur_lignes_ansi = max(12, min(26, rows - 2))
  h_px = hauteur_lignes_ansi * 2

  rng = random.Random(42)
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

      vent = 0.85 + 0.45 * math.sin(temps * 1.4)
      for f in feuilles:
        f.avancer(dt, temps, vent, largeur, h_px, rng)

      cadre = rendre_scene_matin(temps, feuilles, largeur, hauteur_lignes_ansi)
      sys.stdout.write("\033[H" + "\n".join(cadre) + "\n")
      sys.stdout.flush()

      temps_rendu = time.perf_counter() - maintenant
      reste = cible_frame - temps_rendu
      if reste > 0:
        time.sleep(reste)
  finally:
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()


if __name__ == "__main__":
  if couleurs_disponibles():
    jouer_rue_lampadaire(duree=5.0, fps=18.0)