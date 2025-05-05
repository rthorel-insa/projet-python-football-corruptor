class Championnat :
    def __init__(self, liste_equipes):
        
        #définition des variables de la classe
        self.liste_equipes = liste_equipes
        self.points = dict()
        self.classement = list() #on remplira le classement à l'issu de la première journée de championnat
    
        #on initialise les points de toutes les équipes à 0
        for i in range(len(liste_equipes)):
            self.points[liste_equipes[i]] = 0
            