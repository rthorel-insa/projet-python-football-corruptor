from Match import Match

class Championnat :

    def __init__(self, liste_equipes, equipe_joueur):
        
        #définition des variables de la classe
        self.equipe_joueur = equipe_joueur
        self.liste_equipes = liste_equipes
        self.points = dict()
        self.classement = list() #on remplira le classement à l'issu de la première journee de championnat
        self.journee_championnat = 1
    
        #on initialise les points de toutes les équipes à 0
        for i in range(len(liste_equipes)):
            self.points[liste_equipes[i]] = 0
        
        self.calendrier = self.programmation_championnat()
        self.etablir_classement_init()
        
    def etablir_classement_init(self) :
        for equipe in self.liste_equipes :
            self.classement.append([equipe.nom, 0]) #de la forme [nom equipe, nbr points]
            

  
  
    def programmation_championnat(self):
        #on définit toutes les journees de championnat à l'avance
        equipes = self.liste_equipes
        calendrier = dict()
        matchs_journee = dict()
        
        for journee in range(1, len(equipes)):
            
            matchs_journee[f"{journee}"] = dict() #cree un sous dictionnaire pour chaque journee
            #phase aller
            
            for i in range(5):
                matchs_journee[f"{journee}"][str(i)] = dict() #cree un sous-sous dictionnaire qui couple les equipes domiciles et extérieures
                
                domicile = equipes[i]
                extérieur = equipes[len(equipes) - i - 1]
                matchs_journee[f"{journee}"][str(i)]["domicile"] = domicile
                matchs_journee[f"{journee}"][str(i)]["extérieur"] = extérieur
                matchs_journee[f"{journee}"][str(i)]["score"] = [0,0]
                matchs_journee[f"{journee}"][str(i)]["vainqueur"] = 0
                equipes = [equipes[0]] + [equipes[-1]] + equipes[1:-1]
        #phase retour
        
       
        
        for journee in range(len(equipes), 2 * len(equipes) - 1):
    
            matchs_journee[f"{journee}"] = dict() #cree un sous dictionnaire pour chaque journee
            
            for i in range(5):
                
                matchs_journee[f"{journee}"][str(i)] = dict() #cree un sous-sous dictionnaire qui couple les equipes domiciles et extérieures
                
                matchs_journee[f"{journee}"][str(i)]["domicile"] = matchs_journee[f"{journee - (len(equipes) - 1)}"][str(i)]["extérieur"]
                matchs_journee[f"{journee}"][str(i)]["extérieur"] = matchs_journee[f"{journee - (len(equipes) - 1)}"][str(i)]["domicile"]
                matchs_journee[f"{journee}"][str(i)]["score"] = [0,0]
                matchs_journee[f"{journee}"][str(i)]["vainqueur"] = 0
        return calendrier
    
    def simule_journee_match(self, vainqueur_match_joueur, score_match_joueur):
        self.classement = list()
        max_points = 0
        equipes = self.liste_equipes
        
        
        for i in range(5):
            domicile = self.calendrier[f"{self.journee_championnat}"][str(i)]["domicile"]
            exterieur = self.calendrier[f"{self.journee_championnat}"][str(i)]["extérieur"]
            
            #on ne simule que les matchs dans lesquels le joueur n'intervient pas 
            if domicile != self.equipe_joueur and exterieur != self.equipe_joueur:
                match_rdm = Match(domicile, exterieur, self.equipe_joueur)
                
                self.calendrier[f"{self.journee_championnat}"][str(i)]["score"], self.calendrier[f"{self.journee_championnat}"][str(i)]["vainqueur"]  = match_rdm.simulation_match(domicile, exterieur)
                self.points[self.calendrier[f"{self.journee_championnat}"][str(i)]["vainqueur"]] += 3
                
            #on intègre les résultats du match du joueur
            else:
                self.calendrier[f"{self.journee_championnat}"][str(i)]["vainqueur"] = vainqueur_match_joueur
                self.points[vainqueur_match_joueur] += 3
         
        while len(equipes) > 1:
            meilleur_reste = 0
            for i in range(equipes):
                if self.points[equipes[i]] > max_points:
                    meilleur_reste = i
            self.classement.append(equipes.pop(meilleur_reste))
        
        self.journee_championnat += 1
            
        
    
                
                
            
            
        
        
      