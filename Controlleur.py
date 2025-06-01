#Ici se feront tous les imports
import tkinter as tk
import Equipe
from Mercato import Mercato
from Fenetre_secondaire import Fenetre_secondaire
import random as rd
from Sponsoring import Sponsoring
from Championnat import Championnat
import csv
import Match
# Ici la définition de la classe


class Controlleur :
    
    def __init__(self, largeur_vue, hauteur_vue) :
        
        self.largeur_vue = largeur_vue
        self.hauteur_vue = hauteur_vue
        self.dico_equipes = {}
        self.gestion_sponsors = Sponsoring()
         # Pour pouvoir l'afficher sur l'interface
        
        self.action_joueur = "Non"
        self.difficulte = None
        self.argent = None # défini par le niveau de difficulté
        self.fame = None     # défini par le niveau de difficulté
        self.tours = 0       # commence à zéro et fais +1 à chaque appui de tour prochain
       
        self.nb_triches = 0
        self.attaque_equipe = None
        self.defense_equipe = None
        self.niveau_equipe = None
    
    def valeur_selon_diff(self, nom_equipe_joueur) : # A COMPLETER
        
        self.nom_equipe_joueur = nom_equipe_joueur
        if self.difficulte == 'facile' :
            print('a')
            self.argent = 150000 # défini par le niveau de difficulté
            self.fame = 50
            self.mercato = Mercato(5, self.difficulte, nom_equipe_joueur)
            self.equipe_joueur = self.mercato.liste_equipes[0]
            self.championnat = Championnat(self.mercato.liste_equipes, self.mercato.liste_equipes[0])
            self.niveau_equipe, self.attaque_equipe, self.defense_equipe = self.mercato.infos_equipe_du_joueur()
            print(self.championnat.classement)
        
        if self.difficulte == 'moyen' :
            self.argent = 100000 # défini par le niveau de difficulté
            self.fame = 30
            self.mercato = Mercato(5, self.difficulte, nom_equipe_joueur)
            self.equipe_joueur = self.mercato.liste_equipes[0]
            self.championnat = Championnat(self.mercato.liste_equipes, self.mercato.liste_equipes[0])
            self.niveau_equipe, self.attaque_equipe, self.defense_equipe = self.mercato.infos_equipe_du_joueur()
    
        if self.difficulte == 'difficile' :
            self.argent = 50000 # défini par le niveau de difficulté
            self.fame = 10
            self.mercato = Mercato(5, self.difficulte, nom_equipe_joueur)
            self.equipe_joueur = self.mercato.liste_equipes[0]
            self.championnat = Championnat(self.mercato.liste_equipes, self.mercato.liste_equipes[0])
            self.niveau_equipe, self.attaque_equipe, self.defense_equipe = self.mercato.infos_equipe_du_joueur()
    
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
        self.nb_triches += 1 # Pour le comptage de points final
    
    
    def donnees_fenetre_sponsors(self) : # A COMPLETER
        """
        récupère les données pour que la fenêtre puisse afficher

        Returns
        -------
        None.

        """
        grande_m, moy_m, petite_m = self.gestion_sponsors.get_sponsors()
        self.liste_sponsors = [grande_m, moy_m, petite_m]
        # fonction qui ouvre la fenêtre avec les données
        
    def confirmation_sponsors(self, i_sponsor):
        """
        On avait dit que le sponsor pouvait refuser donc on va s'en occuper dans cette fonction

        Returns
        -------
        None.

        """
        sponso = self.liste_sponsors[i_sponsor]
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
        self.liste_joueurs_achat, self.liste_indice_achat = self.mercato.recup_liste_achat()
        # fonction qui ouvre la fenêtre avec les données
        return self.liste_joueurs_achat
        
    def confirmation_transfert(self, i_choix_joueurs): # A COMPLETER
        """
        vérifie si le transfert est possible
        """
        transfert_accepte = False        

        if self.liste_joueurs_achat[int(i_choix_joueurs)].valeur < self.budget:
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
            self.niveau_equipe, self.attaque_equipe, self.defense_equipe = self.mercato.infos_equipe_du_joueur()

    
    def execute_choix_action(self) : # A COMPLETER
        
        if self.action_joueur == ('Grosse marque' or 'Moyenne marque' or 'Petite marque') :
            #tk.messagebox.showinfo('Sponsoring', message = "Vous avez choisi de vous faire sponsoriser.\nLa marque va decider si elle accepte ou non.")
            
            if self.action_joueur == 'Grosse marque' :
                print('grosse marque')
                self.confirmation_sponsors(0)
            
            if self.action_joueur == 'Moyenne marque' :
                self.confirmation_sponsors(1)
            
            if self.action_joueur == 'Petite marque' :
                self.confirmation_sponsors(2)
                
        
        if self.action_joueur == ('arbitre' or 'sabotage' or 'blessure') :
            #tk.messagebox.showinfo('Triche', message = "Vous avez choisi de tricher.\nJ'espère que vous n'allez pas vous faire prendre.")
            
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
            self.confirmation_transfert()
            
        if self.action_joueur == "Non" :
            print("lancer le prochain match sans changer quoi que ce soit")
      
    def test_fin_de_partie(self):
        fin = False
        if self.tours == 20: #Valeur au hasard à completer
            fin = True
        return fin
    
    def fin_de_partie(self):
        smm_points = 0
        pts_niveau = self.niveau_equipe * 0.1
        pts_argent = (self.argent + self.mercato.valeur_equipe_du_joueur()) * 1e-5
        pts_fame = self.fame * 0.1
        pts_championnat =  self.championnat.points[self.nom_equipe_joueur] * 0.7 # A COMPLETER Comment avoir les points de l'équipe
        smm_points = pts_niveau + pts_argent + pts_fame + pts_championnat
        
        # BONUS
        if self.championnat.classement[0] == self.mercato.liste_equipes[0]:
            smm_points += 15
        if self.fame > 99:
            smm_points += 15
        if self.nb_triches == 0:
            smm_points += 10
        if self.difficulte == 'moyen':
            smm_points += 5
        if self.difficulte == 'difficile':
            smm_points += 10
        if """points de l'équipe == 54 le max je crois""": # A COMPLETER
            smm_points += 20
        
        resultats = []
        resultats.append([self.equipe_joueur, smm_points]) # A COMPLETER Faudra récupérer le nom de l'équipe quelque part
        with open("data/score.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(resultats) 
        
        
    def lance_match(self) : # il reste juste à intégrer la triche
    
        #on cherche d'abord le match exact à simuler pour le joueur dans calendrier
        match = False
        while match == False:
            for numero_match, match in self.championnat.calendrier[f"{self.championnat.journee_championnat}"].items():
                
                if match["domicile"] == self.equipe_joueur:
                    match = str(numero_match)
                    
                if match["extérieur"] == self.equipe_joueur:
                    match = str(numero_match)
        
        #on initialise le match du joueur
        match_joueur = Match.Match(self.championnat.calendrier[f"{self.championnat.journee_championnat}"][match]["domicile"], self.championnat.calendrier[f"{self.championnat.journee_championnat}"][match]["extérieur"], self.equipe_joueur)
        
        #ici on fait tourner tout le match du joueur (c'est ici qu'il faudra intégrer la simulation de la triche)
        tour = 1
        while tour < 6:
            match_joueur.tour(self.action_joueur)  #!!!! ATTENTION ICI FAUT METTRE LA TRICHE SI Y EN A MAIS JSP OU ELLE EST
            tour += 1
"""        
        #but en or en cas d'égalité
        if match_joueur["score"][0] == match_joueur["score"][1]:
<<<<<<< HEAD
            gagnant = rd.randint(0, 1)
=======
            gagnant = random.randint(0, 1)
>>>>>>> main
            match_joueur["score"][gagnant] += 1
        
        #on détermine le vainqueur
        if match_joueur["score"][0] > match_joueur["score"][1]: 
            match_joueur["vainqueur"] = match_joueur["domicile"]
        else:
            match_joueur["vainqueur"] = match_joueur["extérieur"]
        
        #ici on fait tourner tout le championnat
        self.championnat.simule_journee_match(match_joueur["vainqueur"], match_joueur["score"])
        
"""      
"""  
    def test_fin_de_partie(self) : # A COMPLETER
    
    def tour_suivant(self):
        self.tours += 1
    
"""


   
        