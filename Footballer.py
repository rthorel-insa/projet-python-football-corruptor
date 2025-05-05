class Footballer :
    
    def __init__(self, nom, attaque, defense) :
        
        self.nom = nom
        self.attaque = attaque
        self.defense = defense
        self.valeur = (self.attaque + self.defense) * 1000
        
        
        