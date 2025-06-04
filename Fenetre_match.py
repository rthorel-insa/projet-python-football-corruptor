import tkinter as tk 
from random import randint


class Fenetre_match(tk.Toplevel):
    
    def __init__(self, match, controlleur) : #On écrit juste match mais ça ne peut être que le match de celui qui joue
        super().__init__()
        self.title("Fenetre Match")
        self.geometry("700x600")
        self.match = match
        self.controlleur = controlleur
    
        self.initialiser_vue()
       
        
    def initialiser_vue(self) : # Dans l'idée il faudrait faire des frame et tout mais ça sera pour plus tard
        
    
        #######################  Decomposition en frames


        #Frame haut
        self.frame_haut = tk.Frame(self, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")
        
        
        #Frame bas
        self.frame_bas = tk.Frame(self, bg="lightblue",height=150)
        self.frame_bas.pack(side="bottom", fill="x")        
        #Frame separation bas
<<<<<<< Updated upstream
        self.frame_separation_bas = tk.Frame(self, bg="black", height=5)
        self.frame_separation_bas.pack(side="bottom", fill="x")

        #Frame gauche
        self.frame_gauche = tk.Frame(self, bg="lightgrey", width=350)
        self.frame_gauche.pack(side="left", fill="y")
        #Frame separation gauche
        self.frame_separation_gauche = tk.Frame(self, bg="black", width=5)
        self.frame_separation_gauche.pack(side="left", fill="y")

        #Frame droite
        self.frame_droite = tk.Frame(self, bg="lightgrey",width=350)
        self.frame_droite.pack(side="right", fill="y")
        #Frame separation droite
        self.frame_separation_droite = tk.Frame(self, bg="black", width=5)
=======
        self.frame_separation_bas = tk.Frame(self.root, bg="black", height=5)
        self.frame_separation_bas.pack(side="bottom", fill="x")

        #Frame gauche
        self.frame_gauche = tk.Frame(self.root, bg="lightgrey", width=350)
        self.frame_gauche.pack(side="left", fill="y")
        #Frame separation gauche
        self.frame_separation_gauche = tk.Frame(self.root, bg="black", width=5)
        self.frame_separation_gauche.pack(side="left", fill="y")

        #Frame droite
        self.frame_droite = tk.Frame(self.root, bg="lightgrey",width=350)
        self.frame_droite.pack(side="right", fill="y")
        #Frame separation droite
        self.frame_separation_droite = tk.Frame(self.root, bg="black", width=5)
>>>>>>> Stashed changes
        self.frame_separation_droite.pack(side="right", fill="y")
        
        
        #######################  Widgets

        #Titre page
        self.label_nom = tk.Label(self.frame_haut, text="Football Corruptor - Match", font=("Georgia", 23, "bold"),bg="lightblue")
        self.label_nom.pack(side=tk.TOP, padx=20, pady=20)
    
    
        self.nb_tour = tk.Label(self, text = f'Nous sommes au tour : {self.match.tour_passe}', font=("Helvetica", 15, "bold"))
        self.nb_tour.pack(side = tk.TOP, pady=50)
    
        #### Equipe domicile
    
<<<<<<< Updated upstream
        self.lab_domicile = tk.Label(self.frame_gauche, text = f"Equipe domicile :\n{self.match.domicile.nom}", font=("Helvetica", 13, "bold"), bg="lightgrey")
        self.lab_domicile.pack(padx=20, pady=40)
        
        self.perf_att_dom = tk.Label(self.frame_gauche, text = f"Points d'attaque : {self.match.domicile.perf_attaque}", font=("Helvetica", 12), bg="lightgrey") #voir ou le placer
        self.perf_att_dom.pack(padx=20, pady=10)
        
        self.perf_def_dom = tk.Label(self.frame_gauche, text = f"Points de defense : {self.match.domicile.perf_defense}", font=("Helvetica", 12), bg="lightgrey") #voir ou le placer
        self.perf_def_dom.pack(padx=20, pady=10)
        
        self.score_dom = tk.Label(self.frame_gauche, text = f"{self.match.score[0]}", font=("Helvetica", 16, "bold"), bg="lightgrey")
        self.score_dom.pack(side = tk.BOTTOM, padx=20, pady=30)
        
        self.nb_buts_dom = tk.Label(self.frame_gauche, text = "Nombre de buts :", font=("Helvetica", 13, "bold"), bg="lightgrey")
        self.nb_buts_dom.pack(side = tk.BOTTOM, padx=20)
=======
        self.lab_domicile = tk.Label(self.frame_gauche, text = f"Equipe domicile :\n{self.match.domicile.nom}", font=("Helvetica", 13, "bold"))
        self.lab_domicile.pack()
        
        self.perf_att_dom = tk.Label(self.frame_gauche, text = f"Points d'attaque : {self.match.domicile.perf_attaque}", font=("Helvetica", 12, "bold")) #voir ou le placer
        self.perf_att_dom.pack()
        
        self.score_dom = tk.Label(self.frame_gauche, text = f"Nombre de buts : {self.match.score[0]}", font=("Helvetica", 13, "bold"))
        self.score_dom.pack()
>>>>>>> Stashed changes
        
        
        #### Equipe extérieur
    
<<<<<<< Updated upstream
        self.lab_exterieur = tk.Label(self.frame_droite, text = f"Equipe exterieure :\n{self.match.exterieur.nom}", font=("Helvetica", 13, "bold"), bg="lightgrey")
        self.lab_exterieur.pack(padx=20, pady=40)
        
        self.perf_att_ext = tk.Label(self.frame_droite, text = f"Points d'attaque : {self.match.exterieur.perf_attaque}", font=("Helvetica", 12), bg="lightgrey") #voir ou le placer
        self.perf_att_ext.pack(padx=20, pady=10)
        
        self.perf_def_ext = tk.Label(self.frame_droite, text = f"Points de defense : {self.match.exterieur.perf_defense}", font=("Helvetica", 12), bg="lightgrey") #voir ou le placer
        self.perf_def_ext.pack(padx=20, pady=10)
        
        self.score_ext = tk.Label(self.frame_droite, text = f"{self.match.score[1]}", font=("Helvetica", 16, "bold"), bg="lightgrey")
        self.score_ext.pack(side = tk.BOTTOM, padx=20, pady=30)
        
        self.nb_buts_ext = tk.Label(self.frame_droite, text = "Nombre de buts :", font=("Helvetica", 13, "bold"), bg="lightgrey")
        self.nb_buts_ext.pack(side = tk.BOTTOM, padx=20)
        

        

=======
        self.lab_exterieur = tk.Label(self.frame_droite, text = f"Equipe exterieure :\n{self.match.exterieur.nom}", font=("Helvetica", 13, "bold"))
        self.lab_exterieur.pack()
        
        self.perf_att_ext = tk.Label(self.frame_droite, text = f"Points d'attaque : {self.match.exterieur.perf_attaque}", font=("Helvetica", 12, "bold")) #voir ou le placer
        self.perf_att_ext.pack()
        
        self.score_ext = tk.Label(self.frame_droite, text = f"Nombre de buts : {self.match.score[1]}", font=("Helvetica", 13, "bold"))
        self.score_ext.pack()
        
        
        
>>>>>>> Stashed changes
        #### Bouton prochain tour
        self.lancer_tour = tk.Button(self.frame_bas, text = 'Lancer le tour', font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.lancer_tour.pack(pady=20)
        self.lancer_tour.bind('<Button-1>', self.avancer_tour)
        
   
    def avancer_tour(self, event) :
        action_joueur = self.controlleur.action_joueur #juste pour le test et il faudra pas oublier de le modifier
        
        if self.match.tour_passe < 6 :
            self.match.tour(action_joueur)
            
            for widget in self.winfo_children() :
                widget.destroy()
                
            self.initialiser_vue()
            
        else :
            
            if self.match.score[0] == self.match.score[1] :
                gagnant = randint(0,1)
                
                if gagnant :
                    self.match.vainqueur = self.match.exterieur
                else :
                    self.match.vainqueur =  self.match.domicile
            
            elif self.match.score[0] < self.match.score[1] :
                self.match.vainqueur = self.match.exterieur

            else :
                self.match.vainqueur = self.match.domicile
               

            self.destroy()
            
            self.nom_vainqueur = self.match.vainqueur.nom
            
            self.controlleur.simuler_les_matchs(self.match.vainqueur.nom, self.match.score)
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    
    

       