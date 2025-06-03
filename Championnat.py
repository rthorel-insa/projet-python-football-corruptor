from Match import Match
from Mercato import Mercato

class Championnat :

    def __init__(self, liste_equipes, equipe_joueur):
        
        #définition des variables de la classe
        self.equipe_joueur = equipe_joueur
        self.liste_equipes = liste_equipes
        self.points = dict()
        self.classement = list() #on remplira le classement à l'issu de la première journee de championnat
        self.journee_championnat = 1
    
        #on initialise les points de toutes les équipes à 0
        for i in range(len(self.liste_equipes)):
            self.points[self.liste_equipes[i].nom] = 0
            
            #print(self.liste_equipes[i].nom)
        
        self.calendrier = self.programmation_championnat()
        self.etablir_classement_init()
        self.adversaire_suivant = self.calendrier["1"]["0"]["extérieur"] #C'est mieux d'avoir l'objet
        #self.adversaire_suivant = self.calendrier["1"]["0"]["extérieur"].nom

        #self.afficher_calendrier()
        
    def afficher_calendrier(self) :
        journee = 1
        while journee < (len(self.calendrier)+1) :
        
            print(journee)
            print()
            
            
            for i in range(5) :
                
                #print(self.calendrier[str(journee)][str(i)])
                #print()
                
                print(self.calendrier[str(journee)][str(i)]['domicile'].nom)
                print(self.calendrier[str(journee)][str(i)]['extérieur'].nom)
                
                print("################")
                
            journee += 1
    

    def etablir_classement_init(self) :
        for equipe in self.liste_equipes :
            self.classement.append([equipe.nom, 0]) #de la forme [nom equipe, nbr points]

  
    def programmation_championnat(self):
        #on définit toutes les journees de championnat à l'avance
        equipes = self.liste_equipes
        calendrier = dict()

        #phase aller
        for journee in range(1, len(equipes)):
            
            calendrier[f"{journee}"] = dict() #cree un sous dictionnaire pour chaque journee
            
            for i in range(5):
                calendrier[f"{journee}"][str(i)] = dict() #cree un sous-sous dictionnaire qui couple les equipes domiciles et extérieures
                
                domicile = equipes[i]
                extérieur = equipes[len(equipes) - i - 1]
                
                calendrier[f"{journee}"][str(i)]["domicile"] = domicile
                calendrier[f"{journee}"][str(i)]["extérieur"] = extérieur
                calendrier[f"{journee}"][str(i)]["score"] = [0,0]
                calendrier[f"{journee}"][str(i)]["vainqueur"] = 0
            
            equipes = equipes[2:] + equipes[0:2] #la on décale les equipes
            
        #phase retour
        for journee in range(len(equipes), 2 * len(equipes) - 1):
    
            calendrier[f"{journee}"] = dict() #cree un sous dictionnaire pour chaque journee
            
            for i in range(5):
                
                calendrier[f"{journee}"][str(i)] = dict() #cree un sous-sous dictionnaire qui couple les equipes domiciles et extérieures
                
                calendrier[f"{journee}"][str(i)]["domicile"] = calendrier[f"{journee - (len(equipes) - 1)}"][str(i)]["extérieur"]
                calendrier[f"{journee}"][str(i)]["extérieur"] = calendrier[f"{journee - (len(equipes) - 1)}"][str(i)]["domicile"]
                calendrier[f"{journee}"][str(i)]["score"] = [0,0]
                calendrier[f"{journee}"][str(i)]["vainqueur"] = 0
                
            equipes = equipes[1:] + [equipes[0]] #la on décale les equipes
                
        return calendrier
    
    def simule_journee_match(self, vainqueur_match_joueur, score_match_joueur):
        self.classement = list()
        max_points = 0
        equipes = self.liste_equipes.copy()
        
        self.afficher_match_journee()
        
        for i in range(5):
            
            domicile = self.calendrier[f"{self.journee_championnat}"][str(i)]["domicile"]
            exterieur = self.calendrier[f"{self.journee_championnat}"][str(i)]["extérieur"]
            
            #on ne simule que les matchs dans lesquels le joueur n'intervient pas 
            if domicile != self.equipe_joueur and exterieur != self.equipe_joueur:
                
                match_rdm = Match(domicile, exterieur, self.equipe_joueur)
                
                self.calendrier[f"{self.journee_championnat}"][str(i)]["score"], self.calendrier[f"{self.journee_championnat}"][str(i)]["vainqueur"]  = match_rdm.simulation_match()
                
                nom_vainqueur = self.calendrier[f"{self.journee_championnat}"][str(i)]["vainqueur"].nom
                
                #print(f'le vainqueur est {nom_vainqueur}')
                
                self.points[nom_vainqueur] += 3
              
                
            #on intègre les résultats du match du joueur
            else:
                self.calendrier[f"{self.journee_championnat}"][str(i)]["vainqueur"] = vainqueur_match_joueur
                
                self.points[vainqueur_match_joueur] += 3
            
            #print()
        print('DANS CHAMPIONNAT')
        while len(equipes) > 1:
            
            max_points = 0
            indice_meilleur = 0
            
            for i in range(len(equipes)):
                if self.points[equipes[i].nom] > max_points:
                    
                    indice_meilleur = i
                    max_points = self.points[equipes[i].nom]
            
            nom_meilleur = equipes.pop(indice_meilleur).nom
            
            print(nom_meilleur)
            
            self.classement.append((nom_meilleur, self.points[nom_meilleur]))
            
            print(self.classement)
            print()
        print('FIN DE DANS CHAMPIONNAT')
        self.journee_championnat += 1
        
        adversaire_trouve = False
        while adversaire_trouve == False:
            
            for match in self.calendrier[f"{self.journee_championnat}"].values():
                
                if match["domicile"] == self.equipe_joueur:
                    self.adversaire_suivant = match["extérieur"]
                    adversaire_trouve = True
                    
                if match["extérieur"] == self.equipe_joueur:
                    self.adversaire_suivant = match["domicile"]
                    adversaire_trouve = True
        """
        print('simulation de journée terminée')
        print(self.points)
        print()
        print()
        """
    
    def afficher_match_journee(self) :
        for numero_match in range(len(self.calendrier[str(self.journee_championnat)])) :
            print(f"{numero_match} : dom => {self.calendrier[str(self.journee_championnat)][str(numero_match)]['domicile'].nom} ; ext => {self.calendrier[str(self.journee_championnat)][str(numero_match)]['extérieur'].nom} ")
        

if __name__ == '__main__' :
    mercato = Mercato(5, "facile", "joueur")
    championnat = Championnat(mercato.liste_equipes, mercato.liste_equipes[0])
    print(championnat.calendrier["1"]["0"]["extérieur"].nom)
     
     
          
        
        
      