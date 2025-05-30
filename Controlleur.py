#Ici se feront tous les imports
import tkinter as tk
import Equipe
from Mercato import Mercato
from Fenetre_secondaire import Fenetre_secondaire
import random as rd
from Sponsoring import Sponsoring
from Championnat import Championnat
# Ici la définition de la classe


class Controlleur :
    
    def __init__(self, largeur_vue, hauteur_vue) :
        
        self.largeur_vue = largeur_vue
        self.hauteur_vue = hauteur_vue
        self.dico_equipes = {}
        self.gestion_sponsors = Sponsoring()
         # Pour pouvoir l'afficher sur l'interface
        
        self.action_joueur = None
        self.difficulte = None
        self.argent = None # défini par le niveau de difficulté
        self.fame = None     # défini par le niveau de difficulté
        self.tours = 0       # commence à zéro et fais +1 à chaque appui de tour prochain
        
    
    def valeur_selon_diff(self, nom_equipe_joueur) : # A COMPLETER
        
        if self.difficulte == 'facile' :
            print('a')
            self.argent = None # défini par le niveau de difficulté
            self.fame = None
            self.mercato = Mercato(5, self.difficulte, nom_equipe_joueur)
            self.equipe_joueur = self.mercato.liste_equipes[0]
            self.championnat = Championnat(self.mercato.liste_equipes, self.mercato.liste_equipes[0])
            print(self.championnat.classement)
        
        if self.difficulte == 'moyen' :
            self.argent = None # défini par le niveau de difficulté
            self.fame = None
            self.mercato = Mercato(5, self.difficulte, nom_equipe_joueur)
            self.equipe_joueur = self.mercato.liste_equipes[0]
            self.championnat = Championnat(self.mercato.liste_equipes, self.mercato.liste_equipes[0])
    
        if self.difficulte == 'difficile' :
            self.argent = None # défini par le niveau de difficulté
            self.fame = None
            self.mercato = Mercato(5, self.difficulte, nom_equipe_joueur)
            self.equipe_joueur = self.mercato.liste_equipes[0]
            self.championnat = Championnat(self.mercato.liste_equipes, self.mercato.liste_equipes[0])
    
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
    
    
    def donnees_fenetre_sponsors(self) : # A COMPLETER
        """
        récupère les données pour que la fenêtre puisse afficher

        Returns
        -------
        None.

        """
        grande_m, moy_m, petite_m = self.gestion_sponsors.get_sponsors()
        # fonction qui ouvre la fenêtre avec les données
        
    def confirmation_sponsors(self):
        """
        On avait dit que le sponsor pouvait refuser donc on va s'en occuper dans cette fonction

        Returns
        -------
        None.

        """
        # recup le choix de sponsor dans la variable sponso
        sponsor_signe = self.gestion_sponsors.signature(self.fame, sponso.note)
        if sponsor_signe:
            # Afficher Bravo
            self.argent += sponso.argent
            self.fame += sponso.fame
        else:
            # Afficher que non pas de sponso
            a = "a completer"


    def donnees_fenetre_achat_joueur(self): # A COMPLETER
        """
        récupère les données pour que la fenêtre puisse afficher
        """
        liste_joueurs_achat, self.liste_indice_achat = self.mercato.recup_liste_achat()
        # fonction qui ouvre la fenêtre avec les données
        
    def confirmation_transfert(self): # A COMPLETER
        """
        vérifie si le transfert est possible
        """
        transfert_accepte = False        
        #recup un choix entre 1, 2 ou 3 dans i_choix_joueurs
        if liste_joueurs_achat[int(i_choix_joueurs)].valeur < self.budget:
            transfert_accepte = True
        
        if transfert_accepte:
            # fonction qui envoie vers une fenêtre (peut-être la même que précedemment) où tu choisis le numéro du joueur avec lequel tu veux échanger
            a = "a completer"
    
    
    def remplacement_joueur(self, joueur, i_joueur): # A COMPLETER
        """
        Remplace le joueur d'une équipe par celui acheté
        
        Le paramètre joueur est un objet de la classe Footballeur qui correspond à celui acheté
        i_joueur est l'indice du nouveau joueur dans liste_joueurs
        
        pb comment avoir i_joueur

        """
        # fonction qui recup le choix du joueur entre 0 et 4 à échanger dans une variable i_changement
        i_changement = 0
        while i_changement != "0" or i_changement != "1" or i_changement != "2" or i_changement != "3" or i_changement != "4":
            # renvoie la fonction où on demande un numéro
            
            self.equipe_joueur = self.mercato.transfert(int(i_changement), joueur, self.liste_indice_achat[int(i_changement)])

    
    def execute_choix_action(self) : # A COMPLETER
        
        if self.action_joueur == ('Grosse marque' or 'Moyenne marque' or 'Petite marque') :
            tk.messagebox.showinfo('Sponsoring', message = "Vous avez choisi de vous faire sponsoriser.\nLa marque va decider si elle accepte ou non.")
            
            if self.action_joueur == 'Grosse marque' :
                #voir comment faire le calcul (la marque peut refuser) et les modif de fame et tout
                print('Calcul de fame et tout à faire')
            
            if self.action_joueur == 'Moyenne marque' :
                #voir comment faire le calcul (la marque peut refuser) et les modif de fame et tout
                print('Calcul de fame et tout à faire')
            
            if self.action_joueur == 'Petite marque' :
                #voir comment faire le calcul et les modif de fame (la fame peut baisser) et tout
                print('Calcul de fame et tout à faire')
                
        
        if self.action_joueur == ('arbitre' or 'sabotage' or 'blessure') :
            tk.messagebox.showinfo('Triche', message = "Vous avez choisi de tricher.\nJ'espère que vous n'allez pas vous faire prendre.")
            
            if self.action_joueur == 'arbitre' :
                #voir si la triche fonctionne
                print('Modif de triche a faire')
            
            if self.action_joueur == 'sabotage' :
                #baisser les perfs de toute l'équipe
                print('Modif de triche a faire')
            
            if self.action_joueur == 'blessure' :
                #baisser les perfs d'un joueur
                print('Modif de triche a faire')
                
        if self.action_joueur == 'achat joueur' :
            print("Il faut juste modifer les équipes en fonction de ça")
            
        if self.action_joueur == None :
            print("lancer le prochain mathc sans changer quoi que ce soit")
      
"""
    def lance_match(self) : # A COMPLETER
    
    
    def test_fin_de_partie(self) : # A COMPLETER
    
    def tour_suivant(self):
        self.tours += 1
    


    """

    
        