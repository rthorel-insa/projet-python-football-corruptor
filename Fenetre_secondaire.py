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
    
    def fenetre_triche(self) : #A COMPLETER

        self.geometry("750x600")

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Triche", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.arbitre = tk.Button(self, text = "Corrompre les arbitres")
        self.arbitre.pack(side = tk.LEFT)
        self.arbitre.bind('<Button-1>', self.corrompre_arbitre)

        self.sabotage = tk.Button(self, text = 'Saboter les adversaires')
        self.sabotage.pack(side = tk.CENTER)
        self.sabotage.bind('<Button-1>', self.saboter_equipe)

        self.blessure = tk.Button(self, text = 'Blesser un joueur adverse')
        self.blessure.pack(side = tk.RIGHT)
        self.blessure.bind('<Button-1>', self.blesser_joueur)


    def corrompre_arbitre(self, event) : #A COMPLETER
        
        for widget in self.winfo_children() :
            widget.destroy()

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Triche", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Vous allez corrompre les arbitres. Il y  a un risque de se faire prendre et de perdre en popularité./nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter')
        self.oui.pack(side = tk.LEFT)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour')
        self.non.pack(side = tk.LEFT)
        self.non.bind('<Button-1>', self.retour)


    def saboter_equipe(self, event) : #A COMPLETER


    def blesser_joueur(self, event) : #A COMPLETER


    def accepter(self, event) : #A COMPLETER

        if self.titre == 'Triche' :
            #COMPLETER LES RESULTATS DE LA TRICHE
            
        if self.titre == 'Sponsoring' :
            #COMPLETER LES RESULTATS DU SPONSORING
        
        if self.titre == 'Achat' :
            #COMPLETER LES RESULTATS DES ACHATS


    def refuser(self, event) :
        for widget in self.winfo_children() :
            widget.destroy()
        
        self.creer_selon_choix

        


fen = Fenetre_secondaire('Triche')
fen.mainloop()