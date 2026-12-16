""" ATTENTION : 100 % FAIT PAR IA """


import math
import os
import sys
import time

# Couleurs ANSI 24 bits
def fg(r: int, g: int, b: int) -> str:
    return f"\033[38;2;{r};{g};{b}m"

RESET = "\033[0m"
CUIVRE = fg(218, 118, 74)
CUIVRE_CLAIR = fg(245, 155, 105)
OR_NORDIQUE = fg(235, 185, 70)
OR_CLAIR = fg(255, 220, 115)
ARGENT = fg(190, 202, 214)
ARGENT_CLAIR = fg(230, 240, 250)
COMPTEUR_COL = fg(120, 215, 175)
COMPTEUR_ACTIF = fg(180, 255, 215)
DIM = fg(110, 120, 135)

# Définition des 8 pièces : (libellé, cible_compteur, famille_couleur, motif_lignes)
PIECES = [
    {
        "cible": 1,
        "couleur": CUIVRE,
        "eclat": CUIVRE_CLAIR,
        "lignes": [
            "   .-.   ",
            "  ( 1 )  ",
            "   '-'   ",
        ],
    },
    {
        "cible": 2,
        "couleur": CUIVRE,
        "eclat": CUIVRE_CLAIR,
        "lignes": [
            "   .-.   ",
            "  ( 2 )  ",
            "   '-'   ",
        ],
    },
    {
        "cible": 1,
        "couleur": CUIVRE,
        "eclat": CUIVRE_CLAIR,
        "lignes": [
            "  .-----.  ",
            " /   5   \\ ",
            " \\       / ",
            "  '-----'  ",
        ],
    },
    {
        "cible": 2,
        "couleur": OR_NORDIQUE,
        "eclat": OR_CLAIR,
        "lignes": [
            "  .-------.  ",
            " /   10c   \\ ",
            " \\         / ",
            "  '-------'  ",
        ],
    },
    {
        "cible": 3,
        "couleur": OR_NORDIQUE,
        "eclat": OR_CLAIR,
        "lignes": [
            "  .---------.  ",
            " /    20c    \\ ",
            " \\           / ",
            "  '---------'  ",
        ],
    },
    {
        "cible": 1,
        "couleur": OR_NORDIQUE,
        "eclat": OR_CLAIR,
        "lignes": [
            "  .---------.  ",
            " /    50c    \\ ",
            " \\           / ",
            "  '---------'  ",
        ],
    },
    {
        "cible": 2,
        "couleur": ARGENT,
        "eclat": ARGENT_CLAIR,
        "lignes": [
            "  .===========.  ",
            " // .-------. \\\\ ",
            " || |  1 €  | || ",
            " \\\\ '-------' // ",
            "  '==========='  ",
        ],
    },
    {
        "cible": 3,
        "couleur": ARGENT,
        "eclat": ARGENT_CLAIR,
        "lignes": [
            "  .===========.  ",
            " // .-------. \\\\ ",
            " || |  2 €  | || ",
            " \\\\ '-------' // ",
            "  '==========='  ",
        ],
    },
]


def couleurs_disponibles() -> bool:
    if os.environ.get("NO_COLOR") or not sys.stdout.isatty():
        return False
    if os.name == "nt":
        os.system("")
    return True


def formater_bloc_piece(piece: dict, compteur: int, temps: float, index: int) -> list[str]:
    """Construit les lignes d'une pièce avec son compteur 'N x ' devant la ligne centrale."""
    hauteur = len(piece["lignes"])
    largeur_piece = max(len(l) for l in piece["lignes"])
    prefixe_actif = f"{compteur} x "
    largeur_prefixe = len(prefixe_actif)
    ligne_centrale = hauteur // 2

    # Vague lumineuse qui traverse les pièces en boucle
    onde = 0.5 + 0.5 * math.sin(temps * 4.0 - index * 0.85)
    col_piece = piece["eclat"] if onde > 0.72 else piece["couleur"]

    est_en_cours = compteur < piece["cible"]
    col_comp = COMPTEUR_ACTIF if est_en_cours else COMPTEUR_COL

    sortie = []
    for i, ligne in enumerate(piece["lignes"]):
        ligne_pad = ligne.ljust(largeur_piece)
        if i == ligne_centrale:
            prefixe = f"{col_comp}{prefixe_actif}{RESET}"
        else:
            prefixe = " " * largeur_prefixe
        sortie.append(f"{prefixe}{col_piece}{ligne_pad}{RESET}")
    return sortie


def assembler_rangee(pieces_slice: list[dict], compteurs: list[int], temps: float, offset_idx: int) -> list[str]:
    """Assemble horizontalement un groupe de pièces sur plusieurs lignes."""
    blocs = [
        formater_bloc_piece(p, compteurs[offset_idx + i], temps, offset_idx + i)
        for i, p in enumerate(pieces_slice)
    ]
    hauteur_max = max(len(b) for b in blocs)
    largeurs_blocs = [
        len(f"{compteurs[offset_idx + i]} x ") + max(len(l) for l in p["lignes"])
        for i, p in enumerate(pieces_slice)
    ]

    lignes_finales = []
    for y in range(hauteur_max):
        morceaux = []
        for idx_b, bloc in enumerate(blocs):
            # Aligne les pièces plus courtes vers le bas de la rangée
            decalage_y = hauteur_max - len(bloc)
            if y >= decalage_y:
                morceaux.append(bloc[y - decalage_y])
            else:
                morceaux.append(" " * largeurs_blocs[idx_b])
        lignes_finales.append("   ".join(morceaux))
    return lignes_finales


def animer_pieces_euro(duree: float = 4.0, fps: float = 20.0) -> None:
    intervalle = 1.0 / fps
    debut = time.perf_counter()

    sys.stdout.write("\033[?25l\033[2J")
    sys.stdout.flush()

    try:
        while True:
            maintenant = time.perf_counter()
            temps = maintenant - debut
            if temps >= duree:
                break

            # Progression du compteur de 0 jusqu'à la cible de chaque pièce
            progression = min(1.0, temps / (duree * 0.65))
            compteurs = [
                min(p["cible"], max(1 if progression > 0.15 else 0, int(round(p["cible"] * progression))))
                for p in PIECES
            ]

            rangee_1 = assembler_rangee(PIECES[:4], compteurs, temps, 0)
            rangee_2 = assembler_rangee(PIECES[4:], compteurs, temps, 4)

            cadre = [""] + rangee_1 + ["", ""] + rangee_2 + [""]
            sys.stdout.write("\033[H" + "\n".join(cadre) + "\n")
            sys.stdout.flush()

            reste = intervalle - (time.perf_counter() - maintenant)
            if reste > 0:
                time.sleep(reste)
    finally:
        sys.stdout.write("\033[?25h\n")
        sys.stdout.flush()


if __name__ == "__main__":
    if couleurs_disponibles():
        animer_pieces_euro(duree=4.0, fps=20.0)
    else:
        print("")