from Controlleur import Controlleur
from fenetre_principale import FenetreEquipe
import tkinter as tk
from Championnat import Championnat
from Match import Match
from Fenetre_match import Fenetre_match

#####################################################################################################################
#################################### BIENVENUE DANS FOOTBALL CORRUPTOR ! ############################################
#####################################################################################################################

#################################### Pour lancer le jeu : exécutez le code suivant ############################################


if __name__ == "__main__":
    controlleur = Controlleur(1500, 1200)

    root = tk.Tk()
    app = FenetreEquipe(root, controlleur)
    controlleur.lie_vue(app)
    
    
    root.mainloop()