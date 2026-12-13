from OUTILS.choix_invalide import choix_invalide
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
import random
import time
# Fôret

def page27(gameState: dict) -> int:
    res: int = -2
    print("Tu t'enfonces dans la fôret, les yeux rivés sur ton téléphone.")
    input("")
    print("Tu te rapproches de plus en plus quand soudain tu déboules dans un semblant de clairière..")
    input("")
    print("La journée est déjà bien avancée, il fait sombre et alors la tâche de retrouver ta montre ne sera pas facile..")
    input("")
    print("Un énorme arbre se trouve au centre de la clairière et ta montre vient de borner proche de celui-ci.")
    input("")
    print("Tu avances et tu scan l'herbe haute de tes yeux..")
    herbe : list = ["|"]*30
    rangées : list = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
    rangée_montre = random.randint(8,14)
    brin_montre = random.randint(0,29)
    for j in range (15) :
        time.sleep(1)
        if j < 9 :
            print(rangées[j], end = " " , sep = "")
        else :
            print(rangées[j], end ="" , sep="")
        for i in range (len(herbe)) :
            print(herbe[i], end = "" , sep = "")
        print()
        if j == rangée_montre :
            if j < 9 :
                print(rangées[j], end = " " , sep = "")
            else :
                print(rangées[j], end ="" , sep="")
            herbe[brin_montre] = "0"
            for i in range (len(herbe)) :
                print(herbe[i], end = "" , sep = "")
            herbe[brin_montre] = "|"
            print()
    reponse :str = input("La voilà !! Rangée de la montre : ")
    choix_invalide(reponse,15)
    if (int(reponse)-1)==rangée_montre :
        print("Tu récupères ta montre..")
    else : 
        print("Mince ! Tu l'as confondue avec un caillou !")
    input("")
    print("Mais au même moment, tu entends un sanglot derrière l'arbre..")
    input("")
    print("Tu t'approches doucement..")
    input("")
    print("L'effroi s'enpare de toi en un instant, ton corps est figé.")
    input("")
    print("Devant toi un septuagénaire avec une corde autour du coup se tient debout sur un tabouret fébrile.")
    input("")
    print("Le visage t'es très familier..")
    input("")
    print(" 'Papaa ??'")
    input("")
    print(" 'NONN, NE ME REGARDE PASSS !'")
    input("")
    print(" 'VA-T-EN !'")





    
    