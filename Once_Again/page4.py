from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
from ASCII.ascii_barre_cereales import jouer_derriere_les_yeux

# Tuto : mort par intoxication.

def page4(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu

    input(
        "Tu as faim, si faim... \nOh ! Une barre de céréales est posée sur le comptoir de la cuisine. "
        "\nTu la manges à cœur joie, juste pour réaliser qu'elle contient... "
    )
    input("Des cacahuètes !!")
    input("Tu sens ta gorge gonfler, l'air commence à te manquer... ")
    input("Mais,")
    input("N'avais-tu pas pris tes anti staminiques ? À moins que..")
    input("Tu te sois trompé de boîte de cachets ?!")
    jouer_derriere_les_yeux()
    ascii_dead()
    ascii_remonter_temps()
    res = 1
    return res