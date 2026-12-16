""" ATTENTION : 100 % FAIT PAR IA """


"""
ascii_saisons_fenetre : vue depuis une fenêtre en accéléré (couleurs ANSI 24-bit).
Rotation horaire continue du soleil et de la lune derrière la montagne,
en traversant les 4 saisons : hiver -> printemps -> été -> automne.
"""

import math
import os
import sys
import time

LARGEUR = 76
HAUTEUR_PX = 40  # 20 lignes de demi-blocs "▀"


def couleurs_disponibles() -> bool:
    """Retourne True si le terminal gère les couleurs ANSI 24-bit."""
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


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def lerp_couleur(
    c1: tuple[int, int, int], c2: tuple[int, int, int], t: float
) -> tuple[int, int, int]:
    t = max(0.0, min(1.0, t))
    return (
        int(round(lerp(c1[0], c2[0], t))),
        int(round(lerp(c1[1], c2[1], t))),
        int(round(lerp(c1[2], c2[2], t))),
    )


SAISONS = [
    {
        "nom": "Hiver",
        "jour": (92, 148, 198),
        "aube": (185, 138, 152),
        "crepuscule": (96, 86, 138),
        "nuit": (10, 16, 36),
        "montagne_jour": (68, 86, 108),
        "montagne_nuit": (18, 24, 42),
        "neige": 1.0,
        "vallee_jour": (205, 220, 234),
        "vallee_nuit": (38, 48, 68),
        "particule": (235, 244, 255),
    },
    {
        "nom": "Printemps",
        "jour": (68, 156, 228),
        "aube": (244, 154, 118),
        "crepuscule": (162, 88, 136),
        "nuit": (12, 18, 40),
        "montagne_jour": (46, 88, 72),
        "montagne_nuit": (14, 24, 34),
        "neige": 0.0,
        "vallee_jour": (86, 168, 82),
        "vallee_nuit": (20, 42, 34),
        "particule": (255, 214, 226),
    },
    {
        "nom": "Été",
        "jour": (36, 132, 224),
        "aube": (248, 142, 72),
        "crepuscule": (188, 76, 92),
        "nuit": (10, 15, 34),
        "montagne_jour": (34, 76, 58),
        "montagne_nuit": (12, 20, 30),
        "neige": 0.0,
        "vallee_jour": (54, 138, 56),
        "vallee_nuit": (14, 34, 26),
        "particule": (255, 232, 120),
    },
    {
        "nom": "Automne",
        "jour": (94, 138, 184),
        "aube": (232, 116, 58),
        "crepuscule": (152, 62, 88),
        "nuit": (12, 15, 34),
        "montagne_jour": (92, 68, 54),
        "montagne_nuit": (22, 18, 28),
        "neige": 0.0,
        "vallee_jour": (186, 112, 42),
        "vallee_nuit": (38, 26, 24),
        "particule": (236, 132, 46),
    },
]


def params_saison(progression_saison: float) -> dict:
    """
    Interpole continûment les paramètres entre deux saisons.
    progression_saison dans [0.0, 4.0) :
    0 = Hiver, 1 = Printemps, 2 = Été, 3 = Automne.
    """
    p = progression_saison % len(SAISONS)
    idx_a = int(p) % len(SAISONS)
    idx_b = (idx_a + 1) % len(SAISONS)
    t = p - int(p)
    t_smooth = t * t * (3.0 - 2.0 * t)

    a = SAISONS[idx_a]
    b = SAISONS[idx_b]

    nom = a["nom"] if t < 0.5 else b["nom"]
    # Neige réservée à l'hiver : fonte rapide dès l'entrée au printemps,
    # apparition tardive en fin d'automne
    neige_brute = lerp(a["neige"], b["neige"], t_smooth)
    neige_fenetre = max(0.0, (neige_brute - 0.55) / 0.45)
    neige_nette = neige_fenetre ** 2.0

    return {
        "nom": nom,
        "jour": lerp_couleur(a["jour"], b["jour"], t_smooth),
        "aube": lerp_couleur(a["aube"], b["aube"], t_smooth),
        "crepuscule": lerp_couleur(a["crepuscule"], b["crepuscule"], t_smooth),
        "nuit": lerp_couleur(a["nuit"], b["nuit"], t_smooth),
        "montagne_jour": lerp_couleur(a["montagne_jour"], b["montagne_jour"], t_smooth),
        "montagne_nuit": lerp_couleur(a["montagne_nuit"], b["montagne_nuit"], t_smooth),
        "neige": neige_nette,
        "vallee_jour": lerp_couleur(a["vallee_jour"], b["vallee_jour"], t_smooth),
        "vallee_nuit": lerp_couleur(a["vallee_nuit"], b["vallee_nuit"], t_smooth),
        "particule": lerp_couleur(a["particule"], b["particule"], t_smooth),
    }


def couleur_ciel_saisonnier(saison: dict, angle_rad: float) -> tuple[int, int, int]:
    """
    Calcule la couleur du ciel selon la position angulaire du soleil.
    angle_rad = -pi/2 -> soleil au zénith (jour)
    angle_rad = +pi/2 -> soleil au nadir / lune haute (nuit)
    """
    hauteur_soleil = -math.sin(angle_rad)
    proche_horizon = abs(math.cos(angle_rad)) ** 1.6

    if hauteur_soleil >= 0.0:
        ciel = lerp_couleur(saison["aube"], saison["jour"], min(1.0, hauteur_soleil * 1.35))
    else:
        ciel = lerp_couleur(
            saison["crepuscule"], saison["nuit"], min(1.0, (-hauteur_soleil) * 1.25)
        )

    teinte_horizon = saison["aube"] if math.cos(angle_rad) >= 0 else saison["crepuscule"]
    return lerp_couleur(ciel, teinte_horizon, proche_horizon * 0.45)


def hauteur_montagne(x: int, ligne_horizon: int) -> int:
    """Profil réaliste de chaîne montagneuse avec pics et cols."""
    massif = (
        4.2 * math.sin(x * 0.085 + 0.4)
        + 2.1 * math.cos(x * 0.19 - 0.8)
        - 1.4 * abs(math.sin(x * 0.13 + 1.2))
        + 0.9 * math.sin(x * 0.37)
    )
    return ligne_horizon + int(round(massif))


def hauteur_vallee(x: int, ligne_vallee: int) -> int:
    """Avant-plan vallonné devant la montagne."""
    ondulation = 1.3 * math.sin(x * 0.14 + 1.7) + 0.7 * math.cos(x * 0.29)
    return ligne_vallee + int(round(ondulation))


def dessiner_scene(
    angle_rad: float,
    progression_saison: float,
    temps_sec: float,
) -> list[str]:
    saison = params_saison(progression_saison)
    cx = LARGEUR * 0.5
    cy = HAUTEUR_PX * 0.50
    rx = LARGEUR * 0.30
    ry = HAUTEUR_PX * 0.37

    soleil_x = cx + rx * math.cos(angle_rad)
    soleil_y = cy + ry * math.sin(angle_rad)

    lune_x = cx + rx * math.cos(angle_rad + math.pi)
    lune_y = cy + ry * math.sin(angle_rad + math.pi)

    hauteur_soleil = -math.sin(angle_rad)
    facteur_jour = max(0.0, min(1.0, (hauteur_soleil + 0.25) / 1.1))
    facteur_nuit = max(0.0, min(1.0, (-hauteur_soleil + 0.1) / 1.1))

    ciel_horizon = couleur_ciel_saisonnier(saison, angle_rad)
    ciel_zenith = lerp_couleur(
        (max(6, ciel_horizon[0] - 28), max(8, ciel_horizon[1] - 24), max(14, ciel_horizon[2] - 12)),
        saison["nuit"],
        facteur_nuit * 0.65,
    )

    pixels = [[(14, 12, 18) for _ in range(LARGEUR)] for _ in range(HAUTEUR_PX)]

    mur = (24, 20, 28)
    bois = (76, 46, 28)
    bois_clair = (116, 74, 46)
    ligne_horizon = int(HAUTEUR_PX * 0.66)
    ligne_vallee = int(HAUTEUR_PX * 0.80)

    montagne_base = lerp_couleur(
        saison["montagne_nuit"], saison["montagne_jour"], facteur_jour
    )
    vallee_base = lerp_couleur(saison["vallee_nuit"], saison["vallee_jour"], facteur_jour)

    # 1. Dégradé du ciel et étoiles nocturnes
    for y in range(HAUTEUR_PX):
        t_y = max(0.0, min(1.0, y / max(1, ligne_horizon)))
        c_row = lerp_couleur(ciel_zenith, ciel_horizon, t_y)
        for x in range(LARGEUR):
            pixels[y][x] = c_row

    if facteur_nuit > 0.15:
        for y in range(2, ligne_horizon - 3):
            for x in range(6, LARGEUR - 6):
                if (x * 41 + y * 97) % 67 == 0:
                    scintillement = 0.65 + 0.35 * math.sin(temps_sec * 4.0 + x * 0.9 + y)
                    intensite = min(1.0, facteur_nuit * scintillement)
                    pixels[y][x] = lerp_couleur(pixels[y][x], (238, 244, 255), intensite)

    # 2. Légère traînée, Soleil et Lune (derrière la montagne au premier plan)
    for step in range(1, 5):
        a_trail = angle_rad - step * 0.06
        tx = cx + rx * math.cos(a_trail)
        ty = cy + ry * math.sin(a_trail)
        ix, iy = int(round(tx)), int(round(ty))
        if 6 <= ix < LARGEUR - 6 and 2 <= iy < HAUTEUR_PX - 3:
            c_trail = (255, 198, 96) if hauteur_soleil >= -0.2 else (130, 165, 225)
            pixels[iy][ix] = lerp_couleur(pixels[iy][ix], c_trail, 0.28 / step)

    for dy in range(-4, 5):
        for dx in range(-6, 7):
            px, py = int(round(soleil_x + dx)), int(round(soleil_y + dy))
            if 6 <= px < LARGEUR - 6 and 2 <= py < HAUTEUR_PX - 3:
                dist_sq = (dx / 3.0) ** 2 + (dy / 2.1) ** 2
                if dist_sq <= 1.0:
                    pixels[py][px] = (255, 232, 125)
                elif dist_sq <= 2.5:
                    pixels[py][px] = lerp_couleur(pixels[py][px], (255, 148, 48), 0.62)

    for dy in range(-4, 5):
        for dx in range(-6, 7):
            px, py = int(round(lune_x + dx)), int(round(lune_y + dy))
            if 6 <= px < LARGEUR - 6 and 2 <= py < HAUTEUR_PX - 3:
                dist_sq = (dx / 2.7) ** 2 + (dy / 1.9) ** 2
                if dist_sq <= 1.0:
                    cratere = (dx in (-1, 1) and dy == 0) or (dx == 0 and dy == -1)
                    pixels[py][px] = (176, 186, 214) if cratere else (235, 242, 255)
                elif dist_sq <= 2.2:
                    pixels[py][px] = lerp_couleur(pixels[py][px], (132, 166, 226), 0.52)

    # 3. Chaîne de montagnes avec neige hivernale et lumière rasante
    neige_niv = saison["neige"]
    for x in range(6, LARGEUR - 6):
        sommet_y = hauteur_montagne(x, ligne_horizon)
        for y in range(max(2, sommet_y), HAUTEUR_PX - 2):
            profondeur = max(0.0, y - sommet_y)
            c_m = montagne_base

            if neige_niv > 0.005:
                limite_neige = neige_niv * 8.0
                if profondeur < limite_neige:
                    facteur_neige = (
                        max(0.0, min(1.0, (limite_neige - profondeur) / 2.2)) * neige_niv
                    )
                    neige_col = lerp_couleur((92, 110, 138), (236, 243, 252), facteur_jour)
                    c_m = lerp_couleur(c_m, neige_col, facteur_neige * 0.92)

            # Lumière du soleil ou de la lune sur les crêtes
            dist_soleil = math.hypot(x - soleil_x, y - soleil_y)
            dist_lune = math.hypot(x - lune_x, y - lune_y)
            if profondeur <= 1.5 and dist_soleil < 10.0:
                lueur = (1.0 - dist_soleil / 10.0) * 0.55
                c_m = lerp_couleur(c_m, (255, 178, 86), lueur)
            elif profondeur <= 1.5 and dist_lune < 9.0:
                lueur = (1.0 - dist_lune / 9.0) * 0.35
                c_m = lerp_couleur(c_m, (150, 182, 232), lueur)

            pixels[y][x] = c_m

    # 4. Vallée au premier plan
    for x in range(6, LARGEUR - 6):
        y_val = hauteur_vallee(x, ligne_vallee)
        for y in range(max(2, y_val), HAUTEUR_PX - 2):
            degrade_bas = min(1.0, (y - y_val) / 6.0) * 0.25
            c_v = lerp_couleur(
                vallee_base,
                (max(8, vallee_base[0] - 18), max(8, vallee_base[1] - 18), max(8, vallee_base[2] - 14)),
                degrade_bas,
            )
            pixels[y][x] = c_v

    # 5. Neige qui tombe uniquement en hiver
    if neige_niv > 0.02:
        c_part = saison["particule"]
        alpha_neige = min(0.75, neige_niv * 0.75)
        for idx in range(28):
            px_base = 8 + (idx * 29) % (LARGEUR - 16)
            py_base = 3 + (idx * 17) % (ligne_vallee - 4)
            px = int(round(px_base + 2.2 * math.sin(temps_sec * 1.4 + idx * 0.8)))
            py = int(round((py_base + temps_sec * 4.5 + idx * 1.3) % (ligne_vallee - 3))) + 2
            if 7 <= px < LARGEUR - 7 and 2 <= py < HAUTEUR_PX - 3:
                pixels[py][px] = lerp_couleur(pixels[py][px], c_part, alpha_neige)

    # 6. Cadre de fenêtre, croisillons et rebord
    for y in range(HAUTEUR_PX):
        for x in range(LARGEUR):
            hors_fenetre = x < 6 or x >= LARGEUR - 6 or y < 2 or y >= HAUTEUR_PX - 2
            croisillon_v = x == LARGEUR // 2 and 2 <= y < HAUTEUR_PX - 2
            croisillon_h = y == HAUTEUR_PX // 2 and 6 <= x < LARGEUR - 6
            rebord = y == HAUTEUR_PX - 3 and 5 <= x < LARGEUR - 5

            if hors_fenetre:
                pixels[y][x] = mur
            elif rebord:
                pixels[y][x] = bois_clair
            elif croisillon_v or croisillon_h:
                pixels[y][x] = bois

    # Encodage en demi-blocs "▀"
    lignes: list[str] = []
    for y in range(0, HAUTEUR_PX, 2):
        ligne_chars = [
            f"{fg(pixels[y][x])}{bg(pixels[y + 1][x])}▀" for x in range(LARGEUR)
        ]
        lignes.append("".join(ligne_chars) + RESET)

    return lignes


def ascii_saisons_fenetre(
    duree_totale: float = 12.0,
    tours_soleil: float = 4.0,
    fps: int = 24,
) -> None:
    """
    Fait tourner le soleil et la lune dans le sens horaire en continu
    tout en traversant Hiver -> Printemps -> Été -> Automne.
    """
    if not couleurs_disponibles():
        print("Hiver -> Printemps -> Été -> Automne")
        time.sleep(duree_totale)
        return

    # Démarre la nuit (lune en haut, angle_rad = pi/2)
    angle_depart = math.pi * 0.5
    nb_lignes = HAUTEUR_PX // 2
    nb_frames = max(1, int(duree_totale * fps))
    dt = duree_totale / nb_frames

    print()
    t_debut = time.monotonic()
    for i in range(nb_frames + 1):
        progression = i / nb_frames
        temps_ecoule = time.monotonic() - t_debut

        # Sens horaire continu : angle augmente régulièrement
        angle = angle_depart + (2.0 * math.pi * tours_soleil) * progression
        # Traverse les 4 saisons de 0.0 (Hiver) à 4.0 (Automne)
        progression_saison = progression * len(SAISONS)

        lignes = dessiner_scene(
            angle_rad=angle,
            progression_saison=progression_saison,
            temps_sec=temps_ecoule,
        )
        if i > 0:
            print(f"\033[{nb_lignes}A", end="")
        print("\n".join(lignes))
        time.sleep(dt)

    print()


if __name__ == "__main__":
    ascii_saisons_fenetre()