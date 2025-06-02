from Controlleur import Controlleur
from fenetre_principale import FenetreEquipe
import tkinter as tk
from Championnat import Championnat
from Match import Match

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
controlleur.valeur_selon_diff('caca')
nb_tr = 0
match_joueur = Match(controlleur.equipe_joueur, controlleur.championnat.adversaire_suivant, controlleur.equipe_joueur)
while nb_tr < 10 :
    print(match_joueur.score)
    match_joueur.tour('arbitre', nb_tr)
    
    nb_tr += 1
    
    print(match_joueur.score)
    print('###############')
    

