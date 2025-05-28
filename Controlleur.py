#Ici se feront tous les imports

import Equipe
from Mercato import Mercato
from Fenetre_secondaire import Fenetre_secondaire
import random as rd
# Ici la définition de la classe


class Controlleur :
    
    def __init__(self, largeur_vue, hauteur_vue, mercato, argent, fame) :
        
        self.largeur_vue = largeur_vue
        self.hauteur_vue = hauteur_vue
        self.dico_equipes = {}
        self.mercato = mercato
        self.argent = argent # défini par le niveau de difficulté
        self.fame = fame     # défini par le niveau de difficulté
        self.tours = 0       # commence à zéro et fais +1 à chaque appui de tour prochain
        
    
    def lie_vue(self, vue) :
        """
        Permet de lier la fenetre avec le controlleur

        Parameters
        ----------
        vue : Fenetre tkinter

        Returns
        -------
        None.

        """
        self.vue = vue 
        
    def ajouter_equipe(self, equipe) :
        """
        Permet d'ajouter les équipes dans le controlleur

        Parameters
        ----------
        equipe : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.dico_equipes[equipe.nom] = equipe
        
    def triche(self) : # A COMPLETER
        """
        Permet de gerer les actions de triche avec la vue
        
        
        """
        # très lié avec les classes de matchs
    
    
    def sponsoring(self) : # A COMPLETER
        """
        Permet de gérer les actions de sponsoring avec la vue et le dictionnaire des sponsors

        Returns
        -------
        None.

        """
        # Si on considère qu'un sponsor rapporte de 1) l'argent 2) de la fame 3) a un temps de fin 4) Une probabilité 5) d'un évènement aléatoire
        
        # Si sponsor = grosse marque
        self.argent += 1000 # valeur au pif
        self.fame   += 10   # valeur au pif
        
    def achat_joueur(self):
        liste_joueurs_libres = self.mercato.liste_joueurs   
        l_choix_joueurs = []
        equipe_joueur = self.mercato.liste_equipes[0]
        defense_max = self.mercato.liste_equipes[0].cherche_max(equipe_joueur, "défensif")
        attaque_max = self.mercato.liste_equipes[0].cherche_max(equipe_joueur, "offensif")
        
        i_joueur = 0
        joueur_offensif_trouve = False
        joueur_defensif_trouve = False
        while i_joueur < len(liste_joueurs_libres) and not joueur_offensif_trouve and not joueur_defensif_trouve:
            if liste_joueurs_libres[i_joueur].attaque > attaque_max and not joueur_offensif_trouve:
                l_choix_joueurs.append(liste_joueurs_libres[i_joueur])
                joueur_offensif_trouve = True
            elif liste_joueurs_libres[i_joueur].defense > defense_max and not joueur_defensif_trouve:
                l_choix_joueurs.append(liste_joueurs_libres[i_joueur])
                joueur_defensif_trouve = True         
            i_joueur += 1
        
        for i in range(3-len(l_choix_joueurs)):
            numero = rd.randint(0, len(liste_joueurs_libres))
            l_choix_joueurs.append(liste_joueurs_libres[numero])
        
        
    
    def execute_choix_action(self) : # A COMPLETER
        
    
    def lance_match(self) : # A COMPLETER
    
    
    def test_fin_de_partie(self) : # A COMPLETER
    
    def tour_suivant(self):
        self.tours += 1
    
    
    
    
    
    
        