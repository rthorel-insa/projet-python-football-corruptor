from Performance_aleatoire import calcul_perf_aleatoires
import random

class match:
    def __init__(self, domicile, exterieur):
        self.domicile = domicile
        self.exterieur = exterieur
        self.score = [0,0]
        self.vainqueur = 0
        self.liste_joueurs_domicile = list(domicile.dico_equipe.keys())
        self.liste_joueurs_exterieur = list(exterieur.dico_equipe.keys())
        domicile.calcul_perf()
        exterieur.calcul_perf()
        
    def tour(self):
        
        perf_att_domicile = calcul_perf_aleatoires(self.domicile["perf_attaque"], self.domicile["s_attaque"], self.liste_joueurs_domicile)
        perf_def_domicile = calcul_perf_aleatoires(self.domicile["perf_defense"], self.domicile["s_defense"], self.liste_joueurs_domicile)
        
        perf_att_exterieur = calcul_perf_aleatoires(self.exterieur["perf_attaque"], self.exterieur["s_attaque"], self.liste_joueurs_exterieur)
        perf_def_exterieur = calcul_perf_aleatoires(self.exterieur["perf_defense"], self.exterieur["s_defense"], self.liste_joueurs_exterieur)
        
        if random.random() < perf_att_domicile/(perf_att_domicile + perf_def_exterieur):
            self.score[0] += 1
            
        if random.random() < perf_att_exterieur/(perf_att_exterieur + perf_def_domicile):
            self.score[1] += 1
        