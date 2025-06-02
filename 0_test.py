from Controlleur import Controlleur
from fenetre_principale import FenetreEquipe
import tkinter as tk
from Championnat import Championnat



if __name__ == "__main__":
    controlleur = Controlleur(1500, 1200)

    root = tk.Tk()
    app = FenetreEquipe(root, controlleur)
    controlleur.lie_vue(app)
    
    
    root.mainloop()
    
