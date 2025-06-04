class Footballer :
    
    def __init__(self, nom, attaque, defense) :
        """
        Création de la classe footballer, c'est qui sera utilisé pour créer les joueurs à partir des valeurs en paramètres

        """
        self.nom = nom
        self.attaque = attaque
        self.defense = defense
        self.valeur = (self.attaque + self.defense) * 1000 #calcul de la valeur marchande/prix à partir des performances
        
        
        