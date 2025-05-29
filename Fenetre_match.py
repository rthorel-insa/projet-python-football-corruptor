import tkinter as tk 


class Fenetre_match(tk.Toplevel):
    
    def __init__(self, vue_principale) :
        super().__init__(vue_principale)
        self.title("Match")
        self.geometry("750x600")
    
    
    
        
       