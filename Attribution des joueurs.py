# -*- coding: utf-8 -*-
"""
Created on Thu Apr 17 09:03:40 2025

@author: thore
"""
import random as rd
from Equipe import Equipe
from Footballer import Footballer

def test_base_de_donnees(dico_equipe, liste_joueur): # A COMPLETER
    """
    vérifie que la base de données (liste_joueur) fonctionne (que chaque équipe puisse acheter assez de joueurs avec son budget)
    """
    
def tri_club_par_budget(dico_equipe): # A COMPLETER
    """
    Change le dictionnaire des équipes (classes)
    """
    
    
    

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
             #valeur = (liste_joueur[numero][1] + liste_joueur[numero][2])*1000
             if liste_equipes[club].budget > liste_joueur[numero].valeur:
                 transfert_accepte = True
                 liste_equipes[club].budget -= liste_joueur[numero].valeur  
                 liste_equipes[club].dico_equipe[liste_joueur[numero].nom] = liste_joueur[numero]
                 liste_joueur.pop(numero)
    return dico_equipe

def attribution_adversaire(liste_equipes, liste_joueur):
    """
    fais le truc du prof
    à modifier, je penses que pour que chaque équipe se retrouve avec des joueurs il
    faut que les équipes avec le moins de budget commencent
    """
    nb_j_equipe = 2                                   # nombre de joueurs par équipe
    for club in dico_equipe.keys():                   # on parcourt le dico des équipes
        if dico_equipe[club]["equipe"] == []:                      # on vérifie que le club a pas déjà une équipe
            l_j_club = []                             # on initialise la liste joueurs à vide         
            for i in range (len(liste_joueur)):   
                valeur_joueur = (liste_joueur[i][1] + liste_joueur[i][2])*1000
                if len(l_j_club) != nb_j_equipe:  # si l'équipe a pas assez de joueurs alors on met un joueur par défaut
                    l_j_club.append(liste_joueur[i])
                else:
                    if dico_equipe[club]["budget"] > valeur_joueur and liste_joueur[i] not in l_j_club:
                        joueur_accepte = False
                        i_joueur = 0
                        while not joueur_accepte and i_joueur < len(l_j_club):
                            if dico_equipe[club]["profil"] == "défensif": 
                                if liste_joueur[i][1] > l_j_club[i_joueur][1]:
                                    joueur_accepte = True
                                    l_j_club.pop(i_joueur)
                                    l_j_club.append(liste_joueur[i])
                                    liste_joueur.pop(i)
                                    liste_joueur.append(l_j_club[i_joueur])
                            elif dico_equipe[club]["profil"] == "offensif":
                                if liste_joueur[i][2] > l_j_club[i_joueur][2]:
                                    joueur_accepte = True
                                    l_j_club.pop(i_joueur)
                                    l_j_club.append(liste_joueur[i])
                                    liste_joueur.pop(i)
                                    liste_joueur.append(l_j_club[i_joueur])
                            i_joueur += 1   
            dico_equipe[club]["equipe"].append(l_j_club)
            for tuple_joueur in l_j_club:
                dico_equipe[club]["budget"] -= (tuple_joueur[1] + tuple_joueur[2])*1000
    return dico_equipe


j1 = Footballer("Jean Fred",40,70)
j2 = Footballer("Albert O",90,10)
j3 = Footballer("Valentin moyen",50,50)
j4 = Footballer("Lucas Stassin",60,80)
j5 = Footballer("Robert Robert",35,40)
j6 = Footballer("Titouan Dony",70,40)
j7 = Footballer("Iuiuiui ljfiebfe",10,85)
j8 = Footballer("Lil maz",10,30)

Nantes = Equipe("Fc Nantes", 5e5, "défensif")
Montpellier = Equipe("Montpellier SHC", 2e5, "offensif")
Caen = Equipe("Sm Caen", 3e5, "défensif")
Mayotte = Equipe("Fc Mayotte", 2e5, "offensif")

liste_joueur = [j1, j2, j3, j4, j5, j6, j7, j8]
liste_equipes = [Nantes, Montpellier, Caen, Mayotte]

dico_equipe = attrib_aleatoire(liste_equipes, Nantes, liste_joueur)

#print(attribution_adversaire(dico_equipe, liste_joueur))

  