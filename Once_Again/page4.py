from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps

def page4(gameState: dict) -> int:
    res: int = -2  # par défaut : cas non prévu

    print(
        "Tu as faim, si faim... \nOh ! Une barre de céréales est posée sur le comptoir de la cuisine. " \
        "Tu la manges à cœur joie, juste pour réaliser qu'elle contient... ")
    input("")
    print("des cacahuètes !!")
    input("")
    print(
        "Tu sens ta gorge gonfler, l'air commence à te manquer... " )
    input("")
    print("Mais,")
    input("")
    print("normalement tu avais pris tes antistaminiques ce matin... À moins que ")
    input("")
    print("tu te sois trompé de boîte de cachets ??!"
    )
    input("")
    ascii_dead()
    ascii_remonter_temps()
    res = 1
    return res