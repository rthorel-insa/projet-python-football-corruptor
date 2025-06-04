class Sponsor:
    
    def __init__(self, nom, argent, fame, note):
        """
        Création de la classe sponsor, qui permet de créer des sponsors qui apporteront, si le partenariat est accepté une certaine renommée
        et une certaine quantité d'argent
        """
        self.nom = nom
        self.argent = argent
        self.fame = fame
        self.note = note