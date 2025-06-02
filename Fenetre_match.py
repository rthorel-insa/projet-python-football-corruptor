import tkinter as tk 


class Fenetre_match(tk.Toplevel):
    
    def __init__(self, match, controlleur) : #On écrit juste match mais ça ne peut être que le mathc de celui qui joue
        super().__init__()
        self.title("Match")
        self.geometry("750x600")
        self.match = match
        self.controlleur = controlleur
    
        self.initialiser_vue()
       
        
    def initialiser_vue(self) : # Dans l'idée il faudrait faire des frame et tout mais ça sera pour plus tard
        
        self.nb_tour = tk.Label(self, text = f'Nous sommes au tour : {self.match.tour_passe}')
        self.nb_tour.pack(side = tk.TOP)
    
        #Equipe domicile
    
        self.lab_domicile = tk.Label(self, text = f"{self.match.domicile.nom}")
        self.lab_domicile.place(anchor = tk.NW)
        
        self.score_dom = tk.Label(self, text = f"{self.match.score[0]}")
        self.score_dom.pack(side = tk.LEFT, padx= 50)
        
        self.perf_att_dom = tk.Label(self, text = f"{self.match.domicile.perf_attaque}" ) #voir ou le placer
        self.perf_att_dom.place(anchor = tk.SW, relx = 0, rely = 1)
        
        #Equipe extérieur
    
        self.lab_exterieur = tk.Label(self, text = f"{self.match.exterieur.nom}")
        self.lab_exterieur.place(anchor = tk.NE, relx=1)
        
        self.score_ext = tk.Label(self, text = f"{self.match.score[1]}")
        self.score_ext.pack(side = tk.RIGHT, padx= 50)
        
        self.perf_att_ext = tk.Label(self, text = f"{self.match.exterieur.perf_attaque}" ) #voir ou le placer
        self.perf_att_ext.place(anchor = tk.SE, relx = 1, rely = 1)
        
        self.lancer_tour = tk.Button(self, text = 'Lancer le tour')
        self.lancer_tour.pack(side = tk.BOTTOM)
        self.lancer_tour.bind('<Button-1>', self.avancer_tour)
        
   
    def avancer_tour(self, event) :
        action_joueur = self.controlleur.action_joueur #juste pour le test et il faudra pas oublier de le modifier
        
        if self.match.tour_passe < 6 :
            self.match.tour(action_joueur)
            
            for widget in self.winfo_children() :
                widget.destroy()
                
            self.initialiser_vue()
            
        else :
            if self.match.score[0] < self.match.score[1] :
                self.match.vainqueur = self.match.exterieur
                
            else :
                self.match.vainqueur = self.match.domicile

            self.destroy()
            
            self.controlleur.simuler_les_matchs(self.match.vainqueur.nom, self.match.score)
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    
    

       