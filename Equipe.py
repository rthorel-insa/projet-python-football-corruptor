
class Equipe :
    
    #coucou la team
    def __init__(self, nom_equipe, budget, profil) :
        
        self.nom = nom_equipe
        self.dico_equipe = {}
        self.budget = budget
        self.profil = profil
        
    def ajouter_joueur(self, footballer) :
        """
        Permet d'ajouter les joueurs dans le dico de l'équipe
        
        Parameters
        ----------
        footballer : Objet de la classe footballer

        Returns
        -------
        None.
        """
        
        self.dico_equipe[footballer.nom] = footballer
    
    def calcul_perf(self) : # Une fois que l'équipe est entièrement constituée il faudra lancer cette fonction 
        """
        Permet de calculer la perf moyenne d'attaque et de défense dans l'équipe, ainsi que l'écart-type des performances
        Necessaire pour faire la loi binomiale pour generer les perfs aléatoires

        Returns
        -------
        None.

        """
        
        som_att = 0
        som_def = 0
        
        for nom_joueur in self.dico_equipe :
            joueur = self.dico_equipe[nom_joueur]
            
            som_att += joueur.attaque
            som_def += joueur.defense
            
        self.perf_attaque = som_att / len(self.dico_equipe) # Perf d'attaque moyenne d'attaque
        self.perf_defense = som_def / len(self.dico_equipe) # Perf moyenne de défense
        
        self.calcul_ecart_type() # On a besoin des valeurs qu'on vient de calculer pour lancer cette fonction
        
    def calcul_ecart_type(self) :
        """
        Permet de calculer l'ecart type sur les performances des joueurs

        Returns
        -------
        None.

        """
        
        som_ecart_att = 0
        som_ecart_def = 0
        
        for nom_joueur in self.dico_equipe :
            joueur = self.dico_equipe[nom_joueur]
            
            som_ecart_att += (joueur.attaque - self.perf_attaque) ** 2
            som_ecart_def += (joueur.defense - self.perf_defense) ** 2
            
        self.s_attaque = (som_ecart_att / len(self.dico_equipe)) ** (1/2) # Ecart type sur l'attaque
        self.s_defense = (som_ecart_def / len(self.dico_equipe)) ** (1/2) # Ecart type sur la défense
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        