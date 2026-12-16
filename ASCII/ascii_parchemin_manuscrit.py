""" ATTENTION : 100 % FAIT PAR IA """


"""
ascii_parchemin_manuscrit : vieux parchemin qui se déroule progressivement
avec grain vieilli, bords roulés et écriture manuscrite (couleurs ANSI 24-bit).
"""

import math
import os
import sys
import time

LARGEUR = 78
HAUTEUR_PX = 38  # 19 lignes demi-blocs "▀"

TEXTE_NOTE = "La clé est sous le pot de fleur."


def couleurs_disponibles() -> bool:
    """True si le terminal gère les couleurs ANSI."""
    res = False
    if not os.environ.get("NO_COLOR") and sys.stdout.isatty():
        if os.name == "nt":
            os.system("")
        res = True
    return res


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
        int(lerp(c1[0], c2[0], t)),
        int(lerp(c1[1], c2[1], t)),
        int(lerp(c1[2], c2[2], t)),
    )


def hash_2d(x: int, y: int) -> float:
    """Bruit déterministe [0, 1[ pour le grain du parchemin et les taches."""
    n = x * 374761393 + y * 668265263
    n = (n ^ (n >> 13)) * 1274126177
    n = n ^ (n >> 16)
    return (n & 0xFFFFFF) / float(0x1000000)


# Glyphes manuscrits sur grille (largeur variable par lettre, hauteur 9 px)
# '.' = léger, '#' = trait d'encre plein, '+' = délié/fin de plume
GLYPHES: dict[str, list[str]] = {
    "L": [
        "  ##   ",
        "  ##   ",
        "  ##   ",
        "  ##   ",
        "  ##   ",
        "  ##   ",
        "  ##   ",
        "  ####+",
        "   +++ ",
    ],
    "a": [
        "       ",
        "       ",
        "       ",
        " .###. ",
        "##  ##+",
        "##  ##+",
        "##  ##+",
        " ### ##",
        "  +  ++",
    ],
    "c": [
        "       ",
        "       ",
        "       ",
        " .####+",
        "##    +",
        "##     ",
        "##    +",
        " .####+",
        "   +++ ",
    ],
    "l": [
        "  ##   ",
        "  ##   ",
        "  ##   ",
        "  ##   ",
        "  ##   ",
        "  ##   ",
        "  ##+  ",
        "  .+#+ ",
        "    ++ ",
    ],
    "é": [
        "    .+ ",
        "   ++  ",
        "       ",
        " .###. ",
        "##..##+",
        "######+",
        "##     ",
        " .####+",
        "   +++ ",
    ],
    "e": [
        "       ",
        "       ",
        "       ",
        " .###. ",
        "##..##+",
        "######+",
        "##     ",
        " .####+",
        "   +++ ",
    ],
    "s": [
        "       ",
        "       ",
        "       ",
        " .####+",
        "##    +",
        " .###. ",
        "    +##",
        "#####+ ",
        " ++++  ",
    ],
    "t": [
        "  ##   ",
        "  ##   ",
        "######+",
        "  ##   ",
        "  ##   ",
        "  ##   ",
        "  ##  +",
        "  +###+",
        "    ++ ",
    ],
    "u": [
        "       ",
        "       ",
        "       ",
        "##   ##",
        "##   ##",
        "##   ##",
        "##  ###",
        " .##+##",
        "  +  ++",
    ],
    "o": [
        "       ",
        "       ",
        "       ",
        " .###. ",
        "##   ##",
        "##   ##",
        "##   ##",
        " .###. ",
        "  +++  ",
    ],
    "p": [
        "       ",
        "       ",
        "       ",
        "####.  ",
        "##  ##+",
        "##  ##+",
        "####+  ",
        "##     ",
        "##+    ",
    ],
    "d": [
        "     ##",
        "     ##",
        "     ##",
        " .#####",
        "##  ###",
        "##  ###",
        "##  ###",
        " .###+#",
        "  ++ ++",
    ],
    "f": [
        "   .##+",
        "  ##   ",
        "  ##   ",
        "######+",
        "  ##   ",
        "  ##   ",
        "  ##   ",
        "  ##+  ",
        "  ++   ",
    ],
    "r": [
        "       ",
        "       ",
        "       ",
        "##.###+",
        "###  ++",
        "##     ",
        "##     ",
        "##+    ",
        "++     ",
    ],
    ".": [
        "       ",
        "       ",
        "       ",
        "       ",
        "       ",
        "       ",
        "       ",
        "##+    ",
        "++     ",
    ],
    " ": [
        "    ",
        "    ",
        "    ",
        "    ",
        "    ",
        "    ",
        "    ",
        "    ",
        "    ",
    ],
}


def _largeur_brute_ligne(phrase: str, espacement_lettre: int = 1) -> int:
    total = 0
    for ch in phrase:
        g = GLYPHES.get(ch, GLYPHES[" "])
        total += len(g[0]) + espacement_lettre
    return max(0, total - espacement_lettre)


def densite_encre_texte(px: int, py: int, largeur_parchemin: int) -> float:
    """
    Retourne une intensité d'encre [0.0 .. 1.0] pour un pixel (px, py)
    dans le repère du parchemin déroulé.
    Adapte automatiquement la taille des glyphes pour tenir sans rognage.
    """
    lignes_texte = ["La clé est sous", "le pot de fleur."]
    h_glyphe_base = 9
    espacement_base = 1

    max_brut_w = max(_largeur_brute_ligne(p, espacement_base) for p in lignes_texte)
    largeur_dispo = max(12.0, largeur_parchemin - 12.0)
    hauteur_dispo = max(10.0, HAUTEUR_PX - 12.0)

    # Échelle uniforme pour éviter toute déformation et garantir qu'aucune lettre ne déborde
    echelle_w = largeur_dispo / max(1.0, float(max_brut_w))
    echelle_h = hauteur_dispo / float(len(lignes_texte) * h_glyphe_base + 3)
    echelle = min(1.0, echelle_w, echelle_h)

    h_ligne = h_glyphe_base * echelle
    interligne = 2.5 * echelle
    bloc_h = len(lignes_texte) * h_ligne + interligne
    top_y = (HAUTEUR_PX - bloc_h) * 0.5

    for idx_ligne, phrase in enumerate(lignes_texte):
        y0 = top_y + idx_ligne * (h_ligne + interligne)
        if not (y0 <= py < y0 + h_ligne):
            continue

        largeur_ligne = _largeur_brute_ligne(phrase, espacement_base) * echelle
        start_x = (largeur_parchemin - largeur_ligne) * 0.5
        if not (start_x <= px < start_x + largeur_ligne):
            continue

        cur_x = start_x
        for ch in phrase:
            g = GLYPHES.get(ch, GLYPHES[" "])
            w_ch = len(g[0]) * echelle
            if cur_x <= px < cur_x + w_ch:
                ondulation = math.sin(px * 0.14 + idx_ligne * 1.7) * 0.35 * echelle
                gy = int((py - y0 - ondulation) / echelle)
                gx = int((px - cur_x) / echelle)
                if 0 <= gy < h_glyphe_base and 0 <= gx < len(g[0]):
                    sym = g[gy][gx]
                    if sym == "#":
                        return 0.94
                    if sym == "+":
                        return 0.62
                    if sym == ".":
                        return 0.42
            cur_x += (len(g[0]) + espacement_base) * echelle

    return 0.0


def dessiner_parchemin(deroule: float, legende: str = "") -> list[str]:
    """
    Dessine un parchemin qui se déroule de gauche à droite :
    - deroule dans [0.0 .. 1.0] contrôle l'avancée du rouleau
    - bords irréguliers, ombres portées, rouleau de papier à l'extrémité,
      grain de vélin, taches d'âge et encre ferrogallique/sépia.
    """
    fond_table = (22, 17, 14)
    ombre_table = (12, 9, 7)

    marge_gauche = 4
    marge_droite = 3
    zone_utile = LARGEUR - marge_gauche - marge_droite

    x_rouleau = marge_gauche + int(round(deroule * zone_utile))
    x_rouleau = max(marge_gauche + 2, min(LARGEUR - marge_droite - 1, x_rouleau))

    pixels = [[fond_table for _ in range(LARGEUR)] for _ in range(HAUTEUR_PX)]

    # 1. Ombre portée sous le parchemin et sous le rouleau
    for y in range(HAUTEUR_PX):
        for x in range(marge_gauche + 1, x_rouleau + 3):
            if 0 <= x < LARGEUR and 0 <= y < HAUTEUR_PX:
                bord_haut = 2 + int(
                    round(1.2 * math.sin(x * 0.27) + 0.8 * hash_2d(x, 11))
                )
                bord_bas = (
                    HAUTEUR_PX
                    - 3
                    - int(
                        round(1.2 * math.cos(x * 0.23 + 0.9) + 0.8 * hash_2d(x, 29))
                    )
                )
                if bord_haut + 1 <= y <= bord_bas + 2:
                    pixels[y][x] = ombre_table

    # 2. Surface du parchemin déroulé
    for x in range(marge_gauche, x_rouleau):
        vague_h = 1.15 * math.sin(x * 0.27) + 0.75 * math.cos(x * 0.61 + 0.4)
        vague_b = 1.15 * math.cos(x * 0.23 + 0.9) + 0.75 * math.sin(x * 0.53 - 0.5)
        y_haut = max(2, int(round(2.3 + vague_h)))
        y_bas = min(HAUTEUR_PX - 3, int(round(HAUTEUR_PX - 3.3 + vague_b)))

        for y in range(y_haut, y_bas + 1):
            norm_y = (y - y_haut) / max(1, y_bas - y_haut)
            dist_bord_y = min(norm_y, 1.0 - norm_y) * 2.0

            dist_gauche = max(0, x - marge_gauche)
            dist_rouleau = max(0, x_rouleau - 1 - x)
            bord_roussi = 1.0 - min(
                1.0, min(dist_bord_y * 1.35, dist_gauche / 4.0, dist_rouleau / 3.0)
            )

            grain = hash_2d(x, y)
            fibre = 0.5 + 0.5 * math.sin(x * 0.8 + y * 2.3 + grain * 4.0)
            tache_ambree = max(0.0, (hash_2d(x // 4, y // 3) - 0.68) * 3.1)
            tache_sombre = max(0.0, (hash_2d(x // 2 + 19, y // 2 + 7) - 0.86) * 6.5)

            ivoire_clair = (232, 212, 172)
            parchemin_moyen = (206, 178, 132)
            bord_fonce = (138, 98, 58)

            base = lerp_couleur(parchemin_moyen, ivoire_clair, 0.35 + 0.65 * dist_bord_y)
            base = lerp_couleur(base, bord_fonce, bord_roussi * 0.78)
            base = lerp_couleur(base, (162, 118, 66), tache_ambree * 0.45)
            base = lerp_couleur(base, (104, 74, 46), tache_sombre * 0.55)

            delta = (grain - 0.5) * 18.0 + (fibre - 0.5) * 7.0
            c_papier = (
                max(0, min(255, int(base[0] + delta))),
                max(0, min(255, int(base[1] + delta * 0.9))),
                max(0, min(255, int(base[2] + delta * 0.75))),
            )

            # 3. Écriture manuscrite
            encre = densite_encre_texte(x - marge_gauche, y, zone_utile)
            if encre > 0.0:
                tremble_encre = 0.78 + 0.28 * hash_2d(x * 3, y * 5)
                intensite = min(1.0, encre * tremble_encre)
                encre_foncee = (36, 22, 14)
                encre_delavee = (92, 62, 38)
                couleur_encre = lerp_couleur(encre_delavee, encre_foncee, intensite)
                c_papier = lerp_couleur(c_papier, couleur_encre, intensite * 0.94)

            pixels[y][x] = c_papier

    # 4. Rouleau enroulé sur le bord droit
    y_haut_r = max(1, int(round(2.0 + 0.8 * math.sin(x_rouleau * 0.25))))
    y_bas_r = min(
        HAUTEUR_PX - 2, int(round(HAUTEUR_PX - 3.0 + 0.8 * math.cos(x_rouleau * 0.25)))
    )
    epaisseur_rouleau = 3
    for y in range(y_haut_r, y_bas_r + 1):
        for dx in range(epaisseur_rouleau):
            rx = x_rouleau + dx
            if 0 <= rx < LARGEUR:
                phase_cyl = dx / max(1, epaisseur_rouleau - 1)
                striation = 0.5 + 0.5 * math.sin(y * 1.4 - deroule * 18.0 + dx)
                c_cyl = lerp_couleur((224, 198, 152), (116, 78, 44), phase_cyl * 0.82)
                c_cyl = lerp_couleur(c_cyl, (168, 132, 88), striation * 0.28)
                pixels[y][rx] = c_cyl

    # Conversion en lignes demi-blocs "▀"
    lignes: list[str] = []
    for y in range(0, HAUTEUR_PX, 2):
        ligne = ""
        for x in range(LARGEUR):
            haut = pixels[y][x]
            bas = pixels[y + 1][x]
            ligne += fg(haut) + bg(bas) + "▀"
        lignes.append(ligne + RESET)

    # Bandeau discret en bas
    texte_affiche = legende[:LARGEUR]
    marge = max(0, (LARGEUR - len(texte_affiche)) // 2)
    bandeau = (
        bg((14, 11, 9))
        + " " * marge
        + fg((198, 176, 138))
        + texte_affiche
        + " " * max(0, LARGEUR - marge - len(texte_affiche))
        + RESET
    )
    lignes.append(bandeau)
    return lignes


def ease_parchemin(t: float) -> float:
    """Déroulé fluide avec léger ralentissement naturel à la fin."""
    t = max(0.0, min(1.0, t))
    return 1.0 - (1.0 - t) ** 2.4


def ascii_parchemin_manuscrit(duree_totale: float = 3.6) -> None:
    """Anime le déroulé progressif du parchemin manuscrit (~3,6 s)."""
    if not couleurs_disponibles():
        print(TEXTE_NOTE)
        time.sleep(duree_totale)
        return

    fps = 24
    nb_lignes = (HAUTEUR_PX // 2) + 1
    print()

    frames = max(1, int(duree_totale * fps))
    dt = duree_totale / frames

    for i in range(frames + 1):
        prog = ease_parchemin(i / frames)
        deroule = 0.08 + 0.92 * prog
        legende = f"« {TEXTE_NOTE} »" if i == frames else ""

        lignes = dessiner_parchemin(deroule, legende)
        if i > 0:
            print(f"\033[{nb_lignes}A", end="")
        print("\n".join(lignes))
        time.sleep(dt)

    print()


if __name__ == "__main__":
    ascii_parchemin_manuscrit()