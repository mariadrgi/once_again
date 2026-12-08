from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import time

def page4(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu

    print(
        "Tu as faim, si faim... \nOh ! Une barre de céréales est posée sur le comptoir de la cuisine. " \
        "Tu la manges à cœur joie, juste pour réaliser qu'elle contient... ")
    time.sleep(3)
    print("des cacahuètes !!")
    time.sleep(2)
    print(
        "Tu sens ta gorge gonfler, l'air commence à te manquer... " )
    time.sleep(1)
    print("Mais,")
    time.sleep(0.5)
    print("normalement tu avais pris tes antistaminiques ce matin... À moins que ")
    time.sleep(0.5)
    print("tu te sois trompé de boîte de cachets ??!"
    )
    time.sleep(1)
    ascii_dead()
    ascii_remonter_temps()
    res = 1
    return res