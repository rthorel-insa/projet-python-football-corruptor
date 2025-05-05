# -*- coding: utf-8 -*-
"""
Created on Thu Apr 17 09:03:40 2025

@author: thore
"""

#PROBLEME SUR ATTRIBUTION DES JOUEURS A VERIFIER (J'AI PAS ENCORE CHERCHE)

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
    if attribut == "eq":
        a = l1[i].budget
        b = l2[j].budget
    elif attribut == "j":
        a = l1[i].valeur
        b = l2[j].valeur
    # Tant nous n’avons pas atteint la fin de l’un des tableaux
    while i < len(l1) and j < len(l2):
        # Comparer les éléments actuels des deux tableaux (T1[i] et T2[j])
        if a < b:
            # Copiez l’élément le plus petit dans le tableau trié
            l.append(l1[i])
            # Déplacer le pointeur de l’élément contenant un élément plus petit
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
    equipe : TYPE
        DESCRIPTION.
    dico_joueur : TYPE
        DESCRIPTION.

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
    fais le truc du prof
    à modifier, je penses que pour que chaque équipe se retrouve avec des joueurs il
    faut que les équipes avec le moins de budget commencent
    """
    nb_j_equipe = 2                                   # nombre de joueurs par équipe
    for club in liste_equipes:                   # on parcourt le dico des équipes
        if club.dico_equipe == {}:                      # on vérifie que le club a pas déjà une équipe
            l_j_club = []                             # on initialise la liste joueurs à vide         
            for i in range(len(liste_joueur)):   
                if len(l_j_club) != nb_j_equipe:  # si l'équipe a pas assez de joueurs alors on met un joueur par défaut
                    l_j_club.append(liste_joueur[i])
                else:
                    if club.budget > liste_joueur[i].valeur:
                            if club.profil == "défensif": 
                            # A COMPLETER fonction qui trouve quel joueur à la stat défensive ou offensive la plus basse
                                i_joueur = cherche_min(l_j_club, "défensif")
                                if liste_joueur[i].defense > l_j_club[i_joueur].defense:

                                    l_j_club.pop(i_joueur)
                                    l_j_club.append(liste_joueur[i])
                                    liste_joueur.pop(i)
                                    liste_joueur.append(l_j_club[i_joueur])
                            elif club.profil == "offensif":
                                i_joueur = cherche_min(l_j_club, "offensif")
                                if liste_joueur[i].attaque > l_j_club[i_joueur].attaque:

                                    l_j_club.pop(i_joueur)
                                    l_j_club.append(liste_joueur[i])
                                    liste_joueur.pop(i)
                                    liste_joueur.append(l_j_club[i_joueur])
            for joueur in l_j_club:
                club.dico_equipe[joueur.nom] = joueur
                club.budget -= joueur.valeur
    return liste_equipes


j1 = Footballer("Jean Fred",10,10)
j2 = Footballer("Albert O",10,10)
j3 = Footballer("Valentin moyen",50,50)
j4 = Footballer("Lucas Stassin",10,10)
j5 = Footballer("Robert Robert",10,10)
j6 = Footballer("Titouan Dony",10,10)
j7 = Footballer("Iuiuiui ljfiebfe",10,10)
j8 = Footballer("Lil maz",10,30)

Nantes = Equipe("Fc Nantes", 5e5, "défensif")
Montpellier = Equipe("Montpellier SHC", 2e5, "offensif")
Caen = Equipe("Sm Caen", 3e5, "défensif")
Mayotte = Equipe("Fc Mayotte", 2e5, "offensif")

liste_joueur = [j1, j2, j3, j4, j5, j6, j7, j8]
liste_equipes = [Montpellier, Caen, Mayotte,Nantes]


liste_equipes = tri(liste_equipes, "eq")
liste_joueur = tri(liste_joueur, "j")

print(test_base_de_donnees(liste_equipes, liste_joueur))

liste_equipes = attrib_aleatoire(liste_equipes, Nantes, liste_joueur)
liste_equipes = attribution_adversaire(liste_equipes, liste_joueur)

for equipe in liste_equipes:
    print(equipe.nom)
    print(equipe.dico_equipe)
    print(equipe.budget)
    print()

 