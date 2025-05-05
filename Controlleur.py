#Ici se feront tous les imports

import Equipe
import Mercato
import Fenetre_secondaire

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
    
    def creer_interface_action(self, event) : # A COMPLETER
        """
        Cette interface se créer en fonction des radiobuttons de choix de l'interface principale
        Il faut qu'elle puisse en creer trois différents pour les choix : 
        - Triche
        - Achat 
        - Sponsoring
        """
    
        choix = get(self.vue.choix_action) # On recupere la valeur du radiobutton
        
        if choix == 'Triche' :
            Fenetre_secondaire('Triche')
    
        if choix == 'Sponsoring' :
            Fenetre_secondaire('Sponsoring')
        
        if choix == 'Achat' :
            Fentre_secondaire('Achat')
    
    
    def execute_choix_action(self) : # A COMPLETER
        
    
    def lance_match(self) : # A COMPLETER
    
    
    def test_fin_de_partie(self) : # A COMPLETER
    
    
    
    
    
    
        