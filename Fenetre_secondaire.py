import tkinter as tk 


class Fenetre_secondaire(tk.Tkoplevel) :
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

        self.explication = tk.Label(self, text = "Vous allez corrompre les arbitres du prochain match. Il y  a un risque de se faire prendre et de perdre en popularité./nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter')
        self.oui.pack(side = tk.LEFT)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour')
        self.non.pack(side = tk.LEFT)
        self.non.bind('<Button-1>', self.retour)


    def saboter_equipe(self, event) : #A COMPLETER

        for widget in self.winfo_children() :
                widget.destroy()

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Saboter une equipe", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Vous allez saboter la prochaine équipe que vous affronterez. Il y des risques de se faire prendre./nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter')
        self.oui.pack(side = tk.LEFT)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour')
        self.non.pack(side = tk.LEFT)
        self.non.bind('<Button-1>', self.retour)


    def blesser_joueur(self, event) : #A COMPLETER

        for widget in self.winfo_children() :
                widget.destroy()

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Blesser un joueur", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Vous allez volontairement blesser un joueur lors de la prochaine rencontre pour diminuer ses stats. Il y des risques de se faire prendre./nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter')
        self.oui.pack(side = tk.LEFT)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour')
        self.non.pack(side = tk.LEFT)
        self.non.bind('<Button-1>', self.retour)


    def fenetre_sponsoring(self) : #A COMPLETER

        self.geometry("750x600")

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Sponsoring", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.choix = tk.StringVar()
        self.choix.set("Grosse marque")

        self.grosse = tk.Radiobutton(self, text = "Grosse marque", variable = self.choix(), value = "Grosse marque")
        self.grosse.pack(side = tk.LEFT)
        
        self.moyenne = tk.Radiobutton(self, text = 'Moyenne marque', variable = self.choix(), value = "Moyenne marque")
        self.moyenne.pack(side = tk.CENTER)

        self.petite = tk.Radiobutton(self, text = 'Petite marque', variable = self.choix(), value = 'Petite marque')
        self.petite.pack(side = tk.RIGHT)

        self.bout_choix = tk.Button(self, text = 'Choix')
        self.bout_choix.pack(side = tk.TOP)
        self.bout_choix.bind('<Button-1>', self.choix_sponsoring)


    def choix_sponsoring(self, event) :
        choix = self.choix.get()

        for widget in self.winfo_children :
            widget.destoy()
        
        if choix == "Grosse marque" :
            self.grosse_marque()

        if choix == "Moyenne marque" :
            self.moyenne_marque()

        if choix == "Petite marque" :
            self.petite_marque()

    def grosse_marque(self) :

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Partenariat avec une grosse marque", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Il s'agit d'une marque très populaire. Si votre niveau de popularité n'est pas suffisant, elle pourrait refuser le sponsoring. Si elle accepte, vous gagnerez beaucoup de popularité./nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter')
        self.oui.pack(side = tk.LEFT)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour')
        self.non.pack(side = tk.LEFT)
        self.non.bind('<Button-1>', self.retour)

    
    def moyenne_marque(self) :

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Partenariat avec une moyenne marque", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Il s'agit d'une marque populaire. Si votre niveau de popularité n'est pas suffisant, elle pourrait refuser le sponsoring. Si elle accepte, vous gagnerez un peu de popularité et d'argent./nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter')
        self.oui.pack(side = tk.LEFT)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour')
        self.non.pack(side = tk.LEFT)
        self.non.bind('<Button-1>', self.retour)

    
    def petite_marque(self) :

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Partenariat avec une petite marque", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Cette marque n'est pas populaire. Faire un partenariat avec elle vous ferait gagner de l'argent mais potentiellement perdre en popularité./nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter')
        self.oui.pack(side = tk.LEFT)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour')
        self.non.pack(side = tk.LEFT)
        self.non.bind('<Button-1>', self.retour)





    def accepter(self, event) : #A COMPLETER

        if self.titre == 'Triche' :
            #COMPLETER LES RESULTATS DE LA TRICHE
            
        if self.titre == 'Sponsoring' :
            #COMPLETER LES RESULTATS DU SPONSORING
            #RESULTATS EN FONCTION DE LA VARIABLE SELF.CHOIX
        
        if self.titre == 'Achat' :
            #COMPLETER LES RESULTATS DES ACHATS


    def refuser(self, event) :
        for widget in self.winfo_children() :
            widget.destroy()
        
        self.creer_selon_choix

        


fen = Fenetre_secondaire('Triche')
fen.mainloop()