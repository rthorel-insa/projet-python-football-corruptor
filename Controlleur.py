#Ici se feront tous les imports

import Equipe
#import Mercato
from Fenetre_secondaire import Fenetre_secondaire

# Ici la définition de la classe


class Controlleur :
    
    def __init__(self, largeur_vue, hauteur_vue, argent, fame) :
        
        self.largeur_vue = largeur_vue
        self.hauteur_vue = hauteur_vue
        self.dico_equipes = {}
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
        
        
        
    """
    
    def execute_choix_action(self) : # A COMPLETER
        
    
    def lance_match(self) : # A COMPLETER
    
    
    def test_fin_de_partie(self) : # A COMPLETER
    
    def tour_suivant(self):
        self.tours += 1
    
    """
    
    
    
    
        