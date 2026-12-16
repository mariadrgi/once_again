import os
import sys
import time
import math
import random

RESET = "\033[0m"
CLEAR = "\033[2J\033[H"
HIDE = "\033[?25l"
SHOW = "\033[?25h"

# Palette effrayante (sang, braise, os, abysse)
SANG = (185, 18, 28)
CRAMOISI = (235, 45, 55)
BRAISE = (120, 12, 18)
OMBRE = (65, 65, 80)
OS = (235, 228, 220)

MESSAGE = "TU AS SURVECU A ONCE AGAIN !"
SOUS_TITRE = "LA BOUCLE EST ENFIN BRISEE... OU PAS ?"

# Police ASCII haute (5 lignes par caractere) pour le titre court
BANNIERE_TITRE = [
    "██╗   ██╗██╗ ██████╗████████╗ ██████╗ ██╗██████╗ ███████╗",
    "██║   ██║██║██╔════╝╚══██╔══╝██╔═══██╗██║██╔══██╗██╔════╝",
    "██║   ██║██║██║        ██║   ██║   ██║██║██████╔╝█████╗  ",
    "╚██╗ ██╔╝██║██║        ██║   ██║   ██║██║██╔══██╗██╔══╝  ",
    " ╚████╔╝ ██║╚██████╗   ██║   ╚██████╔╝██║██║  ██║███████╗",
    "  ╚═══╝  ╚═╝ ╚═════╝   ╚═╝    ╚═════╝ ╚═╝╚═╝  ╚═╝╚══════╝",
]

GLYPHS_GLITCH = ["#", "%", "&", "?", "!", "/", "\\", "|", "~", "§", "¤", "†", "‡"]
PLUIE_CHARS = ["|", ":", ".", "!", "†", ";", "░"]


def fg(c):
    return f"\033[38;2;{c[0]};{c[1]};{c[2]}m"


def bg(c):
    return f"\033[48;2;{c[0]};{c[1]};{c[2]}m"


def glitcher_chaine(texte, intensite):
    """Remplace aleatoirement certains caracteres selon l'intensite (0.0 a 1.0)."""
    out = []
    for ch in texte:
        if ch != " " and random.random() < intensite:
            out.append(random.choice(GLYPHS_GLITCH))
        else:
            out.append(ch)
    return "".join(out)


def afficher_victoire():
    try:
        largeur = min(os.get_terminal_size().columns, 100)
    except OSError:
        largeur = 80

    largeur = max(largeur, 64)
    hauteur = 28

    if not sys.stdout.isatty() or "NO_COLOR" in os.environ:
        print("\n" + "!" * 54)
        print("V I C T O I R E".center(54))
        print(MESSAGE.center(54))
        print(SOUS_TITRE.center(54))
        print("!" * 54)
        return

    # Gouttes / cendres qui tombent dans l'ombre
    gouttes = [
        [random.randrange(largeur), random.uniform(0, hauteur), random.uniform(0.5, 1.8), random.choice(PLUIE_CHARS)]
        for _ in range(55)
    ]

    # Deux "yeux" qui s'ouvrent et clignotent dans l'obscurite
    oeil_gauche_x = max(4, largeur // 2 - 22)
    oeil_droit_x = min(largeur - 5, largeur // 2 + 22)
    oeil_y = 3

    debut = time.time()
    duree = 6.5

    try:
        sys.stdout.write(HIDE)
        sys.stdout.flush()

        while True:
            t = time.time() - debut
            if t >= duree:
                break

            progression = min(t / 4.2, 1.0)
            grille = [[" "] * largeur for _ in range(hauteur)]
            couleurs = [[SANG] * largeur for _ in range(hauteur)]

            # Secousse horizontale legere lors des sursauts
            secousse = 0
            if random.random() < 0.14 + 0.15 * progression:
                secousse = random.choice([-1, 0, 1])

            # Mise a jour et dessin des gouttes / cendres
            for g in gouttes:
                gx, gy, vitesse, sym = g
                gy += vitesse
                if gy >= hauteur:
                    gy = 0.0
                    gx = random.randrange(largeur)
                    sym = random.choice(PLUIE_CHARS)
                g[0], g[1], g[3] = gx, gy, sym

                ix = (int(gx) + secousse) % largeur
                iy = int(gy)
                if 0 <= iy < hauteur:
                    grille[iy][ix] = sym
                    couleurs[iy][ix] = BRAISE if sym in [".", ":", "░"] else SANG

            # Yeux rouges qui observent en haut
            if t > 0.6:
                clignote = (int(t * 7) % 11 == 0)
                for ox in (oeil_gauche_x, oeil_droit_x):
                    if 1 <= ox < largeur - 1 and 0 <= oeil_y < hauteur:
                        if clignote:
                            grille[oeil_y][ox] = "-"
                            couleurs[oeil_y][ox] = BRAISE
                        else:
                            grille[oeil_y - 1][ox] = "v"
                            grille[oeil_y + 1][ox] = "^"
                            grille[oeil_y][ox - 1] = "("
                            grille[oeil_y][ox + 1] = ")"
                            grille[oeil_y][ox] = "*"
                            couleurs[oeil_y - 1][ox] = SANG
                            couleurs[oeil_y + 1][ox] = SANG
                            couleurs[oeil_y][ox - 1] = CRAMOISI
                            couleurs[oeil_y][ox + 1] = CRAMOISI
                            couleurs[oeil_y][ox] = OS

            # Banniere ASCII grand format (lignes 6 a 11)
            if progression >= 0.12:
                visibilite_banniere = min((progression - 0.12) / 0.35, 1.0)
                for idx, ligne_art in enumerate(BANNIERE_TITRE):
                    y = 6 + idx
                    if y >= hauteur:
                        continue
                    ligne_glitchee = glitcher_chaine(
                        ligne_art,
                        intensite=0.04 + 0.16 * math.sin(t * 9 + idx) ** 2
                    )
                    nb_cols = int(len(ligne_glitchee) * visibilite_banniere)
                    start_x = max(0, (largeur - len(ligne_glitchee)) // 2) + secousse

                    for i in range(nb_cols):
                        x = start_x + i
                        if 0 <= x < largeur:
                            ch = ligne_glitchee[i]
                            if ch != " ":
                                grille[y][x] = ch
                                if ch in GLYPHS_GLITCH:
                                    couleurs[y][x] = OS
                                elif idx in (0, 5):
                                    couleurs[y][x] = CRAMOISI
                                else:
                                    couleurs[y][x] = SANG

            # Message principal (ligne 14) avec apparition progressive + glitch
            if progression >= 0.42:
                prog_msg = min((progression - 0.42) / 0.35, 1.0)
                nb_chars = int(len(MESSAGE) * prog_msg)
                partie_msg = glitcher_chaine(
                    MESSAGE[:nb_chars],
                    intensite=0.05 + 0.12 * (1.0 if random.random() < 0.25 else 0.0)
                )
                start_m = max(0, (largeur - len(MESSAGE)) // 2) + secousse
                y_m = 14
                for i, ch in enumerate(partie_msg):
                    x = start_m + i
                    if 0 <= x < largeur and ch != " ":
                        grille[y_m][x] = ch
                        couleurs[y_m][x] = OS if ch in GLYPHS_GLITCH else CRAMOISI

            # Sous-titre inquietant (ligne 17)
            if progression >= 0.72:
                prog_sub = min((progression - 0.72) / 0.28, 1.0)
                nb_sub = int(len(SOUS_TITRE) * prog_sub)
                partie_sub = glitcher_chaine(SOUS_TITRE[:nb_sub], intensite=0.07)
                start_s = max(0, (largeur - len(SOUS_TITRE)) // 2) - secousse
                y_s = 17
                for i, ch in enumerate(partie_sub):
                    x = start_s + i
                    if 0 <= x < largeur and ch != " ":
                        grille[y_s][x] = ch
                        couleurs[y_s][x] = SANG if ch not in GLYPHS_GLITCH else OS

            # Bordure crantee qui se referme lentement sur les bords
            epaisseur = int(progression * 2)
            if epaisseur >= 1:
                for x in range(largeur):
                    sym_h = "^" if x % 2 == 0 else "v"
                    grille[0][x] = sym_h
                    couleurs[0][x] = BRAISE
                    grille[hauteur - 1][x] = "v" if x % 2 == 0 else "^"
                    couleurs[hauteur - 1][x] = BRAISE

            # Assemblage d'une seule trame pour limiter le clignotement
            buf = [CLEAR]
            for y in range(hauteur):
                line_parts = []
                last_col = None
                for x in range(largeur):
                    col = couleurs[y][x]
                    if col != last_col:
                        line_parts.append(fg(col))
                        last_col = col
                    line_parts.append(grille[y][x])
                line_parts.append(RESET)
                buf.append("".join(line_parts))

            sys.stdout.write("\n".join(buf))
            sys.stdout.flush()
            time.sleep(0.08)

        # Ecran final fixe avec sursaut de fin
        msg_final = glitcher_chaine(MESSAGE, intensite=0.06)
        sub_final = glitcher_chaine(SOUS_TITRE, intensite=0.10)

        sys.stdout.write(CLEAR)
        sys.stdout.write("\n" * 6)
        sys.stdout.write(fg(CRAMOISI))
        for ligne_art in BANNIERE_TITRE:
            sys.stdout.write(ligne_art.center(largeur) + "\n")
        sys.stdout.write("\n")
        sys.stdout.write(fg(OS) + msg_final.center(largeur) + "\n\n")
        sys.stdout.write(fg(SANG) + sub_final.center(largeur) + "\n")
        sys.stdout.write(RESET)
        sys.stdout.flush()
        time.sleep(1.0)

    finally:
        sys.stdout.write(RESET + SHOW)
        sys.stdout.flush()


if __name__ == "__main__":
    afficher_victoire()