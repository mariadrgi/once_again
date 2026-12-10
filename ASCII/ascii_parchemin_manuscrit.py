"""
ascii_parchemin_manuscrit : vieux parchemin qui se déroule progressivement
avec grain vieilli, bords roulés et écriture manuscrite (couleurs ANSI 24-bit).
"""

import math
import os
import sys
import time

LARGEUR = 74
HAUTEUR_PX = 34  # 17 lignes demi-blocs "▀" -> parchemin compact et fluide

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
# '.' = vide, '#' = trait d'encre plein, ':' = plein/léger, '+' = délié/fin de plume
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


def densite_encre_texte(px: int, py: int, largeur_parchemin: int) -> float:
    """
    Retourne une intensité d'encre [0.0 .. 1.0] pour un pixel (px, py)
    dans le repère du parchemin déroulé.
    Répartit la phrase sur deux lignes manuscrites centrées.
    """
    lignes_texte = ["La clé est sous", "le pot de fleur."]
    h_glyphe = 9
    interligne = 3
    bloc_h = len(lignes_texte) * h_glyphe + interligne
    top_y = (HAUTEUR_PX - bloc_h) // 2 + 1

    for idx_ligne, phrase in enumerate(lignes_texte):
        y0 = top_y + idx_ligne * (h_glyphe + interligne)
        if not (y0 <= py < y0 + h_glyphe):
            continue

        # Calcul de la largeur totale de la ligne en pixels
        espacement_lettre = 1
        largeur_ligne = 0
        for ch in phrase:
            g = GLYPHES.get(ch, GLYPHES[" "])
            largeur_ligne += len(g[0]) + espacement_lettre
        largeur_ligne -= espacement_lettre

        start_x = (largeur_parchemin - largeur_ligne) // 2
        if not (start_x <= px < start_x + largeur_ligne):
            continue

        cur_x = start_x
        for ch in phrase:
            g = GLYPHES.get(ch, GLYPHES[" "])
            w_ch = len(g[0])
            if cur_x <= px < cur_x + w_ch:
                # Légère ondulation manuscrite sur la ligne de base
                ondulation = math.sin(px * 0.14 + idx_ligne * 1.7) * 0.45
                gy = int(round((py - y0) - ondulation))
                gx = px - cur_x
                if 0 <= gy < h_glyphe and 0 <= gx < w_ch:
                    sym = g[gy][gx]
                    if sym == "#":
                        return 0.94
                    if sym == "+":
                        return 0.62
                    if sym == ".":
                        return 0.42
            cur_x += w_ch + espacement_lettre

    return 0.0


def dessiner_parchemin(deroule: float, legende: str) -> list[str]:
    """
    Dessine un parchemin qui se déroule de gauche à droite :
    - deroule dans [0.0 .. 1.0] contrôle l'avancée du rouleau
    - bords irréguliers, ombres portées, rouleau de papier à l'extrémité,
      grain de vélin, taches d'âge et encre ferrogallique/sépia.
    """
    fond_table = (22, 17, 14)
    ombre_table = (12, 9, 7)

    # Marge gauche fixe où s'accroche le bord du parchemin
    marge_gauche = 4
    marge_droite = 3
    zone_utile = LARGEUR - marge_gauche - marge_droite

    # Position x du rouleau qui se déroule
    x_rouleau = marge_gauche + int(round(deroule * zone_utile))
    x_rouleau = max(marge_gauche + 2, min(LARGEUR - marge_droite - 1, x_rouleau))

    pixels = [[fond_table for _ in range(LARGEUR)] for _ in range(HAUTEUR_PX)]

    # 1. Ombre portée sous le parchemin et sous le rouleau
    for y in range(HAUTEUR_PX):
        for x in range(marge_gauche + 1, x_rouleau + 3):
            if 0 <= x < LARGEUR and 0 <= y < HAUTEUR_PX:
                # Bord supérieur et inférieur irréguliers
                bord_haut = 2 + int(round(1.2 * math.sin(x * 0.27) + 0.8 * hash_2d(x, 11)))
                bord_bas = (
                    HAUTEUR_PX
                    - 3
                    - int(round(1.2 * math.cos(x * 0.23 + 0.9) + 0.8 * hash_2d(x, 29)))
                )
                if bord_haut + 1 <= y <= bord_bas + 2:
                    pixels[y][x] = ombre_table

    # 2. Surface du parchemin déroulé
    for x in range(marge_gauche, x_rouleau):
        # Ondulation naturelle des bords haut et bas
        vague_h = 1.15 * math.sin(x * 0.27) + 0.75 * math.cos(x * 0.61 + 0.4)
        vague_b = 1.15 * math.cos(x * 0.23 + 0.9) + 0.75 * math.sin(x * 0.53 - 0.5)
        y_haut = max(2, int(round(2.3 + vague_h)))
        y_bas = min(HAUTEUR_PX - 3, int(round(HAUTEUR_PX - 3.3 + vague_b)))

        # Légère courbure verticale du papier (plus clair au centre, plus chaud sur les bords)
        for y in range(y_haut, y_bas + 1):
            norm_y = (y - y_haut) / max(1, y_bas - y_haut)  # 0 en haut, 1 en bas
            dist_bord_y = min(norm_y, 1.0 - norm_y) * 2.0  # 0 sur le bord, 1 au centre

            # Distance au bord gauche (vieillissement / roussi) et au rouleau
            dist_gauche = max(0, x - marge_gauche)
            dist_rouleau = max(0, x_rouleau - 1 - x)
            bord_roussi = 1.0 - min(
                1.0, min(dist_bord_y * 1.35, dist_gauche / 4.0, dist_rouleau / 3.0)
            )

            # Grain fin + fibres + taches d'âge
            grain = hash_2d(x, y)
            fibre = 0.5 + 0.5 * math.sin(x * 0.8 + y * 2.3 + grain * 4.0)
            tache_ambrée = max(0.0, (hash_2d(x // 4, y // 3) - 0.68) * 3.1)
            tache_sombre = max(0.0, (hash_2d(x // 2 + 19, y // 2 + 7) - 0.86) * 6.5)

            # Palette parchemin vieilli (ivoire chaud -> parchemin doré -> bord roussi brun)
            ivoire_clair = (232, 212, 172)
            parchemin_moyen = (206, 178, 132)
            bord_fonce = (138, 98, 58)

            base = lerp_couleur(parchemin_moyen, ivoire_clair, 0.35 + 0.65 * dist_bord_y)
            base = lerp_couleur(base, bord_fonce, bord_roussi * 0.78)
            base = lerp_couleur(base, (162, 118, 66), tache_ambrée * 0.45)
            base = lerp_couleur(base, (104, 74, 46), tache_sombre * 0.55)

            # Micro-variation du grain et des fibres
            delta = (grain - 0.5) * 18.0 + (fibre - 0.5) * 7.0
            c_papier = (
                max(0, min(255, int(base[0] + delta))),
                max(0, min(255, int(base[1] + delta * 0.9))),
                max(0, min(255, int(base[2] + delta * 0.75))),
            )

            # 3. Écriture manuscrite (encre brune / ferrogallique légèrement usée)
            encre = densite_encre_texte(x - marge_gauche, y, zone_utile)
            if encre > 0.0:
                # Légère irrégularité d'encrage pour un rendu plume/calame authentique
                tremble_encre = 0.78 + 0.28 * hash_2d(x * 3, y * 5)
                intensite = min(1.0, encre * tremble_encre)
                encre_foncee = (36, 22, 14)
                encre_delavee = (92, 62, 38)
                couleur_encre = lerp_couleur(encre_delavee, encre_foncee, intensite)
                c_papier = lerp_couleur(c_papier, couleur_encre, intensite * 0.94)

            pixels[y][x] = c_papier

    # 4. Rouleau enroulé sur le bord droit (cylindre de papier qui tourne pendant le déroulé)
    y_haut_r = max(1, int(round(2.0 + 0.8 * math.sin(x_rouleau * 0.25))))
    y_bas_r = min(HAUTEUR_PX - 2, int(round(HAUTEUR_PX - 3.0 + 0.8 * math.cos(x_rouleau * 0.25))))
    epaisseur_rouleau = 3
    for y in range(y_haut_r, y_bas_r + 1):
        for dx in range(epaisseur_rouleau):
            rx = x_rouleau + dx
            if 0 <= rx < LARGEUR:
                # Shading cylindrique + stries de rotation
                phase_cyl = (dx / max(1, epaisseur_rouleau - 1))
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
        # Démarre avec un tout petit bord déjà roulé (0.08) jusqu'à 1.0
        deroule = 0.08 + 0.92 * prog
        if i < frames:
            legende = "déroulage du parchemin..."
        else:
            legende = f'« {TEXTE_NOTE} »'

        lignes = dessiner_parchemin(deroule, legende)
        if i > 0:
            print(f"\033[{nb_lignes}A", end="")
        print("\n".join(lignes))
        time.sleep(dt)

    print()


if __name__ == "__main__":
    ascii_parchemin_manuscrit()