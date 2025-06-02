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
        domicile.calcul_perf()
        exterieur.calcul_perf()
        
    def tour(self, action_joueur, nb_tour):
        
        perf_att_domicile = calcul_perf_aleatoires(self.domicile.perf_attaque, self.domicile.s_attaque, self.liste_joueurs_domicile) 
        perf_def_domicile = calcul_perf_aleatoires(self.domicile.perf_defense, self.domicile.s_defense, self.liste_joueurs_domicile) 
        
        perf_att_exterieur = calcul_perf_aleatoires(self.exterieur.perf_attaque, self.exterieur.s_attaque, self.liste_joueurs_exterieur) 
        perf_def_exterieur = calcul_perf_aleatoires(self.exterieur.perf_defense, self.exterieur.s_defense, self.liste_joueurs_exterieur) 
        
        if nb_tour == 0 : # Tout ça ne doit se faire qu'une fois, au premier tour
            if self.domicile == self.equipe_joueur:
                if action_joueur == "arbitre":
                    self.score[0] += 1
                if action_joueur == "sabotage":
                    perf_att_exterieur -= 10
                    perf_def_exterieur -= 10
                if action_joueur == "blessure":
                    perf_def_exterieur -= 20
                    
            else:
                if action_joueur == "arbitre":
                    self.score[1] += 1
                if action_joueur == "sabotage":
                    perf_att_domicile -= 10
                    perf_def_domicile -= 10
                if action_joueur == "blessure":
                    perf_def_domicile -= 20   
        
        if random.random() < perf_att_domicile/(perf_att_domicile + perf_def_exterieur): 
            self.score[0] += 1
            
        if random.random() < perf_att_exterieur/(perf_att_exterieur + perf_def_domicile):
            self.score[1] += 1

    def simulation_match(self):  #!!!!!sert uniquement pour les match n'incluant pas l'équipe du joueur!!!!!
        nb_tour = 0
        while nb_tour < 6:
            self.match.tour("pas d_aciton", nb_tour)
                
        if self.score[0] == self.score[1]:
            gagnant = random.randint(0, 1)
            self.score[gagnant] += 1
        
        else:
            if self.score[0] > self.score[1]:
                self.vainqueur = self.domicile
            else:
                self.vainqueur = self.exterieur
            
            
        return self.score, self.vainqueur
                
