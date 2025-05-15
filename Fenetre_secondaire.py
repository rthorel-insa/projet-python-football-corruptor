import tkinter as tk 


class Fenetre_secondaire(tk.Tkoplevel)
    def __init__(self, titre) :
        super().__init__()
        self.title(titre)
        self.titre = titre
        
        self.creer_selon_choix()
        
    def creer_selon_choix(self) :
        
        if self.titre == 'Triche' :
            self.fenetre_triche()
            
        if self.titre == 'Sponsoring' :
            self.fenetre_sponsoring()
        
        if self.titre == 'Achat' :
            self.fenetre_achat()
    
    def fenetre_triche(self) :

        self.geometry("750x600")
        