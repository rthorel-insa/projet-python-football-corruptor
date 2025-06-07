#Ici se feront tous les imports
import tkinter as tk
import Equipe
from Mercato import Mercato
from Fenetre_secondaire import Fenetre_secondaire
import random as rd
from Sponsoring import Sponsoring
from Championnat import Championnat
import csv
from Match import Match
from Fenetre_match import Fenetre_match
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
        
        self.sponsor_actuel = None
        self.nb_tours_sponsor = 0

        
        self.nb_triches = 0
        self.attaque_equipe = None
        self.defense_equipe = None
        self.niveau_equipe = None
        self.points_equipe = 0
    
    def valeur_selon_diff(self, nom_equipe_joueur) :
        """
        Permet d'initailiser le jeu selon les choix fait par le joueur dans la fenêtre initiale

        Input :
        nom_equipe_joueur : str
                            nom que le joueur a choisi pour son équipe

        output : None
        """

        self.nom_equipe_joueur = nom_equipe_joueur

        if self.difficulte == 'facile' :
            #print('a')
            self.argent = 150000 # défini par le niveau de difficulté
            self.fame = 50
            self.mercato = Mercato(5, self.difficulte, nom_equipe_joueur)
            self.equipe_joueur = self.mercato.liste_equipes[0]
            self.championnat = Championnat(self.mercato.liste_equipes, self.mercato.liste_equipes[0])
            self.niveau_equipe, self.attaque_equipe, self.defense_equipe = self.mercato.infos_equipe_du_joueur()
            #print(self.championnat.classement)
        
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
        return self.liste_sponsors
        
    def confirmation_sponsors(self, choix):
        """
        En fonction du choix du joueur et de l'état de son équipe, il a plus ou moins de chance d'avoir le sponsor choisi.
        Cette fonction va simuler si le sponsor accepte de sponsoriser le joueur ou non.

        Input : choix : str, donne le choix fait de sponsor fait par le joueur

        Returns
        -------
        None.

        """
        
        if choix == "Grosse marque":
            i_sponsor = 0
        elif choix == "Moyenne marque":
            i_sponsor = 1
        elif choix == "Petite marque":
            i_sponsor = 2
         
        sponso = self.liste_sponsors[i_sponsor]
        sponsor_signe = self.gestion_sponsors.signature(self.fame, sponso.note)
        if sponsor_signe:
            self.argent += sponso.argent
            self.fame += sponso.fame
            self.sponsor_actuel = sponso.nom

            self.nb_tours_sponsor = rd.randint(2,5)
        return sponsor_signe, self.nb_tours_sponsor

    def donnees_fenetre_achat_joueur(self): 
        """
        récupère les données pour que la fenêtre puisse les afficher
        """

        self.liste_joueurs_achat, self.liste_indice_achat = self.mercato.recup_liste_achat()
        return self.liste_joueurs_achat
        
    def confirmation_transfert(self, i_choix_joueurs): # A COMPLETER
        """
        vérifie si le transfert est possible

        Input :
        i_choix_joueur : int, indice du joueur choisi dans la liste des joueur disponible à l'achat
        """

        transfert_accepte = False        

        if self.liste_joueurs_achat[int(i_choix_joueurs)].valeur < self.argent:
            transfert_accepte = True
        
        return transfert_accepte
    
    def remplacement_joueur(self, nv_joueur, nom_joueur_actuel, i_joueur_dans_liste_achat): # A COMPLETER
        """
        Remplace le joueur d'une équipe par celui acheté
        
        Input :
        nv_joueur : Objet joueur
                    Le joueur qui a été acheté
        nom_joueur_actuel : str
                            Joueur de l'équipe qui est rmeplacé

        Output :
        None
        """ 

        self.equipe_joueur = self.mercato.transfert(nv_joueur, nom_joueur_actuel, self.liste_indice_achat[i_joueur_dans_liste_achat])
        self.niveau_equipe, self.attaque_equipe, self.defense_equipe = self.mercato.infos_equipe_du_joueur()
        self.argent -= nv_joueur.valeur
    
    def execute_choix_action(self) :
        """
        Méthode appelée dans la fenetre principale qui permet de lancer le match en fonction des choix du joueur
        """

        self.lance_match()
                  
    def test_fin_de_partie(self):
        """
        Cette methode verifie a chaque tour que nous n'avons pas atteint la fin du jeu.
        Le nombre de tours dépend de la taille du dictionnaire calendrier.
        """

        if (self.tours) == 19:
            self.fin_de_partie()
    
    def fin_de_partie(self):
        """
        Cette méthode gère la fin de la partie. Elle enregistre le score du joueur et lance un affichage final avec les meilleurs joueurs.
        """
        
        self.smm_points = 0
        pts_niveau = self.niveau_equipe * 0.1
        pts_argent = (self.argent + self.mercato.valeur_equipe_du_joueur()) * 1e-5
        pts_fame = self.fame * 0.1
        pts_championnat =  self.championnat.points[self.nom_equipe_joueur] * 0.7 
        self.smm_points = pts_niveau + pts_argent + pts_fame + pts_championnat
        
        # BONUS
        if self.championnat.classement[0] == self.mercato.liste_equipes[0]:
            self.smm_points += 15
        if self.fame > 99:
            self.smm_points += 15
        if self.nb_triches == 0:
            self.smm_points += 10
        if self.difficulte == 'moyen':
            self.smm_points += 5
        if self.difficulte == 'difficile':
            self.smm_points += 10
        if self.championnat.points[self.nom_equipe_joueur] == 54:
            self.smm_points += 20
        
        resultats = []
        resultats.append([self.equipe_joueur.nom, self.smm_points]) 
        with open("data/score.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(resultats)
        
        self.top_5 = [("-----",0)]*5
        liste_score = []
        with open("data/score.csv", "r", newline="") as f:
            reader = csv.reader(f, delimiter=',')
            for row in reader:
                liste_score.append((row[0], float(row[1])))
        
        liste_score = self.mercato.tri(liste_score, "s")
        if len(liste_score) < 5:
            for i in range(len(liste_score)):
                self.top_5[i] = liste_score[i]
        else:
            for i in range(5):
                self.top_5[i] = liste_score[i]
        
        fenetre_de_fin = Fenetre_secondaire(self, "fin")
        fenetre_de_fin.fenetre_fin(self.smm_points, self.top_5)
        fenetre_de_fin.mainloop()

        #tk.messagebox.showinfo(title = 'Fin du jeu', message = f'Bravo vous avez fini votre partie.\nVoici votre score : {smm_points}\n Voici le classement des joueurs : \n 1. {top_5[0][0]} : {top_5[0][1]} \n 2. {top_5[1][0]} : {top_5[1][1]} \n 3. {top_5[2][0]} : {top_5[2][1]} \n 4. {top_5[3][0]} : {top_5[3][1]} \n 5. {top_5[4][0]} : {top_5[4][1]}')
        self.vue.destroy()
     
    def get_liste_attrib_eq(self):
        """
        Méthode utilisée dans la fenetre secondaire pour gérer le transfert d'un joueur d'une équipe vers une autre.
        """

        nom_joueurs = []
        att_joueurs = []
        def_joueurs = []
        val_joueurs = []
        for joueur in self.equipe_joueur.dico_equipe.values():
            nom_joueurs.append(joueur.nom)
            att_joueurs.append(joueur.attaque)
            def_joueurs.append(joueur.defense)
            val_joueurs.append(joueur.valeur)
        
        return nom_joueurs, att_joueurs, def_joueurs, val_joueurs
        
    def lance_match(self) :
        """
        Une que tous les choix du joueurs ont été fait et intégré, on lance son prochain match.
        On crée une fenetre secondaire match qui permet de gérer l'affcihage de celui ci.
        """
    
        #on cherche d'abord le match exact à simuler pour le joueur dans calendrier
        n_match_joueur = False
        while n_match_joueur == False:
            for numero_match, match in self.championnat.calendrier[f"{self.championnat.journee_championnat}"].items():
                
                if match["domicile"] == self.equipe_joueur:
                    n_match_joueur = str(numero_match)
                    
                elif match["extérieur"] == self.equipe_joueur:
                    n_match_joueur = str(numero_match)
           
        #on initialise le match du joueur
        self.match_joueur = Match(self.championnat.calendrier[f"{self.championnat.journee_championnat}"][n_match_joueur]["domicile"], self.championnat.calendrier[f"{self.championnat.journee_championnat}"][n_match_joueur]["extérieur"], self.equipe_joueur)
        
        fenetre_match = Fenetre_match(self.match_joueur, self) #on donne le controlleur à la fenetre
        
    def simuler_les_matchs(self, nom_vainqueur, score) :
        """
        Méthode appelée dans la classe Fenetre_match à la fin du match du joueur pour simuler les matchs des autres équipes.
        """

        self.championnat.simule_journee_match(nom_vainqueur, score)
        self.tours = self.championnat.journee_championnat
        
        if self.match_joueur.vainqueur == self.equipe_joueur:
            if self.difficulte == 'difficile':               
                self.argent += 50000
                self.fame += 5     
            elif self.difficulte == 'moyen':
                self.argent += 30000
                self.fame += 3
            elif self.difficulte == 'facile':
                self.fame += 1
                self.argent += 20000
        else:
            self.fame -= 1
           

        self.vue.mise_a_jour() 
        
        print('###########')
        print()
        
        if self.nb_tours_sponsor == 0 :
            print('Vous pouvez vous faire sponsoriser')
            self.sponsor_actuel = None
        else :
            print('Vous ne pouvez pas vous faire sponsoriser')
            self.nb_tours_sponsor -=1
            
        self.action_joueur = 'Non'
        self.test_fin_de_partie()
        
        print()
        print(f"Nous sommes à la journée {self.tours} sur 18 \nLe jeu s'arretera à la journée 19")
        print()
        print('###########')
        print()
        

if __name__ == '__main__' :
    controlleur = Controlleur(1500, 1200)
    controlleur.championnat = ()
    calendrier = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18]
    controlleur.tours = 19
    controlleur.test_fin_de_partie()
    



   
        