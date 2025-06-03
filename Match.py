from Performance_aleatoire import calcul_perf_aleatoires
import random

class Match:
    def __init__(self, domicile, exterieur, equipe_joueur):
        self.domicile = domicile
        self.exterieur = exterieur
        self.equipe_joueur = equipe_joueur
        self.score = [0,0]
        self.vainqueur = 0
        self.liste_joueurs_domicile = list(domicile.dico_equipe.keys())
        self.liste_joueurs_exterieur = list(exterieur.dico_equipe.keys())
        self.domicile.calcul_perf()
        self.exterieur.calcul_perf()
        
        self.tour_passe = 0
        
    def tour(self, action_joueur):
        
        perf_att_domicile = calcul_perf_aleatoires(self.domicile.perf_attaque, self.domicile.s_attaque, self.liste_joueurs_domicile) 
        perf_def_domicile = calcul_perf_aleatoires(self.domicile.perf_defense, self.domicile.s_defense, self.liste_joueurs_domicile) 
        
        perf_att_exterieur = calcul_perf_aleatoires(self.exterieur.perf_attaque, self.exterieur.s_attaque, self.liste_joueurs_exterieur) 
        perf_def_exterieur = calcul_perf_aleatoires(self.exterieur.perf_defense, self.exterieur.s_defense, self.liste_joueurs_exterieur) 
        
        if self.tour_passe == 0 : # Tout ça ne doit se faire qu'une fois, au premier tour
            if self.domicile == self.equipe_joueur:
                if action_joueur == "arbitre":
                    self.score[0] += 1
                if action_joueur == "sabotage":
                    perf_att_exterieur -= 10
                    perf_def_exterieur -= 10
                if action_joueur == "blessure":
                    perf_def_exterieur -= 20
                    
            elif self.exterieur == self.equipe_joueur :
                if action_joueur == "arbitre":
                    self.score[1] += 1
                if action_joueur == "sabotage":
                    perf_att_domicile -= 10
                    perf_def_domicile -= 10
                if action_joueur == "blessure":
                    perf_def_domicile -= 20   
        
        if random.random() < perf_att_domicile/(perf_att_domicile + perf_def_exterieur):
            chance = random.randint(1,10)
            if chance > 5:
                self.score[0] += 1
            
        if random.random() < perf_att_exterieur/(perf_att_exterieur + perf_def_domicile):
            chance = random.randint(1,10)
            if chance > 5:
                self.score[1] += 1
            
        self.tour_passe += 1 #permet d'avoir l'avancée des tours

    def simulation_match(self):  #!!!!!sert uniquement pour les match n'incluant pas l'équipe du joueur!!!!!
        nb_tour = 0
    
        while nb_tour < 6:
            self.tour("pas d action")
            nb_tour += 1
            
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
                
