def page8(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    print( "Tu arrives au travail, et après une dure matinée tu te prépares à engloutir ton repas quand soudain...")
    print( " Un nouveau mail !! De... expéditeur inconnu??? Mais que cela peut-il bien être??")
    choix : str= input( "Choix > ")

    print (" Tu hésites entre : 1) ouvrir ce mystérieux mail 2) c'est sûrement un scam... Bon appétit ! ")

    if choix == 1 :
        print ( " Tu ouvres le mail mystérieux et ce message s'affiche : ")
        print ( " f ")

    else choix ==2 :
        res = 13 
    return res 

