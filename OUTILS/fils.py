import random 
def fils() -> bool :
    win :bool = False 
    essais :int  = 0
   
    print ("Reliez chaque fil à celui qui lui correspond !")
    print("Pour cela, entrez le numéro du fil à déplacer puis faites le monter ou descendre en choisissant soit haut (h) ou bas (b).")
    colonne : list = ["A", "B"]
    ligne : list = [1, 2, 3, 4, 5]
    ord = random.choice(colonne)
    abs= random.choice(ligne)
    c1 : int = 1
    ord_c1 = random.choice(ord)
    abs_c1 = random.choice(abs)
    libre_a : list = [x for x in abs if x != abs_c1]
    libre_o : list = [i for i in ord if i != ord_c1]
    c2 : int=2 
    ord_c2 = random.choice(libre_o)
    abs_c2 = random.choice(libre_a)
    dessin : list = [(["-----"], ["     "], ["-----"])*5]
    for l in range (len(dessin)):
        for c in range (len(dessin[l])):
            print (dessin[l], )



