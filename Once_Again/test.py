import random
import time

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

if (int(reponse)-1)==rangée_montre :
    print("Tu récupères ta montre..")
else : 
    print("Mince ! Tu l'as confondue avec un caillou !")
