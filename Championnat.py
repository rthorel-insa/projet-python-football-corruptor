class Championnat :
    def __init__(self, liste_equipes, equipe_joueur):
        
        #définition des variables de la classe
        self.equipe_joueur = equipe_joueur
        self.liste_equipes = liste_equipes
        self.points = dict()
        self.classement = list() #on remplira le classement à l'issu de la première journée de championnat
        self.journée_championnat = 1
    
        #on initialise les points de toutes les équipes à 0
        for i in range(len(liste_equipes)):
            self.points[liste_equipes[i]] = 0
            
        self.calendrier = self.programmation_championnat()
  
    def programmation_championnat(self):
        #on définit toutes les journées de championnat à l'avance
        equipes = self.liste_equipes
        calendrier = dict()
        for journée in range(1, len(equipes)):
            matchs_journée = dict()
            #phase aller
            for i in range(5):
                domicile = equipes[i]
                extérieur = equipes[len(equipes) - i - 1]
                matchs_journée[journée][i]["domicile"] = domicile
                matchs_journée[journée][i]["extérieur"] = extérieur
                matchs_journée[journée][i]["score"] = [0,0]
                matchs_journée[journée][i]["vainqueur"] = 0
                equipes = [equipes[0]] + [equipes[-1]] + equipes[1:-1]
        #phase retour
        for journée in range(len(equipes), 2 * len(equipes) - 1):
            matchs_journée = dict()
            for i in range(5):
                matchs_journée[journée][i]["domicile"] = matchs_journée[journée - (len(equipes) - 1)][i]["extérieur"]
                matchs_journée[journée][i]["extérieur"] = matchs_journée[journée - (len(equipes) - 1)][i]["domicile"]
                matchs_journée[journée][i]["score"] = [0,0]
                matchs_journée[journée][i]["vainqueur"] = 0
        return calendrier
    
    def simule_journee_match(self, vainqueur_match_joueur, score_match_joueur):
        self.classement = list()
        max_points = 0
        equipes = self.liste_equipes
        
        
        for i in range(5):
            domicile = self.calendrier[self.journée_championnat][i]["domicile"]
            exterieur = self.calendrier[self.journée_championnat][i]["extérieur"]
            
            #on ne simule que les matchs dans lesquels le joueur n'intervient pas 
            if domicile != self.equipe_joueur and exterieur != self.equipe_joueur:
                self.calendrier[self.journée_championnat][i]["score"], self.calendrier[self.journée_championnat][i]["vainqueur"]  = simulation_match(domicile, exterieur)
                self.points[self.calendrier[self.journée_championnat][i]["vainqueur"]] += 3
                
            #on intègre les résultats du match du joueur
            else:
                self.calendrier[self.journée_championnat][i]["vainqueur"] = vainqueur_match_joueur
                self.points[vainqueur_match_joueur] += 3
         
        while len(equipes) > 1:
            meilleur_reste = 0
            for i in range(equipes):
                if self.points[equipes[i]] > max_points:
                    meilleur_reste = i
            self.classement.append(equipes.pop(meilleur_reste))
        
        self.journée_championnat += 1
            
            
                
                
            
            
        
        
      