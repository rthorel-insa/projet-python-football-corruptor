import random as rd
from Equipe import Equipe
from Footballer import Footballer

def test_base_de_donnees(liste_equipes, liste_joueur):
    """
    vérifie que la base de données (liste_joueur) fonctionne (que chaque équipe puisse acheter assez de joueurs avec son budget)
    prend les listes de joueurs et d'équipes déjà triée
    return true ou false
    """
    base_correcte = True
    for i_eq in range(len(liste_equipes)):
        if liste_joueur[2 * i_eq].valeur + liste_joueur[(2 * i_eq) + 1].valeur > liste_equipes[i_eq].budget:
            base_correcte = False 
    return base_correcte
 
def fusion_triee(l1, l2, attribut):
    i = 0
    j = 0
    l = []
    # Tant que nous n’avons pas atteint la fin de l’un des tableaux
    while i < len(l1) and j < len(l2):
        if attribut == "eq":
            a = l1[i].budget
            b = l2[j].budget
        elif attribut == "j":
            a = l1[i].valeur
            b = l2[j].valeur
        else:
            raise ValueError("Attribut inconnu")

        # Comparer les éléments actuels des deux tableaux
        if a < b:
            l.append(l1[i])
            i += 1
        else:
            l.append(l2[j])
            j += 1

    # Copiez tous les éléments restants du tableau non vide
    while i < len(l1):
        l.append(l1[i])
        i += 1

    while j < len(l2):
        l.append(l2[j])
        j += 1

    return l
      
def tri_fusion(l, debut, fin, attribut):
    # Par défaut, la liste résultat contient l’unique élément T[debut]
    resultat = [l[debut]]

    # Si la liste a plus qu’un seul élément (cas récursif)
    if fin > debut:
        # Trouvez le point milieu pour diviser le tableau en deux morceaux
        milieu = (fin + debut) // 2
        # Appelez triFusion pour la première partie du tableau:
        l1 = tri_fusion(l, debut, milieu, attribut)
        # Appelez triFusion pour la deuxième partie du tableau:
        l2 = tri_fusion(l, milieu + 1, fin, attribut)
        # Fusionnez les deux morceaux
        resultat = fusion_triee(l1, l2, attribut)

    # retourner le résultat
    return resultat

def tri(l, attribut):
    return tri_fusion(l, 0, len(l) - 1, attribut)

def cherche_min(liste, profil):
    mini_def = float('inf')
    mini_att = float('inf')
    for i in range(len(liste)):
        if liste[i].defense < mini_def:
            mini_def = liste[i].defense
            i_min_def = i
        if liste[i].attaque < mini_att:
            mini_att = liste[i].attaque
            i_min_att = i
            
    if profil == "défensif" :
        return i_min_def
    else:
        return i_min_att
    
def attrib_aleatoire(liste_equipes, club, liste_joueur):
    """
    J'attribue juste des joueurs aléatoires à la première équipe
    
    Parameters
    ----------
    liste_equipes : liste
        Contient des objets équipes.
    liste_joueur : liste
        Contient les joueurs disponibles à attribuer.

    Returns
    -------
    None.

    """
    nb_joueurs_equipe = 2
    for i in range(nb_joueurs_equipe):
         transfert_accepte = False
         while transfert_accepte == False:
             numero = rd.randint(0, len(liste_joueur)-1) 
             if club.budget > liste_joueur[numero].valeur:
                 transfert_accepte = True
                 club.budget -= liste_joueur[numero].valeur  
                 club.dico_equipe[liste_joueur[numero].nom] = liste_joueur[numero]
                 liste_joueur.pop(numero)
    return liste_equipes

def attribution_adversaire(liste_equipes, liste_joueur):
    """
    Attribue des joueurs à toutes les équipes adverses
    
    input : 
    liste_equipes : liste de toutes les équipes du championnat
    liste_joueur : liste des joueurs à dispositions

    output :
    liste_equipes :  liste des équipes mise à jour

    """
    nb_j_equipe = 2                                
    for club in liste_equipes:                  
        if club.dico_equipe == {}:
            
            l_j_club = [] 
            i_joueur_depart = 0
            
            while i_joueur_depart < len(liste_joueur) and len(l_j_club) < nb_j_equipe:                           
                if liste_joueur[i_joueur_depart].valeur < club.budget: #Mettre une condition si liste_joueur est plus grande que le nombre de joueurs joués
                    l_j_club.append(liste_joueur[i_joueur_depart])
                    club.budget -= liste_joueur[i_joueur_depart].valeur
                    liste_joueur.pop(i_joueur_depart) 
                i_joueur_depart += 1
     
            for i in range(len(liste_joueur)):   
                if club.budget > liste_joueur[i].valeur:
                    
                        if club.profil == "défensif": 
                            i_joueur = cherche_min(l_j_club, "défensif")
                            
                            if liste_joueur[i].defense > l_j_club[i_joueur].defense:
                                l_j_club.append(liste_joueur[i])
                                club.budget -= liste_joueur[i].valeur
                                liste_joueur[i] = l_j_club[i_joueur]
                                club.budget += l_j_club[i_joueur].valeur
                                l_j_club.pop(i_joueur)

                                
                        elif club.profil == "offensif":
                            i_joueur = cherche_min(l_j_club, "offensif")
                            
                            if liste_joueur[i].attaque > l_j_club[i_joueur].attaque:
                                l_j_club.append(liste_joueur[i])
                                club.budget -= liste_joueur[i].valeur
                                liste_joueur[i] = l_j_club[i_joueur]
                                club.budget += l_j_club[i_joueur].valeur
                                l_j_club.pop(i_joueur)                              
                                
            for joueur in l_j_club:
                club.dico_equipe[joueur.nom] = joueur
                
    return liste_equipes


if __name__ == '__main__' :
    j1 = Footballer("Jean Fred",90,15)
    j2 = Footballer("Albert O",15,90)
    j3 = Footballer("Valentin moyen",50,50)
    j4 = Footballer("Lil Ganjamaz",90,30)
    j5 = Footballer("Robert Robert",25,90)
    j6 = Footballer("Titouan Dony",69,40)
    j7 = Footballer("Iuiuiui ljfiebfe",94,10)
    j8 = Footballer("Lucas Stassin",90,50)
    j9 = Footballer("Gabin Claude", 95, 70)

    Nantes = Equipe("Fc Nantes", 10e5, "défensif")
    Montpellier = Equipe("Montpellier SHC", 7e5, "offensif")
    Caen = Equipe("Sm Caen", 3e5, "défensif")
    Foudre_2000 = Equipe("Foudre 2000", 2e5, "offensif")

    liste_joueur = [j1, j2, j3, j4, j5, j6, j7, j8, j9]
    liste_equipes = [Montpellier, Caen, Foudre_2000, Nantes]


    liste_equipes = tri(liste_equipes, "eq")
    liste_joueur = tri(liste_joueur, "j")

    for i in range(len(liste_equipes)):
        print(liste_equipes[i].nom)
        print(liste_equipes[i].budget)

    correct = test_base_de_donnees(liste_equipes, liste_joueur)

    #liste_equipes = attrib_aleatoire(liste_equipes, Nantes, liste_joueur)

    if correct:
        liste_equipes = attribution_adversaire(liste_equipes, liste_joueur)

    for equipe in liste_equipes:
        print(equipe.nom)
        print(equipe.dico_equipe)
        print(equipe.budget)
        print()
