import tkinter as tk 


class Fenetre_secondaire(tk.Toplevel) :
    
    def __init__(self, controlleur, titre) :
        super().__init__()
        self.title(titre)
        self.titre = titre
        self.controlleur = controlleur
        
        self.creer_selon_choix()
        
        self.action_joueur = None # variable que l'on renverra au controlleur pour qu'il effectue le choix demandé
        
    def creer_selon_choix(self) :
    
        if self.titre == 'Triche' :
            self.fenetre_triche()
            
        if self.titre == 'Sponsoring' :
            self.fenetre_sponsoring()
        
        if self.titre == 'Achat' :
            self.fenetre_achat()
    
    def fenetre_triche(self) : #A COMPLETER
        self.geometry("750x600")

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Triche", font=("Helvetica", 20, "bold"), bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)
        
        self.choix = tk.StringVar()
        self.choix.set("arbitre")

        self.arbitre = tk.Radiobutton(self, text = "Corrompre les arbitres", variable = self.choix, value= "arbitre", font=("Helvetica", 10))
        self.arbitre.pack(side = tk.TOP)

        self.sabotage =  tk.Radiobutton(self, text = "Saboter les adversaires", variable = self.choix, value= "sabotage", font=("Helvetica", 10))
        self.sabotage.pack()

        self.blessure =  tk.Radiobutton(self, text = "Blesser un joueur adverse", variable = self.choix, value= "blessure", font=("Helvetica", 10))
        self.blessure.pack(side = tk.TOP)

        self.bout_triche = tk.Button(self, text = 'Choix', bg="dodger blue3", fg="white", font=("Helvetica", 10))
        self.bout_triche.pack(side = tk.TOP)
        self.bout_triche.bind('<Button-1>', self.choix_triche)
        
    def choix_triche(self, event):
        choix = self.choix.get()
        
        if choix == 'arbitre' :
            self.corrompre_arbitre()
        
        if choix == 'sabotage' :
            self.saboter_equipe()
            
        if choix == 'blessure' :
            self.blesser_joueur()

    def corrompre_arbitre(self) : #A COMPLETER
        
        for widget in self.winfo_children() :
            widget.destroy()

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Triche", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Vous allez corrompre les arbitres du prochain match. Il y  a un risque de se faire prendre et de perdre en popularité.\nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.oui.pack(anchor = tk.W)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.non.pack(anchor = tk.E)
        self.non.bind('<Button-1>', self.retour)

    def saboter_equipe(self) : #A COMPLETER

        for widget in self.winfo_children() :
                widget.destroy()

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Saboter une equipe", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Vous allez saboter la prochaine équipe que vous affronterez. Il y des risques de se faire prendre.\nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.oui.pack(anchor = tk.W)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.non.pack(anchor = tk.E)
        self.non.bind('<Button-1>', self.retour)


    def blesser_joueur(self) : #A COMPLETER

        for widget in self.winfo_children() :
                widget.destroy()

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Blesser un joueur", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Vous allez volontairement blesser un joueur lors de la prochaine rencontre pour diminuer ses stats. Il y des risques de se faire prendre.\nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.oui.pack(anchor = tk.W)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.non.pack(anchor = tk.E)
        self.non.bind('<Button-1>', self.retour)


    def fenetre_sponsoring(self) : #A COMPLETER

        self.geometry("750x600")

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Sponsoring", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.choix = tk.StringVar()
        self.choix.set("Grosse marque")

        self.grosse = tk.Radiobutton(self, text = "Grosse marque", variable = self.choix, value = "Grosse marque", font=("Helvetica", 10))
        self.grosse.pack(side = tk.TOP)
        
        self.moyenne = tk.Radiobutton(self, text = 'Moyenne marque', variable = self.choix, value = "Moyenne marque", font=("Helvetica", 10))
        self.moyenne.pack()

        self.petite = tk.Radiobutton(self, text = 'Petite marque', variable = self.choix, value = 'Petite marque', font=("Helvetica", 10))
        self.petite.pack(side = tk.TOP)

        self.bout_choix = tk.Button(self, text = 'Choix', bg="dodger blue3", fg="white", font=("Helvetica", 10))
        self.bout_choix.pack(side = tk.TOP)
        self.bout_choix.bind('<Button-1>', self.choix_sponsoring)


    def choix_sponsoring(self, event) :
        choix = self.choix.get()

        for widget in self.winfo_children() :
            widget.destroy()
        
        if choix == "Grosse marque" :
            self.grosse_marque()

        if choix == "Moyenne marque" :
            self.moyenne_marque()

        if choix == "Petite marque" :
            self.petite_marque()

    def grosse_marque(self) :

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Partenariat avec une grosse marque", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Il s'agit d'une marque très populaire. Si votre niveau de popularité n'est pas suffisant, elle pourrait refuser le sponsoring. Si elle accepte, vous gagnerez beaucoup de popularité.\nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.oui.pack(anchor = tk.W)
        self.oui.bind('<Button-1>', self.accepter)
 
        self.non = tk.Button(self, text = 'Retour', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.non.pack(anchor = tk.E)
        self.non.bind('<Button-1>', self.retour)

    
    def moyenne_marque(self) :

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Partenariat avec une moyenne marque", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Il s'agit d'une marque populaire. Si votre niveau de popularité n'est pas suffisant, elle pourrait refuser le sponsoring. Si elle accepte, vous gagnerez un peu de popularité et d'argent.\nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.oui.pack(anchor = tk.W)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.non.pack(anchor = tk.E)
        self.non.bind('<Button-1>', self.retour, )

    
    def petite_marque(self) :

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Partenariat avec une petite marque", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)

        self.explication = tk.Label(self, text = "Cette marque n'est pas populaire. Faire un partenariat avec elle vous ferait gagner de l'argent mais potentiellement perdre en popularité.\nVoulez vous continuer ?")
        self.explication.pack(side = tk.TOP, pady = 100)
 
        self.oui = tk.Button(self, text = 'Accepter', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.oui.pack(anchor = tk.W)
        self.oui.bind('<Button-1>', self.accepter)
 
        self.non = tk.Button(self, text = 'Retour', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.non.pack(anchor = tk.E)
        self.non.bind('<Button-1>', self.retour)


    def fenetre_achat(self) :
        self.geometry("750x600")

        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Achat joueur", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)
        
        liste_joueur_achat = self.controlleur.donnees_fenetre_achat_joueur()
        print(liste_joueur_achat)
        
        nom_joueur1 = liste_joueur_achat[0].nom 
        attaque_joueur1 = liste_joueur_achat[0].attaque
        defense_joueur1 = liste_joueur_achat[0].defense
        valeur_joueur1 = liste_joueur_achat[0].valeur
        
        nom_joueur2 = liste_joueur_achat[1].nom 
        attaque_joueur2 = liste_joueur_achat[1].attaque
        defense_joueur2 = liste_joueur_achat[1].defense
        valeur_joueur2 = liste_joueur_achat[1].valeur
        
        nom_joueur3 = liste_joueur_achat[2].nom 
        attaque_joueur3 = liste_joueur_achat[2].attaque
        defense_joueur3 = liste_joueur_achat[2].defense
        valeur_joueur3 = liste_joueur_achat[2].valeur
        
        self.choix_achat = tk.IntVar()
        self.choix_achat.set(1)
        
        self.joueur1 = tk.Radiobutton(self, text = nom_joueur1, variable = self.choix_achat, value = 1, font=("Helvetica", 10))
        self.joueur1.pack(side = tk.TOP)
        self.infos_joueur1 = tk.Label(self, text=f"Attaque : {attaque_joueur1}, Défense : {defense_joueur1}, Valeur : {valeur_joueur1}")
        self.infos_joueur1.pack(side = tk.TOP)
        
        self.joueur2 = tk.Radiobutton(self, text = nom_joueur2, variable = self.choix_achat, value = 2, font=("Helvetica", 10))
        self.joueur2.pack(side = tk.TOP)
        self.infos_joueur2 = tk.Label(self, text=f"Attaque : {attaque_joueur2}, Défense : {defense_joueur2}, Valeur : {valeur_joueur2}")
        self.infos_joueur2.pack(side = tk.TOP)

        self.joueur3 = tk.Radiobutton(self, text = nom_joueur3, variable = self.choix_achat, value = 3, font=("Helvetica", 10))
        self.joueur3.pack(side = tk.TOP)
        self.infos_joueur3 = tk.Label(self, text=f"Attaque : {attaque_joueur3}, Défense : {defense_joueur3}, Valeur : {valeur_joueur3}")
        self.infos_joueur3.pack(side = tk.TOP)
        
        self.bout_choix = tk.Button(self, text = 'Choix', bg="dodger blue3", fg="white", font=("Helvetica", 10))
        self.bout_choix.pack(side = tk.TOP)
        self.bout_choix.bind('<Button-1>', self.choix_achat)

    def choix_achat(self, event):
        choix = self.choix.get()
        
        for widget in self.winfo_children() :
            widget.destroy()
        
        if choix == 1 :
            self.grosse_marque()

        if choix == 2 :
            self.moyenne_marque()

        if choix == 3 :
            self.petite_marque()

    def accepter(self, event) : #A COMPLETER
        
        self.controlleur.action_joueur = self.choix.get() #permet de donner au controlleur le résultat du choix
        
        self.destroy()
    
    def retour(self, event) :
        for widget in self.winfo_children() :
            widget.destroy()
        
        self.creer_selon_choix()

        

"""
fen = Fenetre_secondaire('Sponsoring')
fen.mainloop()
"""




