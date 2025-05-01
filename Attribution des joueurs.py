# -*- coding: utf-8 -*-
"""
Created on Thu Apr 17 09:03:40 2025

@author: thore
"""
import random as rd

def test_base_de_donnees(dico_equipe, liste_joueur):
    """
    vérifie que la base de données (liste_joueur) fonctionne (que chaque équipe puisse acheter assez de joueurs avec son budget)
    """
    
def tri_club_par_budget(dico_equipe):
    """
    Change le dictionnaire des équipes
    """
    
    

def attrib_aleatoire(dico_equipe, club, liste_joueur):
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
             valeur = (liste_joueur[numero][1] + liste_joueur[numero][2])*1000
             if dico_equipe[club]["budget"] > valeur:
                 transfert_accepte = True
                 dico_equipe[club]["budget"] -= valeur   
                 dico_equipe[club]["equipe"].append(liste_joueur[numero])
                 liste_joueur.pop(numero)
    return dico_equipe

def attribution_adversaire(dico_equipe, liste_joueur):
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
                                
            


liste_joueur = [ ("Jean Fred",40,70),("Albert O",90,10),("Valentin moyen",50,50),
                ("Lucas Stassin",60,80),("Robert Robert",35,40),("Titouan Dony",70,40),
                ("Iuiuiui ljfiebfe",10,85),("Lil maz",10,30)]

dico_equipe = { "Fc Nantes" : {"budget" : 5e5,
                               "equipe" : [],
                               "profil" : "défensif"},
                "Montpellier SHC" : {"budget" : 2e5,
                                     "equipe" : [],
                                     "profil" : "offensif"},
                "Sm Caen" : {"budget" : 3e5,
                             "equipe" : [],
                             "profil" : "défensif"},
                "Fc Mayotte" : {"budget" : 2e5,
                                "equipe" : [],
                                "profil" : "offensif"}
    } 

dico_equipe = attrib_aleatoire(dico_equipe, "Fc Nantes", liste_joueur)

print(attribution_adversaire(dico_equipe, liste_joueur))

  