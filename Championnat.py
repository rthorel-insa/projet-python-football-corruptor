from Match import Match
from Mercato import Mercato

class Championnat :

    def __init__(self, liste_equipes, equipe_joueur):
        
        #définition des variables de la classe
        self.equipe_joueur = equipe_joueur
        self.liste_equipes = liste_equipes
        self.points = dict() #le dictionnaire stockera les points de chaque équipe avec le nom en clé et les points en valeur
        
        #on initialise le classement qui sera une liste de la forme [nom equipe, nbr points]
        self.classement = list()
        for equipe in self.liste_equipes :
            self.classement.append([equipe.nom, 0])
            
        self.journee_championnat = 1 #on commence le championnat à la première journée (pas nécessaire mais rajoute du réalisme)
    
        #on initialise les points de toutes les équipes à 0
        for i in range(len(self.liste_equipes)):
            self.points[self.liste_equipes[i].nom] = 0
            
        
        self.calendrier = self.programmation_championnat() 
        self.adversaire_suivant = self.calendrier["1"]["0"]["extérieur"] #ici on récupère le premier adversaire du joueur 

        
    def afficher_calendrier(self) : 
        """
        Cette fonction a pour but d'afficher tout ou partie du calendrier, c'est une fonction de test qui ne sera pas appelée au cours du jeu
        """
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
    

  
    def programmation_championnat(self):
        """
        Cette fonction a pour but d'établir dès l'initialisation de championnat tout le programme, c'est à dire les matchs par journée.
        Le dictionnaire résultant stocke également les scores des matchs une fois qu'ils se sont déroulés, et le vainqueur
        C'est un programmed de type round robin

        input : self
        output : le calendrier du chamionnat qui a été établi

        """
        
        equipes = self.liste_equipes #on récupère la liste d'objets équipes
        calendrier = dict() #on crée le dictionnaire calendrier
        
        equipe_fixe = equipes[:1] #la premiere equipe sera fixe
        equipes_tournantes = equipes[1:] #les autres equipes tournent
        
        #phase aller
        for journee in range(1, len(equipes)): #ici, on établit le programme des 9 premières journées (matchs allers)
            
            calendrier[f"{journee}"] = dict() #cree un sous dictionnaire pour chaque journee
            liste_equipes_dynamique = equipe_fixe + equipes_tournantes #ce dictionnaire contient toutes les equipes et change à chaque journée
            
            for i in range(5): #il y a 10 équipes donc 5 matchs par journée
                calendrier[f"{journee}"][str(i)] = dict() #cree un sous-sous dictionnaire qui couple les equipes domiciles et extérieures
                domicile = liste_equipes_dynamique[i]
                extérieur = liste_equipes_dynamique[9 - i]
                
                #on rentre les deux équipes, ainsi que leur situation (domicile ou extérieur) dans le dictionnaire associé à leur match (numéro de 0 à 4)
                calendrier[f"{journee}"][str(i)]["domicile"] = domicile
                calendrier[f"{journee}"][str(i)]["extérieur"] = extérieur
                
                #on initialise le score et le vainqueur à 0 pour pouvoir les stocker à l'issu du match
                calendrier[f"{journee}"][str(i)]["score"] = [0,0]
                calendrier[f"{journee}"][str(i)]["vainqueur"] = 0
                
            #à la fin de la journée, on décale les équipes de la liste tournante de 1
            equipes_tournantes = [equipes_tournantes[-1]] + equipes_tournantes[:-1]
                                       
            
        #phase retour
        for journee in range(len(equipes), 2 * len(equipes) - 1): #ici, on simule les journées de 10 à 18
    
            calendrier[f"{journee}"] = dict() #cree un sous dictionnaire pour chaque journee
            
            for i in range(5):
                
                calendrier[f"{journee}"][str(i)] = dict() #cree un sous-sous dictionnaire qui couple les equipes domiciles et extérieures
                
                #au lieu de calculer, on prend les matchs de la phase aller et on inverse domicile et extérieur
                calendrier[f"{journee}"][str(i)]["domicile"] = calendrier[f"{journee - (len(equipes) - 1)}"][str(i)]["extérieur"]
                calendrier[f"{journee}"][str(i)]["extérieur"] = calendrier[f"{journee - (len(equipes) - 1)}"][str(i)]["domicile"]
                calendrier[f"{journee}"][str(i)]["score"] = [0,0]
                calendrier[f"{journee}"][str(i)]["vainqueur"] = 0
                
        return calendrier #on renvoie finalement le dictionnaire calendrier
    
    def simule_journee_match(self, vainqueur_match_joueur, score_match_joueur):
        """
        Cette fonction a pour but de simuler une journée définie de championnat, sauf le match du joueur. Le résultat du match du joueur 
        sera pris en compte grâce au paramètre.
        
        On calcule ici les scores et les vainqueurs des quatre autres matchs, avant de mettre à jour les points des équipes et le classement

        input :
        vainqueur_match_joueur : str
                                Le nom du vaiqueur du match simulé par le joueur, permet de mettre à jour les points de l'équipe gagnante.
        score_match_joueur : liste
                            Contient le score du match du joueur sous forme [pts_domicile, pts_exterieur]

        output : 
        None

        """
        
        self.classement = list()
        max_points = 0
        equipes = self.liste_equipes.copy()
        
        for i in range(5): #ici on prend tous les matchs de la journée un par un (indice de 0 à 4)
            
            #on récupère les objets équipe à domicile et équipe à l'extérieur
            domicile = self.calendrier[f"{self.journee_championnat}"][str(i)]["domicile"]
            exterieur = self.calendrier[f"{self.journee_championnat}"][str(i)]["extérieur"]
            
            #on ne simule que les matchs dans lesquels le joueur n'intervient pas 
            if domicile != self.equipe_joueur and exterieur != self.equipe_joueur:
                
                #on crée un objet de la classe match pour pouvoir simuler le match sans intervenir
                match_rdm = Match(domicile, exterieur, self.equipe_joueur)
                
                #on appelle la méthode simulation_match de la classe match pour obtenir le score et le vainqueur et stocker ces valeurs dans le dictionnaire
                self.calendrier[f"{self.journee_championnat}"][str(i)]["score"], self.calendrier[f"{self.journee_championnat}"][str(i)]["vainqueur"]  = match_rdm.simulation_match()
                
                #on récupère le nom du vainqueur pour pouvoir mettre à jour le dictionnaire points
                nom_vainqueur = self.calendrier[f"{self.journee_championnat}"][str(i)]["vainqueur"].nom
                #on ajoute 3 points au vainqueur
                self.points[nom_vainqueur] += 3
              
                
            #on intègre les résultats du match du joueur de la même manière
            else:
                self.calendrier[f"{self.journee_championnat}"][str(i)]["vainqueur"] = vainqueur_match_joueur
                self.points[vainqueur_match_joueur] += 3
    
        #ici on calcule le classement
        while len(equipes) > 0:
            
            max_points = 0
            indice_meilleur = 0
            
            #on cherche l'indice de l'équipe avec le plus de points dans la liste d'équipes
            for i in range(len(equipes)):
                if self.points[equipes[i].nom] > max_points:
                    
                    indice_meilleur = i
                    max_points = self.points[equipes[i].nom]
            
            #on récupère à la sortie de la boucle le nom du meilleur tout en le retirant de la liste
            nom_meilleur = equipes.pop(indice_meilleur).nom
            #on ajoute à la fin de la liste le tuple (nom d'équipe, points)
            self.classement.append((nom_meilleur, self.points[nom_meilleur]))
        
        #on passe à la journée de championnat suivante
        self.journee_championnat += 1
        
        #cette partie sert à chercher l'adversaire qui affrontera le joueur la journée suivante
        adversaire_trouve = False
        while adversaire_trouve == False and self.journee_championnat <= len(self.calendrier):
            
            for match in self.calendrier[f"{self.journee_championnat}"].values():
                
                if match["domicile"] == self.equipe_joueur:
                    self.adversaire_suivant = match["extérieur"]
                    adversaire_trouve = True
                    
                if match["extérieur"] == self.equipe_joueur:
                    self.adversaire_suivant = match["domicile"]
                    adversaire_trouve = True

    
    def afficher_match_journee(self) :
        """
        Ceci est une fonction de test qui n'est pas utilisée lors du déroulé du jeu
        """

    
        print('Dans championnat afficher_match_journee')
        
        for numero_match in range(len(self.calendrier[str(self.journee_championnat)])) :
            print(f"{numero_match} : dom => {self.calendrier[str(self.journee_championnat)][str(numero_match)]['domicile'].nom} ; ext => {self.calendrier[str(self.journee_championnat)][str(numero_match)]['extérieur'].nom} ")
        
        print('Fin de afficher_match_journee')



if __name__ == '__main__' :
    mercato = Mercato(5, "facile", "joueur")
    championnat = Championnat(mercato.liste_equipes, mercato.liste_equipes[0])
    for i in range(5):
        print(f'{championnat.calendrier["1"][str(i)]["domicile"].nom} contre {championnat.calendrier["1"][str(i)]["extérieur"].nom}')

     
          
        
        
      