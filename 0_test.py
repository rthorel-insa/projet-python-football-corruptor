from Controlleur import Controlleur
from fenetre_principale import FenetreEquipe
import tkinter as tk
from Championnat import Championnat
from Match import Match
from Fenetre_match import Fenetre_match

#%%

if __name__ == "__main__":
    controlleur = Controlleur(1500, 1200)

    root = tk.Tk()
    app = FenetreEquipe(root, controlleur)
    controlleur.lie_vue(app)
    
    
    root.mainloop()


#%%
controlleur = Controlleur(1500, 1200)
controlleur.difficulte = 'facile'
controlleur.valeur_selon_diff('Equipe Joueur')
nb_tr = 0
match_joueur = Match(controlleur.equipe_joueur, controlleur.championnat.adversaire_suivant, controlleur.equipe_joueur)
vue_principale = tk.Tk()
fen_match = Fenetre_match(match_joueur, vue_principale)

vue_principale.mainloop()

    

