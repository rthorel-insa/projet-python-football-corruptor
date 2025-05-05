#Ici se feront tous les imports

import Equipe
import Mercato

# Ici la définition de la classe


class Controlleur :
    
    def __init__(self, largeur_vue, hauteur_vue) :
        
        self.largeur_vue = largeur_vue
        self.hauteur_vue = hauteur_vue
        self.dico_equipes = {}
    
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
    
    
    def sponsoring(self) : # A COMPLETER
        """
        Permet de gérer les actions de sponsoring avec la vue et le dictionnaire des sponsors

        Returns
        -------
        None.

        """
    
    def execute_choix_action(self) : # A COMPLETER
        
    
    def creer_interface_action(self) : # A COMPLETER
        
    
    
    def lance_match(self) : # A COMPLETER
    
    
    def test_fin_de_partie(self) : # A COMPLETER
    
    
    
    
    
    
        