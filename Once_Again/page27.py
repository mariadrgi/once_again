from OUTILS.choix_invalide import choix_invalide
from ASCII.ascii_dead import ascii_dead
from ASCII.ascii_remonter_temps import ascii_remonter_temps
from ASCII.ascii_saisons_fenetre import ascii_saisons_fenetre
from ASCII.ascii_ecran_de_fin import afficher_victoire
import random
import time
# Fôret et fin du jeu.

def page27(gameState: dict) -> int:
    res: int = -2
    input("Tu t'enfonces dans la fôret, les yeux rivés sur ton téléphone.")
    
    input("Tu te rapproches de plus en plus quand soudain tu déboules dans un semblant de clairière..")
    
    input("La journée est déjà bien avancée, il fait sombre et alors la tâche de retrouver ta montre ne sera pas facile..")
    
    input("Un énorme arbre se trouve au centre de la clairière et ta montre vient de borner proche de celui-ci.")
    
    input("Tu avances et tu scan l'herbe haute de tes yeux..")
    herbe : list = ["|"]*30
    rangées : list = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]
    rangée_montre = random.randint(8,14)
    brin_montre = random.randint(0,29)
    for j in range(15):
        time.sleep(1)
        if j == rangée_montre:
            herbe[brin_montre] = "0"

        if j < 9:
            print(rangées[j], end=" ", sep="")
        else:
            print(rangées[j], end="", sep="")

        for i in range(len(herbe)):
            print(herbe[i], end="", sep="")
        print()

        if j == rangée_montre:
            herbe[brin_montre] = "|"
    reponse_ordonnée : str = input("La voilà !! Ordonnée de la montre : ")
    reponse_ordonnée = choix_invalide(reponse_ordonnée,15)
    reponse_abscisse : str = input("Abscisse de la montre : ")
    reponse_abscisse = choix_invalide(reponse_abscisse,30)
    if (int(reponse_ordonnée)-1) == rangée_montre and (int(reponse_abscisse)-1) == brin_montre :
        input("Tu récupères ta montre..")
    else : 
        input("Mince ! Tu l'as confondue avec un caillou !")
    
    input("Mais au même moment, tu entends un sanglot derrière l'arbre..")
    
    input("Tu t'approches doucement..")
    
    input("L'effroi s'enpare de toi en un instant, ton corps est figé.")
    
    input("Devant toi un septuagénaire avec une corde autour du coup se tient debout sur un tabouret fébrile.")
    
    input("Le visage t'es très familier..")
    
    input(" 'Papaa ??'")
    
    input(" 'NONN, NE ME REGARDE PASSS !'")
    
    input(" 'VA-T-EN !'")
    
    input(" 'Mais qu'est-ce que tu fous ??")
    
    input("  Pourquoi tu n'étais pas à l'aéroport ??")
    
    input("  Enfin ça n'a pas d'importance, DESCEND DE LÀ TOUT DE SUITE !")
    
    input("  J'ai plein de choses à te dire, tu ne vas jamais me croire !'")
    
    input(" 'DEGAGE !!!")
    
    input("  Espèce d'assassin !!'")
    
    input(" 'Mais papa ! Tu décaroches complètement ??'")
    
    input(" 'Je sais ce que tu as fait ! Arrête ce jeu d'acteur !")
    
    input("  Ma pauvre Anastasia'")
    
    input(" 'Je n'y suis pour rien !!!'")
    
    input("Ta voix tremble et tes yeux deviennent humides !")
    
    input(" 'Fiston, j'ai appris à reconnaître les mensonges à l'armée..")
    
    input("  ET PUIS ELLE SAVAIT TRES BIEN NAGER !'")
    
    input("Soudain, dans cette rage que tu paraviens à lire dans les yeux rouges de ton paternel, tout s'aligne..")
    
    input("Tu as du mal à y croire, les messages étranges, les plats préparés avec des noix, la voiture bêlier..")
    
    input(" 'Comment  as-tu pu..'")
    
    input(" 'COMMENT AI-JE PU ???")
    
    input("  HAHAHAHAHA ! Tu mérite la mort fiston.'")
    
    input("Sa voix tremble et sa gorge semble se serrer..")
    
    input("Tu en aurais presque de la peine..")
    page_finie : bool = False
    input(" 'ARRÊTE ! Je ne l'ai pas noyée !! Tu le sais.")
    if gameState["page10"] :
        input("Tu regardes dans tes poches au cas où il te resterait une fleurs, ou du moins un pétale, preuve fragile de l'amour pour ta mère que tu as, plus que jamais, besoin de prouver à ton père.")
    
        
        if gameState["poches"][0] == "pétale de Camélia" or gameState["poches"][0] == "des Camélias" or gameState["poches"][1] == "pétale de Camélia" or gameState["poches"][1] == "des Camélias" :
            input("Tu sens la fraicheur du doux tissu végétal entre tes doigts.")
            
            input(" 'Regarde !! Je suis même passé au cimetière avant !'")

            nom_fleurs : str = input("Souviens-toi vite du nom des fleurs préférées de ta mère : Ce sont les ")
            reponses_valides = ["Camélias", "Camelias", "camélias", "camelias"]
            if nom_fleurs in reponses_valides :
            
                input("Ton père semble hésiter.. Pourquoi un meurtrier irai-t-il orner la tombe de sa victime ?")
                input("Les secondes sont longues et pesantes..")
                input("Il fond en larmes..")
                input(" 'Viens par là fiston !")
                input("  Je n'aurais jamais du douter.'")
                input("Tu es figé sur place.")
                input("Ton père retire la corde de son cou et descend de son tabouret en manquant de se pendre..")
                ascii_saisons_fenetre()
                input("Un an s'est écoulé et tu sembles enfin avoir regagné la confiance de ton père.. ")
                input("Pauvre homme, tu ne pensais pas tes capacités de mensonges aussi bonnes..")
                page_finie = True
                res = 0
                afficher_victoire()
            else :
                input("Ce ne sont même pas ses fleurs préférées.")
        else : 
            input("Rien.")
            input("Mince !")

    if not page_finie :
        input("Un silence. Ton père, ou plutôt ton meurtrier raté, semble pensif.")
        input(" 'Je me suis peut-être emporté..")
        input("  Aide moi à descendre.")
        choix : str = input("Cela semblait inespéré ! Que veux tu faire ?" \
        "\n1) Faire confiance aux liens familiaux et lui tendre la main ?" \
        "\n2) Il essayé de te tuer pendant les dernières heures ! L'achever ?" \
        "\nChoix : ")
        
        choix = choix_invalide(choix,2)
        if choix == "1" :
            input("Tu lui tends la main fébrilement..")
            input("Il la saisit fermement.")
            input("Avant même que tu puisses réagir, tu te retrouves tiré vers l'avant avec la corde cette fois-ci autour de ton cou !!")
            input("Ce qui était autrefois ton père se saisi de la corde retombant de l'arbre, tire, te soulève et l'attache au tronc.")
            input("Et dans un effroyable ricanement il s'exclama :")
            input(" 'Faire l'armée ça sert toujours !'")
            input("Il reprend un air grave.")
            input(" 'Tu iras t'expliquer avec ta mère sur ce que tu as fait.'")
            input("Puis il tourne les talons et disparaît.")
            input("Toi tu es là, sans moyen de t'en sortir.")
            input("Ton cou te fais horriblement mal et le souffle vient petit à petit à te manquer..")
            input("Ta vision se brouille..")
            res = 1
            if gameState['jours'] > 0:
                ascii_dead()
                ascii_remonter_temps()
        if choix == "2" :
            input("Sans prévenir, tu assènes un violent coup de pied dans le bois pourri du tabouret.")
            input("Le poids de ton soi-disant père se transfert sur la corde.")
            input("Il est incapable de parler.")
            input("Aucune douleur n'est présente dans son regard fixe tant la haine en occupoe la place.")
            input("Petit à petit ses yeux tournent et plus aucun mouvement n'est produit par les spasmes du vieux corps.")
            input("Tu tournes les talons, sain et sauf mais, \npour la première fois, tu te sens un peu coupable à propos de ton double homicide...")
            res = 0
            afficher_victoire()
    return res