"""
Exemple de dessin ASCII simple.

Pour créer votre propre dessin :
  1. copiez ce fichier dans le dossier ASCII sous le nom ascii_quelquechose.py ;
  2. renommez la fonction ascii_quelquechose (même nom que le fichier) et
     gardez le typage : def ascii_quelquechose() -> None ;
  3. collez votre dessin entre les triple guillemets.

Le r placé juste avant les triple guillemets du print est important :
sans lui, Python interprète mal les barres obliques inversées du dessin.

Pour l'utiliser dans une page :
    from ASCII.ascii_dragon import ascii_dragon
    ascii_dragon()

"""

def ascii_dead() -> None :
    ascii_art = r"""    uuuuuuuuuuuuuuuuuuuuu.
                   .u$$$$$$$$$$$$$$$$$$$$$$$$$$W.
                 u$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$Wu.
               $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$i
              $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
         `    $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
           .i$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$i
           $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$W
          .$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$W
         .$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$i
         $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$.
         W$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
$u       $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$~
$$      `*$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
$i        $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
$$        $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
$$         $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
$$.        $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
 $$      $iW$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$!
 $$i      $$$$$$$$** `***$$$$$$$$$$$$$$$$$$$******$$$$$$$$$$$$$$$$W
 $$$W    `$$$$*            *       !$$$$$`           `*$$$$$$$$$$$$
  $$$     ``                 ! !iuW$$$$$                 $$$$$$$$$
  $$$    $u                  $   $$$$$$$                  $$$$$$$~
   *$    $$$i.               $   $$$$$$$.                 `$$$$$$
          $$$$$i.                ***$$$$$i.               .$$$$$
          $$$$$$$$!         .   `    $$$$$$$$$i           $$$$$
          `$$$$$  $iWW   .uW`        $$$$$$$$$$W.       .$$$$$$$
            *$$$$$$$$$$$$$$`          $$$$$$$$$$$iWiuuuW$$$$$$$$W
               !$**    **             `$$$$$$$$$$$$$$$$$$$$$$$$$
          i$$$$    .                   !$$$$$$ .$$$$$$$$$$$$$$$$
         $$$$$$$$$$`                    $$$$$$$$$Wi$$$$$$$*$$$`
         $$$$$$$$$$W.                   $$$$$$$$$$$$   ``
          `$$$$$$$$$$!       i$u.  $. .i$$$$$$$$$$**
             *     `$W       $$$$$$$$$$$$$$$$$$$`      u$$
                            W$$$$$$$$$$$$$$$$$$      $$$$W
                            $$`!$$$$$$$$$``$$$$      $$$$!
                           i$* $$$$  $$$*`  ***     W$$$$
                                                   W$$$$!
                      uW$$  uu  uu.  $$$  $$$Wu$   $$$$$$
                     ~$$$$iu$$iu$$$uW$$! $$$$$$i .W$$$$$$
             ..  !   *$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$*
             $$W  $     *$$$$$$$$iW$$$$$$$$$$$$$$$$$$$$$W
             $$`   `       **$$$$$$$$$$$$$$$$$$$$$$$$$$$$
                              !$$$$$$$$$$$$$$$$$$$$$$`
                              $$$$$$$$$$$$$$$$$$$$$$!
                            $$$$$$$$$$$$$$$$$$$$$$$`
                             $$$$$$$$$$$$$$$$$$$$ """
        # Couleurs ANSI
    RESET = "\033[0m"
    RED = "\033[91m"
    DARK_RED = "\033[31m"
    WHITE = "\033[97m"
    GRAY = "\033[90m"

    # Grand titre
    title = r"""
 _____ _   _   _____ ____    __  __  ___  ____ _____
|_   _| | | | | ____|  _ \  |  \/  |/ _ \|  _ \_   _|
  | | | | | | |  _| | | | | | |\/| | | | | |_) || |
  | | | |_| | | |___| |_| | | |  | | |_| |  _ < | |
  |_|  \___/  |_____|____/  |_|  |_|\___/|_| \_\|_|
"""

    couleurs = [RED, DARK_RED, WHITE, GRAY]

    debut = time.monotonic()
    duree = 5

    while time.monotonic() - debut < duree:

        os.system("cls" if os.name == "nt" else "clear")

        temps_restant = duree - (time.monotonic() - debut)

        couleur = random.choice(couleurs)

        print(couleur + title + RESET)
        print(couleur + ascii_art + RESET)

        print("\n")
        print(RED + "       TU ES MORT." + RESET)
        print(WHITE + f"       Disparition dans : {temps_restant:.1f} s" + RESET)

        time.sleep(0.15)

    os.system("cls" if os.name == "nt" else "clear")

   
