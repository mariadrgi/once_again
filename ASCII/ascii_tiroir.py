""" ATTENTION : 100 % FAIT PAR IA """


"""
ascii_tiroir_qui_souvre : animation ANSI demi-blocs "▀" (sans texte) :
un meuble sombre dans une pénombre inquiétante dont un tiroir glisse vers l'avant,
révélant son intérieur profond, une lueur rouge sang / os et de petits objets.
"""

import math
import os
import random
import sys
import time

# Palette sombre et contrastée (cohérente avec la scène précédente)
FOND_ABIME = (10, 5, 7)
BOIS_SOMBRE = (24, 12, 15)
BOIS_MOYEN = (56, 22, 26)
BOIS_CLAIR = (98, 38, 42)
ROUGE_SANG = (220, 28, 42)
BORDEAUX = (105, 12, 20)
ROUGE_PROFOND = (58, 7, 12)
OS_CLAIR = (228, 220, 210)
LUEUR_COEUR = (255, 225, 195)
METAL_SOMBRE = (42, 36, 40)
METAL_REFLET = (155, 145, 148)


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


def ease_tiroir(t: float) -> float:
    """Glissement fluide avec léger frottement au départ et arrêt net en butée."""
    t = max(0.0, min(1.0, t))
    if t < 0.15:
        # Micro-ressaut initial du tiroir qui se débloque
        return (t / 0.15) ** 2 * 0.04
    u = (t - 0.15) / 0.85
    return 0.04 + 0.96 * (1.0 - (1.0 - u) ** 2.6)


def rendre_tiroir(
    temps: float,
    duree: float,
    largeur: int,
    hauteur_lignes_ansi: int,
    rng: random.Random,
) -> list[str]:
    h_px = hauteur_lignes_ansi * 2
    prog_brut = min(1.0, max(0.0, temps / max(0.001, duree)))
    ouverture = ease_tiroir(prog_brut)

    # Légère vibration mécanique lorsque le tiroir coulisse
    en_mouvement = 0.0 < prog_brut < 0.96
    sec_y = int(round(math.sin(temps * 52.0) * (0.65 if en_mouvement else 0.0)))
    sec_x = int(round(math.cos(temps * 39.0) * (0.35 if en_mouvement else 0.0)))

    pixels = [[FOND_ABIME for _ in range(largeur)] for _ in range(h_px)]

    # 1. Pénombre murale et halo rouge / cendres derrière le meuble
    cx = largeur * 0.5
    cy = h_px * 0.52
    for y in range(h_px):
        for x in range(largeur):
            dx = (x - cx) / max(1.0, largeur * 0.5)
            dy = (y - cy) / max(1.0, h_px * 0.5)
            dist = math.sqrt(dx * dx + dy * dy)
            grain = rng.random() * 0.04
            col = melanger(FOND_ABIME, ROUGE_PROFOND, max(0.0, 0.28 - dist * 0.25) + grain)
            pixels[y][x] = col

    # 2. Corps du meuble / commode (fixe, en arrière-plan)
    meuble_l = int(largeur * 0.22)
    meuble_r = int(largeur * 0.78)
    meuble_t = int(h_px * 0.20)
    meuble_b = int(h_px * 0.84)

    for y in range(meuble_t, meuble_b + 1):
        for x in range(meuble_l, meuble_r + 1):
            bord_g = x - meuble_l
            bord_d = meuble_r - x
            bord_h = y - meuble_t
            bord_b = meuble_b - y
            bord_min = min(bord_g, bord_d, bord_h, bord_b)

            # Veines de bois sombres
            veine = 0.5 + 0.5 * math.sin(x * 0.35 + y * 0.12)
            col = melanger(BOIS_SOMBRE, BOIS_MOYEN, 0.25 + 0.35 * veine)

            # Liseré bordeaux / rouge discret sur les arêtes
            if bord_min == 0:
                col = melanger(col, ROUGE_SANG, 0.45)
            elif bord_min == 1:
                col = melanger(col, BORDEAUX, 0.4)

            # Cavité du tiroir qui s'ouvre vers le bas / l'avant
            tiroir_t = meuble_t + int((meuble_b - meuble_t) * 0.44)
            tiroir_b = meuble_t + int((meuble_b - meuble_t) * 0.78)
            tiroir_l = meuble_l + max(2, int((meuble_r - meuble_l) * 0.07))
            tiroir_r = meuble_r - max(2, int((meuble_r - meuble_l) * 0.07))

            if tiroir_l <= x <= tiroir_r and tiroir_t <= y <= tiroir_b:
                # Fond sombre de la cavité du meuble
                col = FOND_ABIME

            pixels[y][x] = col

    # 3. Tiroir qui glisse vers l'avant (vers le bas en vue 3/4 plongeante) et s'élargit légèrement
    tiroir_t_base = meuble_t + int((meuble_b - meuble_t) * 0.44)
    tiroir_h = max(4, int((meuble_b - meuble_t) * 0.32))
    tiroir_l_base = meuble_l + max(2, int((meuble_r - meuble_l) * 0.07))
    tiroir_r_base = meuble_r - max(2, int((meuble_r - meuble_l) * 0.07))

    decalage_y = int(round(ouverture * (h_px * 0.17))) + (sec_y if ouverture > 0.02 else 0)
    decalage_x = int(round(ouverture * (largeur * 0.035))) + (sec_x if ouverture > 0.02 else 0)

    t_top = tiroir_t_base + decalage_y
    t_bot = t_top + tiroir_h
    t_left = tiroir_l_base - decalage_x
    t_right = tiroir_r_base + decalage_x

    # Intérieur du tiroir révélé entre le fond de la cavité et le haut de la façade du tiroir
    if ouverture > 0.02:
        fond_prof = max(t_top, tiroir_t_base)
        for y in range(fond_prof, min(h_px - 1, t_bot)):
            prof = (y - fond_prof) / max(1, t_bot - fond_prof)
            for x in range(max(1, t_left + 1), min(largeur - 1, t_right)):
                # Parois latérales du tiroir
                paroi_g = x - (t_left + 1)
                paroi_d = (t_right - 1) - x
                if paroi_g < 2 or paroi_d < 2:
                    c_int = melanger(BOIS_MOYEN, BOIS_CLAIR, 0.45 * ouverture)
                else:
                    # Fond du tiroir avec lueur rouge sang / os qui se dévoile
                    lueur = max(0.0, ouverture - 0.15) * (1.0 - abs((x - cx) / max(1.0, (t_right - t_left) * 0.5)))
                    c_int = melanger(FOND_ABIME, ROUGE_PROFOND, 0.45 + 0.45 * prof)
                    c_int = melanger(c_int, ROUGE_SANG, lueur * 0.55)

                    # Petits objets / éclats d'os dans le tiroir dès qu'il s'ouvre assez
                    if ouverture > 0.32 and prof > 0.25:
                        # Fragment osseux central-gauche
                        if abs(x - (cx - (t_right - t_left) * 0.14)) <= 1 and abs(y - (fond_prof + tiroir_h * 0.42)) <= 0:
                            c_int = melanger(OS_CLAIR, LUEUR_COEUR, min(1.0, ouverture))
                        # Lame / clé métallique à droite
                        if abs(x - (cx + (t_right - t_left) * 0.16)) <= 2 and abs(y - (fond_prof + tiroir_h * 0.55)) <= 0:
                            c_int = melanger(METAL_SOMBRE, METAL_REFLET, 0.75)

                pixels[y][x] = c_int

    # Façade avant du tiroir (panneau supérieur, face avant, poignée)
    ep_face = max(3, int(tiroir_h * 0.46))
    face_top = max(0, t_bot - ep_face)
    for y in range(face_top, min(h_px, t_bot + 1)):
        for x in range(max(0, t_left), min(largeur, t_right + 1)):
            rel_y = (y - face_top) / max(1, t_bot - face_top)
            veine = 0.5 + 0.5 * math.sin(x * 0.42 + y * 0.9)
            c_face = melanger(BOIS_MOYEN, BOIS_CLAIR, 0.3 + 0.5 * veine)

            # Arête supérieure éclairée par la lueur intérieure
            if y == face_top:
                c_face = melanger(c_face, ROUGE_SANG, 0.35 + 0.5 * ouverture)
            elif y == t_bot:
                c_face = melanger(c_face, FOND_ABIME, 0.65)
            elif x in (t_left, t_right):
                c_face = melanger(c_face, BORDEAUX, 0.5)

            pixels[y][x] = c_face

    # Poignée métallique centrée sur la façade du tiroir
    poignee_y = (face_top + t_bot) // 2
    poignee_demi_l = max(2, int((t_right - t_left) * 0.11))
    if 0 <= poignee_y < h_px:
        for x in range(max(0, int(cx - poignee_demi_l)), min(largeur, int(cx + poignee_demi_l) + 1)):
            # Attaches aux extrémités + barre métallique
            if abs(x - cx) == poignee_demi_l and poignee_y + 1 < h_px:
                pixels[poignee_y + 1][x] = METAL_SOMBRE
            pixels[poignee_y][x] = melanger(METAL_SOMBRE, METAL_REFLET, 0.75 + 0.25 * ouverture)

    # 4. Légère lueur / cendres qui s'échappent quand le tiroir est grand ouvert
    if ouverture > 0.65:
        intens_lueur = (ouverture - 0.65) / 0.35
        for _ in range(int(6 * intens_lueur)):
            px = rng.randint(max(1, t_left), min(largeur - 2, t_right))
            py = rng.randint(max(1, face_top - 2), min(h_px - 2, t_bot + 1))
            pixels[py][px] = melanger(ROUGE_SANG, OS_CLAIR, rng.random() * 0.7)

    lignes = []
    for y in range(0, h_px - 1, 2):
        haut = pixels[y]
        bas = pixels[y + 1]
        lignes.append(
            "".join(fg(haut[x]) + bg(bas[x]) + "▀" for x in range(largeur)) + RESET
        )
    return lignes


def jouer_tiroir(duree: float = 4.2, fps: float = 18.0) -> None:
    """
    Joue l'animation d'un tiroir qui s'ouvre progressivement pendant `duree` secondes.
    """
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 26

    largeur = min(84, max(44, cols - 2))
    hauteur_lignes_ansi = max(12, min(26, rows - 2))

    rng = random.Random(27)
    cible_frame = 1.0 / max(1.0, fps)

    sys.stdout.write("\033[?25l")
    effacer_ecran()
    try:
        debut = time.perf_counter()
        while True:
            maintenant = time.perf_counter()
            temps = maintenant - debut
            if temps >= duree:
                break

            cadre = rendre_tiroir(temps, duree, largeur, hauteur_lignes_ansi, rng)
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
        jouer_tiroir(duree=4.2, fps=18.0)