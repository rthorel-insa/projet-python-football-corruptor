class Footballer :
    
    def __init(self, nom, attaque, defense) :
        
        self.nom = nom
        self.attaque = attaque
        self.defense = defense
        self.perf_max = (self.attaque + self.defense) / 2
        
        