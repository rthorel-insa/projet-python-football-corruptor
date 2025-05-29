from Controlleur import Controlleur
from fenetre_principale import FenetreEquipe
import tkinter as tk
from Mercato import Mercato
from Championnat import Championnat



if __name__ == "__main__":
    controlleur = Controlleur(1500, 1200, 500, 500)
    mercato = Mercato(5)
    Championnat(mercato.liste_equipes, mercato.liste_equipes[0])
    
    
    root = tk.Tk()
    app = FenetreEquipe(root, controlleur)
    controlleur.lie_vue(app)
    
    
    root.mainloop()
    
#%%
matchs_journee = dict()
journee = 1
i = 0
domicile = 'chien'
journee_str = str(journee)
i_str = str(i)

print(journee_str)

type(f'{journee}')


matchs_journee["1"]["0"]["domicile"] = domicile

#print(matchs_journee)