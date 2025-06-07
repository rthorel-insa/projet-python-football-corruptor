from Performance_aleatoire import calcul_perf_aleatoires
import random

class Match:
    def __init__(self, domicile, exterieur, equipe_joueur):
        #on initialise les variables du match
        self.domicile = domicile
        self.exterieur = exterieur
        self.equipe_joueur = equipe_joueur
        
        #le match commence sans vainqueur et sur le score de 0 à 0
        self.score = [0,0]
        self.vainqueur = 0
        
        #on récupère la liste des joueurs de chaque équipe
        self.liste_joueurs_domicile = list(domicile.dico_equipe.keys())
        self.liste_joueurs_exterieur = list(exterieur.dico_equipe.keys())
        
        #ici on calcule les performances défensives et offensives des deux équipes, ainsi que les écarts types sur ces valeurs (voir classe équipe)
        self.domicile.calcul_perf()
        self.exterieur.calcul_perf()
        
        #on traque les tours passés au cours d'un match
        self.tour_passe = 0
        
    def tour(self, action_joueur):
        """
        Cette fonction a pour but de simuler un tour du match. Au cours de ce tour, on calcule une performance aléatoire à l'aide d'une gaussienne
        pour la défense et pour l'attaque de chaque équipe

        Input :
            action_joueur : str; determine le choix qu'a fait le joueur
        Output :
            None
        """
        #ici on appelle pour chaque aspect du jeu de chaque équipe la fonction issue de performance aléatoire
        #c'est à dire qu'on obtient un score sur un gaussienne ayant pour moyenne la performance de base de l'équipe dans le secteur
        #dont il est question, avec un écart type calculé à partir des performances individuelles des joueurs
        perf_att_domicile = calcul_perf_aleatoires(self.domicile.perf_attaque, self.domicile.s_attaque, self.liste_joueurs_domicile) 
        perf_def_domicile = calcul_perf_aleatoires(self.domicile.perf_defense, self.domicile.s_defense, self.liste_joueurs_domicile) 
        
        perf_att_exterieur = calcul_perf_aleatoires(self.exterieur.perf_attaque, self.exterieur.s_attaque, self.liste_joueurs_exterieur) 
        perf_def_exterieur = calcul_perf_aleatoires(self.exterieur.perf_defense, self.exterieur.s_defense, self.liste_joueurs_exterieur) 
        
        if self.tour_passe == 0 : # Tout ça ne doit se faire qu'une fois, au premier tour
        
        #ici, on vérifie si le joueur a pris une option de triche, le cas échéant, on truque le match
            if self.domicile == self.equipe_joueur:
                #si corruption de l'arbitre, on commence avec un but en plus
                if action_joueur == "arbitre":
                    self.score[0] += 1
                #si sabotage ou blessure, les statistiques de l'équipe adverse sont modifiées
                if action_joueur == "sabotage":
                    self.exterieur.perf_attaque -= 10
                    self.exterieur.perf_defense -= 10
                if action_joueur == "blessure":
                    self.exterieur.perf_defense -= 20
                    
            elif self.exterieur == self.equipe_joueur :
                if action_joueur == "arbitre":
                    self.score[1] += 1
                if action_joueur == "sabotage":
                    self.domicile.perf_attaque -= 10
                    self.domicile.perf_defense -= 10
                if action_joueur == "blessure":
                    self.domicile.perf_defense -= 20   
        
        #ici : le corps du match : on prend un nombre entre 0 et 1, si il est inférieur au coefficient d'attaque de l'équipe (qui prend en compte
        #la perf d'attaque de l'équipe et la perf de défense de l'adversaire), l'équipe qui attaque aura 50% de marquer
        if random.random() < perf_att_domicile/(perf_att_domicile + perf_def_exterieur):
            chance = random.randint(1,10)
            if chance > 5:
                self.score[0] += 1
            
        if random.random() < perf_att_exterieur/(perf_att_exterieur + perf_def_domicile):
            chance = random.randint(1,10)
            if chance > 5:
                self.score[1] += 1
            
        self.tour_passe += 1 #permet d'avoir l'avancée des tours
        
        if self.tour_passe == 6 :
            if self.domicile == self.equipe_joueur:
                #si corruption de l'arbitre, on commence avec un but en plus
                if action_joueur == "arbitre":
                    self.score[0] += 1
                #si sabotage ou blessure, les statistiques de l'équipe adverse sont modifiées
                if action_joueur == "sabotage":
                    self.exterieur.perf_attaque += 10
                    self.exterieur.perf_defense += 10
                if action_joueur == "blessure":
                    self.exterieur.perf_defense += 20
                    
            elif self.exterieur == self.equipe_joueur :
                if action_joueur == "arbitre":
                    self.score[1] += 1
                if action_joueur == "sabotage":
                    self.domicile.perf_attaque += 10
                    self.domicile.perf_defense += 10
                if action_joueur == "blessure":
                    self.domicile.perf_defense += 20

    def simulation_match(self):
        """
        Methode qui ne sert qu'a simuler les matchs des equipes non joueur.
        
        Output :
            self.score : list; liste contenant le score du match
            self.vainqueur : Objet Equipe; permet de connaitre le vainqueur des matchs simulés
        """
        nb_tour = 0
        
        #on fait défiler les 6 tours du matchs, sans actions extérieurs (pas de corruption dans les matchs externes)
        while nb_tour < 6:
            self.tour("pas d action")
            nb_tour += 1
        
        #on vérifie que les scores soient différents (pas d'égalités dans les matchs)
        #le cas échéant, on gère l'égalité avec un "but en or", on prend aléatoirement soit 1 soit 0 pour déterminer le vainqueur
        if self.score[0] == self.score[1]:
            gagnant = random.randint(0, 1)
            self.score[gagnant] += 1
            
            if gagnant :
                self.vainqueur = self.exterieur
            else :
                self.vainqueur = self.domicile
        
        else:
            if self.score[0] > self.score[1]:
                self.vainqueur = self.domicile
            else:
                self.vainqueur = self.exterieur
                
            
        return self.score, self.vainqueur
                
