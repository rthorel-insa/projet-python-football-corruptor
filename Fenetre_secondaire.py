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
            if self.controlleur.sponsor_actuel == None:
                self.fenetre_sponsoring()
            else:
                self.fenetre_erreur()
        
        if self.titre == 'Achat' :
            self.fenetre_achat()
    
        if self.titre == "fin":
            self.fenetre_fin()
    
    def fenetre_fin(self):
        self.geometry("750x600")

        #Frame haut
        self.frame_haut = tk.Frame(self, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")

        self.gros_titre = tk.Label(self.frame_haut, text = "Football Corrupteur - Merci d'avoir joué", bg = 'lightblue', font=("Georgia", 23, "bold"))
        self.gros_titre.pack(side=tk.TOP, padx=20, pady=20)
        
        top_5 = self.controlleur.top_5
        self.felicit = tk.Label(self, "WOW, vous avez fait un score de {self.controlleur.smm_points} points !!!")
        self.felicit.pack(side = tk.TOP)
        
        self.annonce = tk.Label(self, text = "\n Voici le classement des joueurs de notre jeu :")
        self.annonce.pack(side = tk.TOP)
        
        self.prem = tk.Label(self, text = "1. {top_5[0][0]} : {top_5[0][1]} points")
        self.prem.pack(side = tk.TOP)
        
        self.deu = tk.Label(self, text = "2. {top_5[1][0]} : {top_5[1][1]} points")
        self.deu.pack(side = tk.TOP)
        
        self.tre = tk.Label(self, text = "3. {top_5[2][0]} : {top_5[2][1]} points")
        self.tre.pack(side = tk.TOP)
        
        self.qua = tk.Label(self, text = "4. {top_5[3][0]} : {top_5[3][1]} points")
        self.qua.pack(side = tk.TOP)
        
        self.cin = tk.Label(self, text = "5. {top_5[4][0]} : {top_5[4][1]} points")
        self.cin.pack(side = tk.TOP)
    
    def fenetre_triche(self) : #A COMPLETER
        self.geometry("750x600")

        #Frame haut
        self.frame_haut = tk.Frame(self, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")


        self.gros_titre = tk.Label(self.frame_haut, text = "Football Corrupteur - Triche", bg = 'lightblue', font=("Georgia", 23, "bold"))
        self.gros_titre.pack(side=tk.TOP, padx=20, pady=20)
        
        self.explications_sponso = tk.Label(self, text="Bienvenu dans la fenetre de triche !\nChoisissez votre type de triche", font=("Helvetica", 12), wraplength=700)
        self.explications_sponso.pack(pady=40)
        
        self.choix = tk.StringVar()
        self.choix.set("arbitre")

        self.arbitre = tk.Radiobutton(self, text = "Corrompre les arbitres", variable = self.choix, value= "arbitre", font=("Helvetica", 12, "bold"))
        self.arbitre.pack(side = tk.TOP)

        self.sabotage =  tk.Radiobutton(self, text = "Saboter les adversaires", variable = self.choix, value= "sabotage", font=("Helvetica", 12, "bold"))
        self.sabotage.pack()

        self.blessure =  tk.Radiobutton(self, text = "Blesser un joueur adverse", variable = self.choix, value= "blessure", font=("Helvetica", 12, "bold"))
        self.blessure.pack(side = tk.TOP)

        self.bout_triche = tk.Button(self, text = 'Choix', bg="dodger blue3", fg="white", font=("Helvetica", 15))
        self.bout_triche.pack(side = tk.TOP, pady=30)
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

        #Frame haut
        self.frame_haut = tk.Frame(self, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")

        self.gros_titre = tk.Label(self.frame_haut, text = "Football Corrupteur - Triche", bg = 'lightblue', font=("Georgia", 23, "bold"))
        self.gros_titre.pack(side=tk.TOP, padx=20, pady=20)
        
        

        self.explication = tk.Label(self, text = "Vous allez corrompre les arbitres du prochain match. Il y  a un risque de se faire prendre et de perdre en popularité.\nVoulez vous continuer ?", font=("Helvetica", 12, "bold"), wraplength=500)
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.oui.pack(anchor = tk.E)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.non.pack(anchor = tk.W)
        self.non.bind('<Button-1>', self.retour)

    def saboter_equipe(self) : #A COMPLETER

        for widget in self.winfo_children() :
                widget.destroy()
                
        #Frame haut
        self.frame_haut = tk.Frame(self, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")


        self.gros_titre = tk.Label(self.frame_haut, text = "Football Corrupteur - Triche", bg = 'lightblue', font=("Georgia", 23, "bold"))
        self.gros_titre.pack(side=tk.TOP, padx=20, pady=20)
        
    

        self.explication = tk.Label(self, text = "Vous allez saboter la prochaine équipe que vous affronterez. Il y des risques de se faire prendre.\nVoulez vous continuer ?", font=("Helvetica", 12, "bold"), wraplength=500)
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.oui.pack(anchor = tk.E)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.non.pack(anchor = tk.W)
        self.non.bind('<Button-1>', self.retour)


    def blesser_joueur(self) : #A COMPLETER

        for widget in self.winfo_children() :
                widget.destroy()
                
        #Frame haut
        self.frame_haut = tk.Frame(self, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")


        self.gros_titre = tk.Label(self.frame_haut, text = "Football Corrupteur - Triche", bg = 'lightblue', font=("Georgia", 23, "bold"))
        self.gros_titre.pack(side=tk.TOP, padx=20, pady=20)
        
        

        self.explication = tk.Label(self, text = "Vous allez volontairement blesser un joueur lors de la prochaine rencontre pour diminuer ses stats. Il y des risques de se faire prendre.\nVoulez vous continuer ?", font=("Helvetica", 12, "bold"), wraplength=500)
        self.explication.pack(side = tk.TOP, pady = 100)

        self.oui = tk.Button(self, text = 'Accepter', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.oui.pack(anchor = tk.E)
        self.oui.bind('<Button-1>', self.accepter)

        self.non = tk.Button(self, text = 'Retour', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.non.pack(anchor = tk.W)
        self.non.bind('<Button-1>', self.retour)


    def fenetre_sponsoring(self) : #A COMPLETER

        self.geometry("750x600")
        
        
        #Frame haut
        self.frame_haut = tk.Frame(self, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")

<<<<<<< Updated upstream

        self.gros_titre = tk.Label(self.frame_haut, text = "Football Corrupteur - Sponsoring", bg = 'lightblue', font=("Georgia", 23, "bold"))
        self.gros_titre.pack(side=tk.TOP, padx=20, pady=20)
        
        
        self.explications_sponso = tk.Label(self, text="Bienvenu dans la fenetre de sponsoring !\nVous avez le choix entre trois sponsors possible. Pour chaque sponsor vous est indiqué l'argent qu'ils vons donnerons et les points de fame que vous gagnerez.\nATTENTION : choisir un sponsor ne vous garanti pas son obtention, le sponsor peut accepter ou refuser votre offre en fonction de vos points de popularité !", font=("Helvetica", 12), wraplength=700)
        self.explications_sponso.pack(pady=40)
        
        
=======
        self.gros_titre = tk.Label(self, text = "Football Corrupteur - Sponsoring", bg = 'lightblue')
        self.gros_titre.pack(side = tk.TOP)
>>>>>>> Stashed changes
        
        self.liste_sponsors = self.controlleur.donnees_fenetre_sponsors()

        self.choix = tk.StringVar()
        self.choix.set("Grosse marque")

<<<<<<< Updated upstream
        self.grosse = tk.Radiobutton(self, text = self.liste_sponsors[0].nom, variable = self.choix, value = "Grosse marque", font=("Helvetica", 12, "bold"))
        self.grosse.pack(side = tk.TOP)
        
        self.infos_grosse = tk.Label(self, text = f"Argent : {self.liste_sponsors[0].argent}$, Fame : {self.liste_sponsors[0].fame}", font=("Helvetica", 12))
        self.infos_grosse.pack(side = tk.TOP)
        
        self.moyenne = tk.Radiobutton(self, text = self.liste_sponsors[1].nom, variable = self.choix, value = "Moyenne marque", font=("Helvetica", 12, "bold"))
        self.moyenne.pack()
        
        self.infos_moyenne = tk.Label(self, text = f"Argent : {self.liste_sponsors[1].argent}$, Fame : {self.liste_sponsors[1].fame}", font=("Helvetica", 12))
        self.infos_moyenne.pack(side = tk.TOP)

        self.petite = tk.Radiobutton(self, text = self.liste_sponsors[2].nom, variable = self.choix, value = 'Petite marque', font=("Helvetica", 12, "bold"))
        self.petite.pack(side = tk.TOP)
        
        self.infos_petite = tk.Label(self, text = f"Argent : {self.liste_sponsors[2].argent}$, Fame : {self.liste_sponsors[2].fame}", font=("Helvetica", 12))
=======
        self.grosse = tk.Radiobutton(self, text = self.liste_sponsors[0].nom, variable = self.choix, value = "Grosse marque", font=("Helvetica", 10))
        self.grosse.pack(side = tk.TOP)
        
        self.infos_grosse = tk.Label(self, text = f"Argent : {self.liste_sponsors[0].argent}$, Fame : {self.liste_sponsors[0].fame}")
        self.infos_grosse.pack(side = tk.TOP)
        
        self.moyenne = tk.Radiobutton(self, text = self.liste_sponsors[1].nom, variable = self.choix, value = "Moyenne marque", font=("Helvetica", 10))
        self.moyenne.pack()
        
        self.infos_moyenne = tk.Label(self, text = f"Argent : {self.liste_sponsors[1].argent}$, Fame : {self.liste_sponsors[1].fame}")
        self.infos_moyenne.pack(side = tk.TOP)

        self.petite = tk.Radiobutton(self, text = self.liste_sponsors[2].nom, variable = self.choix, value = 'Petite marque', font=("Helvetica", 10))
        self.petite.pack(side = tk.TOP)
        
        self.infos_petite = tk.Label(self, text = f"Argent : {self.liste_sponsors[2].argent}$, Fame : {self.liste_sponsors[2].fame}")
>>>>>>> Stashed changes
        self.infos_petite.pack(side = tk.TOP)

        self.bout_choix = tk.Button(self, text = 'Choix', bg="dodger blue3", fg="white", font=("Helvetica", 15))
        self.bout_choix.pack(side = tk.TOP, pady=30)
        self.bout_choix.bind('<Button-1>', self.choix_sponsoring)


    def choix_sponsoring(self, event) :
        
        choix = self.choix.get()
        signature, nb_tours_sponsors = self.controlleur.confirmation_sponsors(choix) # Booléen
<<<<<<< Updated upstream
        self.controlleur.nb_tours_sponsors = nb_tours_sponsors
        
        for widget in self.winfo_children() :
            widget.destroy()
        
        
        #Frame haut
        self.frame_haut = tk.Frame(self, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")


        self.gros_titre = tk.Label(self.frame_haut, text = "Football Corrupteur - Sponsoring", bg = 'lightblue', font=("Georgia", 23, "bold"))
        self.gros_titre.pack(side=tk.TOP, padx=20, pady=20)
        
        if signature:
            self.signature_reussie = tk.Label(self, text = f"Félicitations, le sponsor est signé pendant un temps de {nb_tours_sponsors} tours", font=("Helvetica", 13, "bold"), wraplength=500)
            self.signature_reussie.pack(anchor = tk.CENTER, pady=40)
            self.controlleur.nb_tours_sponsors = nb_tours_sponsors
        else:
            self.signature_rate = tk.Label(self, text = "Après plusieurs réunions, le sponsor a décidé de ne pas vous donner suite à votre requête...", font=("Helvetica", 13, "bold"), wraplength=500)
            self.signature_rate.pack(anchor = tk.CENTER, pady=40)
            
        self.bout_choix = tk.Button(self, text = "Accepter la décision", bg="dodger blue3", fg="white", font=("Helvetica", 15))
        self.bout_choix.pack(side = tk.BOTTOM, pady=30)
=======

        for widget in self.winfo_children() :
            widget.destroy()
        
        if signature:
            self.signature_reussie = tk.Label(self, text = "Félicitations, le sponsor est signé pendant un temps de {nb_tours_sponsors} tours")
        else:
            self.signature_rate = tk.Label(self, text = "Après plusieurs réunions, le sponsor a décidé de ne pas vous donner suite à votre requête...")
            
        self.bout_choix = tk.Button(self, text = "Accepter la décision", bg="dodger blue3", fg="white", font=("Helvetica", 10))
        self.bout_choix.pack(side = tk.TOP)
>>>>>>> Stashed changes
        self.bout_choix.bind('<Button-1>', self.accepter_sans_choix)

    def fenetre_achat(self) :
        self.geometry("750x600")
        
        
        #Frame haut
        self.frame_haut = tk.Frame(self, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")


        self.gros_titre = tk.Label(self.frame_haut, text = "Football Corrupteur - Achat joueur", bg = 'lightblue', font=("Georgia", 23, "bold"))
        self.gros_titre.pack(side=tk.TOP, padx=20, pady=20)
        
        self.explications_sponso = tk.Label(self, text="Bienvenu dans la fenetre d'achat de joueur !\nVous avez le choix entre trois joueurs possibles. Pour chaque joueur vous est indiqué l'argent qu'ils coutent et leurs poins d'attaque et de defense.", font=("Helvetica", 12), wraplength=700)
        self.explications_sponso.pack(pady=40)

        
        self.liste_joueur_achat = self.controlleur.donnees_fenetre_achat_joueur()
        
        nom_joueur1 = self.liste_joueur_achat[0].nom 
        attaque_joueur1 = self.liste_joueur_achat[0].attaque
        defense_joueur1 = self.liste_joueur_achat[0].defense
        valeur_joueur1 = self.liste_joueur_achat[0].valeur
        
        nom_joueur2 = self.liste_joueur_achat[1].nom 
        attaque_joueur2 = self.liste_joueur_achat[1].attaque
        defense_joueur2 = self.liste_joueur_achat[1].defense
        valeur_joueur2 = self.liste_joueur_achat[1].valeur
        
        nom_joueur3 = self.liste_joueur_achat[2].nom 
        attaque_joueur3 = self.liste_joueur_achat[2].attaque
        defense_joueur3 = self.liste_joueur_achat[2].defense
        valeur_joueur3 = self.liste_joueur_achat[2].valeur
        
        self.choix_ach = tk.IntVar()
        self.choix_ach.set(0)
        
        self.espace0 = tk.Label(self, text = "")
        self.espace0.pack(side = tk.TOP)
        
        self.joueur1 = tk.Radiobutton(self, text = nom_joueur1, variable = self.choix_ach, value = 0, font=("Helvetica", 12, "bold"))
        self.joueur1.pack(side = tk.TOP)
        self.infos_joueur1 = tk.Label(self, text=f"Attaque : {attaque_joueur1}, Défense : {defense_joueur1}, Valeur : {valeur_joueur1}", font=("Helvetica", 12))
        self.infos_joueur1.pack(side = tk.TOP)
        
        self.espace1 = tk.Label(self, text = "")
        self.espace1.pack(side = tk.TOP)
        
        self.joueur2 = tk.Radiobutton(self, text = nom_joueur2, variable = self.choix_ach, value = 1, font=("Helvetica", 12, "bold"))
        self.joueur2.pack(side = tk.TOP)
        self.infos_joueur2 = tk.Label(self, text=f"Attaque : {attaque_joueur2}, Défense : {defense_joueur2}, Valeur : {valeur_joueur2}", font=("Helvetica", 12))
        self.infos_joueur2.pack(side = tk.TOP)
        
        self.espace2 = tk.Label(self, text = "")
        self.espace2.pack(side = tk.TOP)

        self.joueur3 = tk.Radiobutton(self, text = nom_joueur3, variable = self.choix_ach, value = 2, font=("Helvetica", 12, "bold"))
        self.joueur3.pack(side = tk.TOP)
        self.infos_joueur3 = tk.Label(self, text=f"Attaque : {attaque_joueur3}, Défense : {defense_joueur3}, Valeur : {valeur_joueur3}", font=("Helvetica", 12))
        self.infos_joueur3.pack(side = tk.TOP)
        
        self.espace3 = tk.Label(self, text = "")
        self.espace3.pack(side = tk.TOP)
        
        self.bout_choix2 = tk.Button(self, text = 'Choix', bg="dodger blue3", fg="white", font=("Helvetica", 15))
        self.bout_choix2.pack(side = tk.TOP, pady=30)
        self.bout_choix2.bind('<Button-1>', self.choix_achat)

    def choix_achat(self, event):

        for widget in self.winfo_children() :
            widget.destroy()
            
            
        #Frame haut
        self.frame_haut = tk.Frame(self, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")


        self.gros_titre = tk.Label(self.frame_haut, text = "Football Corrupteur - Achat joueur", bg = 'lightblue', font=("Georgia", 23, "bold"))
        self.gros_titre.pack(side=tk.TOP, padx=20, pady=20)
        
        
        transfert_accepte = self.controlleur.confirmation_transfert(self.choix_ach.get())
        
        if transfert_accepte:
            # Affichage de l'équipe
            nom_joueurs, att_joueurs, def_joueurs, val_joueurs = self.controlleur.get_liste_attrib_eq()
            print("o")
            
            
            self.choix_rpl = tk.StringVar()
            self.choix_rpl.set(nom_joueurs[0])
            
            self.equipe = tk.Label(self, text = "Votre équipe actuelle, choisissez avec quel(le) joueur(euse) vous allez changer", font=("Helvetica", 12, "bold"))
            self.equipe.pack(side = tk.TOP, pady=30)
            
            self.joueur0 = tk.Radiobutton(self, text = f"{nom_joueurs[0]} : Attaque : {att_joueurs[0]}, Défense : {def_joueurs[0]}", variable = self.choix_rpl, value = nom_joueurs[0], font=("Helvetica", 12))
            self.joueur0.pack(side = tk.TOP)
            
            self.joueur1 = tk.Radiobutton(self, text = f"{nom_joueurs[1]} : Attaque : {att_joueurs[1]}, Défense : {def_joueurs[1]}", variable = self.choix_rpl, value = nom_joueurs[1], font=("Helvetica", 12))
            self.joueur1.pack(side = tk.TOP)
            
            self.joueur2 = tk.Radiobutton(self, text = f"{nom_joueurs[2]} : Attaque : {att_joueurs[2]}, Défense : {def_joueurs[2]}", variable = self.choix_rpl, value = nom_joueurs[2], font=("Helvetica", 12))
            self.joueur2.pack(side = tk.TOP)
            
            self.joueur3 = tk.Radiobutton(self, text = f"{nom_joueurs[3]} : Attaque : {att_joueurs[3]}, Défense : {def_joueurs[3]}", variable = self.choix_rpl, value = nom_joueurs[3], font=("Helvetica", 12))
            self.joueur3.pack(side = tk.TOP)
            
            self.joueur4 = tk.Radiobutton(self, text = f"{nom_joueurs[4]} : Attaque : {att_joueurs[4]}, Défense : {def_joueurs[4]}", variable = self.choix_rpl, value = nom_joueurs[4], font=("Helvetica", 12))
            self.joueur4.pack(side = tk.TOP)
            
            self.bout_choix = tk.Button(self, text = 'Choix', bg="dodger blue3", fg="white", font=("Helvetica", 15))
            self.bout_choix.pack(side = tk.TOP, pady=40)
            self.bout_choix.bind('<Button-1>', self.gestion_fin_achat)
       
        else:
            print("n")
            self.refus = tk.Label(self, text = "Vous n'avez pas l'argent...", font=("Helvetica", 12, "bold"))
            self.refus.pack(side = tk.TOP, pady=30)
            self.oui = tk.Button(self, text = 'Accepter', font=("Helvetica", 15, "bold"), bg="dodger blue3", fg="white")
            self.oui.pack(anchor = tk.CENTER, pady=30)
            self.oui.bind('<Button-1>', self.accepter_sans_choix)
      
    def gestion_fin_achat(self, event):
        self.controlleur.remplacement_joueur(self.liste_joueur_achat[self.choix_ach.get()], self.choix_rpl.get(), self.choix_ach.get())
        self.controlleur.lance_match()
        self.destroy()
        
    def fenetre_erreur(self):
        """
        fenetre qui se lance quand le joueur fais une action qu'il n'a pas le droit de faire
        """
        #Frame haut
        self.frame_haut = tk.Frame(self, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")

        self.gros_titre = tk.Label(self.frame_haut, text = "Football Corrupteur - Erreur sponsor", bg = 'lightblue', font=("Georgia", 23, "bold"))
        self.gros_titre.pack(side=tk.TOP, padx=20, pady=20)
        
        
        self.msg_erreur = tk.Label(self, text = "Tu as déjà un sponsor, ferme la fenêtre et choisis une autre option... ", font=("Helvetica", 12, "bold"))
        self.msg_erreur.pack(side = tk.TOP, padx=50, pady=50)

    def accepter(self, event) : #A COMPLETER
        
        self.controlleur.action_joueur = self.choix.get() #permet de donner au controlleur le résultat du choix
        
        self.destroy()
        self.controlleur.execute_choix_action()
        
    def accepter_sans_choix(self, event):
        self.controlleur.lance_match()
<<<<<<< Updated upstream
        self.destroy()
=======
>>>>>>> Stashed changes
    
    def retour(self, event) :
        for widget in self.winfo_children() :
            widget.destroy()
        
        self.creer_selon_choix()

        

"""
fen = Fenetre_secondaire('Sponsoring')
fen.mainloop()
"""




