"""
ascii_gameover : écran GAME OVER du moteur : crâne en pixel art + texte "GAME OVER" qui se révèle.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import random
import sys
import time

# Couleurs (R, V, B) : fond sombre, rouge sang, bordeaux/ombre, os blanc cassé
PALETTE_MORT = [(12, 6, 8), (215, 30, 45), (110, 14, 22), (225, 215, 205)]

# Crâne réaliste (72 colonnes x 44 lignes -> 22 lignes demi-blocs "▀") :
# 0 = fond sombre, 1 = contour/reflet rouge sang, 2 = ombres profondes, 3 = os
CRANE_MORT = [
    "000000000000000000000000111111111111111111111111000000000000000000000000",
    "000000000000000000011113333333333333333333333333331111000000000000000000",
    "000000000000000111333333333333333333333333333333333333111000000000000000",
    "000000000000011333333333333333333333333333333333333333333311000000000000",
    "000000000001133333333333333333333333333333333333333333333333110000000000",
    "000000000013333333333333333333333333333333333333333333333333331000000000",
    "000000000133333333333333333333333333333333333333333333333333333100000000",
    "000000001333333333333333333333333333333333333333333333333333333310000000",
    "000000001333333333333333333333333333333333333333333333333333333310000000",
    "000000001333333333333333333333333333333333333333333333333333333310000000",
    "000000001333333333333333333333333333333333333333333333333333333310000000",
    "000000001333333333333333333333333333333333333333333333333333333310000000",
    "000000001333333333333333333333333333333333333333333333333333333310000000",
    "000000001333333333333333333333333333333333333333333333333333333310000000",
    "000000001333333333333333333333333333333333333333333333333333333310000000",
    "000000000133333333222222222223333333333333322222222222333333333100000000",
    "000000000133333322211111111122233333333332221111111112223333333100000000",
    "000000000013333222110000000011222333333322211000000001122233331000000000",
    "000000000013333221100000000001122233333222110000000000112233331000000000",
    "000000000013333221100000000001122233333222110000000000112233331000000000",
    "000000000013333221100000000011222333333222110000000001122333310000000000",
    "000000000001333222110000000112223332223332221100000001122233310000000000",
    "000000000001333322211111111222333221112233322211111112223333100000000000",
    "000000000000133332222222222233333221001223333222222222223333100000000000",
    "000000000000013333333333333333332210000122333333333333333331000000000000",
    "000000000000001333333333333333332210000122333333333333333310000000000000",
    "000000000000000133333333333333333222112223333333333333333100000000000000",
    "000000000000000013333333333333333333333333333333333333331000000000000000",
    "000000000000000013333333333333333333333333333333333333331000000000000000",
    "000000000000000001333333333333333333333333333333333333310000000000000000",
    "000000000000000000133333333333333333333333333333333333100000000000000000",
    "000000000000000000011333333333333333333333333333333311000000000000000000",
    "000000000000000000001133333333333333333333333333333311000000000000000000",
    "000000000000000000000113332233223322332233223322333311000000000000000000",
    "000000000000000000000113332200220022002200220022333311000000000000000000",
    "000000000000000000000113332200220022002200220022333311000000000000000000",
    "000000000000000000000113333333333333333333333333333311000000000000000000",
    "000000000000000000000111333333333333333333333333333111000000000000000000",
    "000000000000000000000011133333333333333333333333331110000000000000000000",
    "000000000000000000000000113333333333333333333333110000000000000000000000",
    "000000000000000000000000001133333333333333333311000000000000000000000000",
    "000000000000000000000000000011111111111111111100000000000000000000000000",
]

# Police 5 x 7 pour les lettres de TU ES MORT
POLICE = {
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "S": [".###.", "#...#", "#....", ".###.", "....#", "#...#", ".###."],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
}

FOND_TEXTE = PALETTE_MORT[0]
DEGRADE_TEXTE = [
    PALETTE_MORT[3],  # blanc cassé
    PALETTE_MORT[1],  # rouge sang
    PALETTE_MORT[2],  # bordeaux
    (85, 10, 18),  # rouge sombre
]
COULEUR_BRUIT = (75, 12, 18)
SIGNES = "#@$%&*+!"

VERSION_SIMPLE = """
  #####  #   #     #####   ###      #   #   ###   ####   #####
    #    #   #     #      #         ## ##  #   #  #   #    #
    #    #   #     ####    ###      # # #  #   #  ####     #
    #    #   #     #          #     #   #  #   #  #  #     #
    #     ###      #####   ###      #   #   ###   #   #    #
"""


def couleurs_disponibles() -> bool:
    """True si le terminal gère les couleurs ANSI."""
    res = False
    if not os.environ.get("NO_COLOR") and sys.stdout.isatty():
        if os.name == "nt":
            os.system("")
        res = True
    return res


def fg(c: tuple) -> str:
    return f"\033[38;2;{c[0]};{c[1]};{c[2]}m"


def bg(c: tuple) -> str:
    return f"\033[48;2;{c[0]};{c[1]};{c[2]}m"


RESET = "\033[0m"


def afficher_crane(duree: float = 1.2) -> None:
    """Dessine le crâne ligne par ligne sur une durée donnée (défaut : 1,2 s)."""
    largeur = len(CRANE_MORT[0])
    nb_lignes = len(CRANE_MORT) // 2
    delai = duree / nb_lignes
    for y in range(0, len(CRANE_MORT), 2):
        haut = CRANE_MORT[y]
        bas = CRANE_MORT[y + 1]
        ligne = ""
        for x in range(largeur):
            ligne += (
                fg(PALETTE_MORT[int(haut[x])])
                + bg(PALETTE_MORT[int(bas[x])])
                + "▀"
            )
        print(ligne + RESET)
        time.sleep(delai)


def ligne_vide(largeur: int) -> list:
    return [False for _ in range(largeur)]


def grille_texte(largeur: int) -> list:
    """Retourne la grille des cases pleines (True) de TU ES / MORT, centrée."""
    res = [ligne_vide(largeur)]
    for mot in ["TU ES", "MORT"]:
        for rang in range(7):
            motif = ""
            for i, ch in enumerate(mot):
                if i > 0:
                    motif += "."
                if ch == " ":
                    motif += ".."
                else:
                    motif += POLICE[ch][rang]
            large = "".join(c * 3 for c in motif)
            marge = max(0, (largeur - len(large)) // 2)
            large = "." * marge + large
            ligne = [x < len(large) and large[x] == "#" for x in range(largeur)]
            res.append(ligne)
        res.append(ligne_vide(largeur))
    return res


def image_texte(
    grille: list, signes: list, seuils: list, progression: float
) -> list:
    """Construit une image de TU ES MORT ; progression va de 0 (bruit) à 1 (révélé)."""
    res = []
    nb_couleurs = len(DEGRADE_TEXTE)
    for y in range(len(grille)):
        couleur = DEGRADE_TEXTE[
            min(y * nb_couleurs // len(grille), nb_couleurs - 1)
        ]
        ligne = bg(FOND_TEXTE)
        for x in range(len(grille[y])):
            plein = grille[y][x]
            if plein and seuils[y][x] <= progression:
                ligne += fg(couleur) + signes[y][x]
            elif plein or random.random() > progression + 0.35:
                ligne += fg(COULEUR_BRUIT) + random.choice(SIGNES)
            else:
                ligne += " "
        res.append(ligne + RESET)
    return res


def afficher_texte(
    largeur: int, duree_revelation: float = 2.4, duree_pulsation: float = 1.4
) -> None:
    """Fait apparaître TU ES MORT au milieu du bruit puis marque un léger battement."""
    grille = grille_texte(largeur)
    signes = []
    seuils = []
    for y in range(len(grille)):
        ligne_signes = []
        ligne_seuils = []
        for x in range(len(grille[y])):
            ligne_signes.append(random.choice(SIGNES))
            ligne_seuils.append(random.random() * 0.85 + (y / len(grille)) * 0.15)
        signes.append(ligne_signes)
        seuils.append(ligne_seuils)

    etapes = 24
    delai_etape = duree_revelation / etapes
    for etape in range(etapes + 1):
        lignes = image_texte(grille, signes, seuils, etape / etapes)
        if etape > 0:
            print(f"\033[{len(lignes)}A", end="")
        print("\n".join(lignes))
        time.sleep(delai_etape)

    cycles = 2
    pas_cycle = duree_pulsation / (cycles * 3)
    for _ in range(cycles):
        time.sleep(pas_cycle)
        lignes_sombre = [
            bg(FOND_TEXTE)
            + fg((110, 15, 22))
            + "".join("#" if grille[y][x] else " " for x in range(largeur))
            + RESET
            for y in range(len(grille))
        ]
        print(f"\033[{len(lignes_sombre)}A", end="")
        print("\n".join(lignes_sombre))
        time.sleep(pas_cycle)
        lignes_claires = image_texte(grille, signes, seuils, 1.0)
        print(f"\033[{len(lignes_claires)}A", end="")
        print("\n".join(lignes_claires))
        time.sleep(pas_cycle)


def ascii_dead() -> None:
    """Affiche l'écran de mort complet (~5 s) ou la version simple sans ANSI."""
    if couleurs_disponibles():
        print()
        afficher_crane(duree=1.2)
        afficher_texte(len(CRANE_MORT[0]), duree_revelation=2.4, duree_pulsation=1.4)
        print()
    else:
        print(VERSION_SIMPLE)
        time.sleep(5.0)


if __name__ == "__main__":
    ascii_dead()