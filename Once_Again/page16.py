from OUTILS.choix_invalide import choix_invalide
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
def page16(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    print ( "Tu roules vers le cimetière quand soudain, une voiture commence à se comporter bizarrement...")
    input ("")
    print("Mais, pourquoi n'y a-t-il que des fous sur la route aujourd'hui ???")
    input("")
    print("La voiture commence à se rapprocher... Et elle te fait une queue de poisson??")
    input("")
    if gameState['fatigue'] <= 50 :
        print ( "Tu tentes de l'esquiver mais tu es tellement fatigué que ta latence est aberrament grande.")
        input("")
        print("La voiture te rentre dedans, et tu pars en tonneau jusque dans le fossé!!!")
        input("")
        print("Tu sens tous tes os se briser, et tu demandes pourquoi tu n'as pas obéi à ce maudit mail tandis que ton âme quitte ton corps...")
        if gameState['jours'] > 0:
            ascii_dead()
            ascii_remonter_temps()
        res =1
    elif gameState["fatigue"] > 50 :
        print("Tu tentes de l'esquiver, mais elle va te rentrer dedans, c'est certain !")
        input("")
        print ("Tu retiens ton souffle, attendant le crash fatidique... Quel dommage de mourir si jeune!")
        input("")
        print("Tu les rouvres, et tu constates que ta voiture est toujours en train de rouler normalement... ")
        input("")
        print("Ouf, heureusement que tu étais assez en forme pour réagir à temps ! Direction le cimetière maintenant...")
        res = 10

    return res 