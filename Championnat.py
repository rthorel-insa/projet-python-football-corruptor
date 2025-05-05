class Championnat :
    def __init__(self, liste_equipes):
        
        #définition des variables de la classe
        self.liste_equipes = liste_equipes
        self.points = dict()
        self.classement = list() #on remplira le classement à l'issu de la première journée de championnat
        self.match_joués = dict()
        self.journée_championnat = 0
    
        #on initialise les points de toutes les équipes à 0
        for i in range(len(liste_equipes)):
            self.points[liste_equipes[i]] = 0
        
        # dans match joué, chaque équipe correspondra à une clé du dico principal, associée à un dictionnaire
        # dans ce dictionnaire, chaque clé sera une équipe affrontée associée à défaite ou victoire
        for i in range(len(liste_equipes)):
            self.match_joués[liste_equipes[i]] = dict() 
            self.match_joués[liste_equipes[i]]["aller"] = dict()
            self.match_joués[liste_equipes[i]]["retour"] = dict()
            
    def programmation_journée():
        #cette fonction renvoie les matchs programmés pour la journée courante
            
    def simule_journee_match(self, vainqueur_match_joueur):
        