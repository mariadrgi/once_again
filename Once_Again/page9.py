from OUTILS.choix_invalide import choix_invalide
from ASCII.ascii_horloge import ascii_horloge
def page9(gameState: dict) -> int:
    ascii_horloge()
    print("Tu as travaillé toute la matinée... Ton ventre te harcèle."
    "Tu hésite entre : \n1) aller t'acheter à manger, \n2) aller à la pharma poour racheter à des anti-staminiques\n\n(En tapant 3) tu peux mettre tes mains dans tes poches pour savoir ce qu'il y a dedans !)"
    "Pour rappel votre fatigue est à ")
    choix=input("Choix : ")
    choix_invalide(choix,3)
    


    