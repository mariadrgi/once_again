from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps

# Echelle


def page24(gameState: dict) -> int:
    res: int = -2
    input("Tu t'approches de l'échelle et avance petit à petit, marche par marche..")
    input("Malgré ta mentalité Kaizen, tu sens que les barreaux sont assez fébriles sous tes pieds.")
    input("Au milieu de l'échelle, tu t'apperçois qu'ils ont soigneusement été sciés par derrière et..")
    input("CRACK !")
    input("Tu dégringoles à travers tous les barreaux qui t'arraches le dos.")
    input("Pendant que tu t'étouffes dans ton sang, la colonne en morceaux et un barreau dans le poumon, tu te demandes qui peut bien vouloir ta mort comme cela..")
    res = 1
    if gameState["jours"] > 0:
        ascii_dead()
        ascii_remonter_temps()
    return res