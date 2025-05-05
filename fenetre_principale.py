# -*- coding: utf-8 -*-
"""
Created on Thu Apr 17 09:06:12 2025

@author: natha
"""

import tkinter as tk
from PIL import Image, ImageTk
from tkinter import scrolledtext
"""
class VuePrincipale(tk.Tk):
    def __init__(self, controleur):
        super().__init__()
        self.title("Fenêtre principale")
        self.resizable(height=False, width=False)

        # Référence au contrôleur
        self.controleur = controleur

        # Widgets
        self.creer_widgets()

    def creer_widgets(self):
        # Zone de texte
        self.text_area = scrolledtext.ScrolledText(self, wrap=tk.WORD, width=50, height=20, font=("Times New Roman", 14))
        self.text_area.grid(row=0, column=0, columnspan=2)
        self.text_area.insert(tk.INSERT, "Quelques statistiques sur les villes :" + '\n')
        self.text_area.insert(tk.INSERT, "-------------------------------------------" + '\n')

        # RadioButtons
        self.choix = tk.StringVar()
        self.choix.set("Nombre")

        tk.Label(self, text="\nChoix de descripteurs :", font='Helvetica 10 bold').grid(row=1, column=0)
        tk.Radiobutton(self, text="Nombre de villes", variable=self.choix, value="Nombre").grid(row=1, column=1, sticky='w')
        tk.Radiobutton(self, text="Distance moyenne (km)", variable=self.choix, value="Distance").grid(row=2, column=1, sticky='w')
        tk.Radiobutton(self, text="Villes reliées selon seuil (km)", variable=self.choix, value="Relier").grid(row=3, column=1, sticky='w')
        tk.Radiobutton(self, text="Effacer Scrolltext", variable=self.choix, value="Effacer").grid(row=5, column=1, sticky='w')

        # Zone de saisie
        self.entry = tk.Entry(self)
        self.entry.insert(0, "Valeur du seuil")
        self.entry.grid(row=4, column=1)

        # Bouton de choix
        bouton_choix = tk.Button(self, text="Choix")
        bouton_choix.bind('<Button-1>', self.controleur.execute_choix)
        bouton_choix.grid(row=3, column=0)

        # Fenêtre graphique
        tk.Label(self, text="\nFenêtre graphique ", font='Helvetica 9 bold').grid(row=6, column=0, columnspan=2)
        bouton_graphe = tk.Button(self, text="Graphe des villes", height=1, width=19)
        bouton_graphe.grid(row=7, column=0, columnspan=2)
        bouton_graphe.bind('<Button-1>', self.controleur.creer_vue_secondaire)
     """   
        

class FenetreEquipe:
    def __init__(self, root):
        self.root = root
        self.root.title("Fenetre principale")
        self.root.geometry("1000x1000")
        
        self.nom_equipe = tk.StringVar(value="Nom par défaut")
        self.niveau = tk.StringVar(value="facile")

        self.creer_widgets_depart()

    def creer_widgets_depart(self):
        """ Implemente les widgets de debut de jeu pour que l'utilisateur choissise le 
        nom de son equipe et le niveau du jeu (facile/moyen/difficile)"""
        
        # Mot de bienvenue
        self.label_bienvenu = tk.Label(self.root, text="Bienvenu dans Football Corruptor ! ", font=("Helvetica", 20, "bold"), bg="lightblue")
        self.label_bienvenu.pack(pady=40,side=tk.TOP,fill=tk.X)
        self.label_intro = tk.Label(self.root, text="Dans ce jeu, vous incarnerez une équie de foot qui affrontera de nombreuses équipes adverses lors d'un championnat. Pour cela, choisissez d'abord un nom d'équipe et un niveau de jeu, puis lancer le jeu !", wraplength=850)
        self.label_intro.pack(pady=50,side=tk.TOP)
        
        #Etiquette de nom d'equipe
        self.label_nom_equipe = tk.Label(self.root, text="Choisissez votre nom d'équipe : ", font=("Helvetica", 12,"bold"))
        self.label_nom_equipe.pack(pady=20, padx=40, anchor=tk.W)

        #zone de choix du nom
        self.entry_nom = tk.Entry(self.root, textvariable=self.nom_equipe)
        self.entry_nom.pack(pady=20)

        #etiquette de choix de niveau
        self.label_niveau = tk.Label(self.root, text="Choisissez un niveau :", font=("Helvetica", 12, "bold"))
        self.label_niveau.pack(pady=30, padx=40, anchor=tk.W)

        # radiobutton pour le coix du niveau
        self.radio_facile = tk.Radiobutton(self.root, text="Facile", variable=self.niveau, value="facile")
        self.radio_moyen = tk.Radiobutton(self.root, text="Moyen", variable=self.niveau, value="moyen")
        self.radio_difficile = tk.Radiobutton(self.root, text="Difficile", variable=self.niveau, value="difficile")
        self.radio_facile.pack()
        self.radio_moyen.pack()
        self.radio_difficile.pack()

        #bouton du lancement du jeu
        self.bouton_lancer = tk.Button(self.root, text="Lancer", font=("Helvetica", 16, "bold"), bg="lightblue")
        self.bouton_lancer.pack(pady=60)
        self.bouton_lancer.bind('<Button-1>', self.lancer)


    def lancer(self, event):
        """ recupere les choix de l'utilisateur quant au nom et au niveau et modifie la fenetre en supprimant
        les anciens widgets et ajoutant des nouveaux widgets de l'interface de jeu"""
        # Récupération des choix de l'utilisateur
        nom = self.nom_equipe.get()
        niveau = self.niveau.get()

        # Suppression des anciens widgets (de la fenetre de depart)
        for widget in self.root.winfo_children() :
            widget.destroy()

        # Affichage de la nouvelle interface
        label_nom = tk.Label(self.root, text=f"Nom de l'équipe : {nom}", font=("Helvetica", 16, "bold"))
        label_nom.pack(pady=20)

        label_niveau = tk.Label(self.root, text=f"Niveau sélectionné : {niveau.capitalize()}", font=("Helvetica", 14))
        label_niveau.pack(pady=10)



        """
        #creation de l'image pour l'aide
        image_aide = Image.open("Images/aide_point_interrogation.png")
        image_aide = image_aide.resize((100, 100))
        photo_aide = ImageTk.PhotoImage(image_aide)
        
        # Création d'un bouton avec l'image d'aide
        bouton_aide = tk.Button(root, image=photo_aide)
        bouton_aide.image = photo_aide
        bouton_aide.pack(pady=20)
        """
        
        #creation de l'image pour l'aide
        image_aide = Image.open("Images/aide_point_interrogation.png")
        image_aide = image_aide.resize((100, 100))
        photo_aide = ImageTk.PhotoImage(image_aide)
        
        # Création d'un bouton avec l'image d'aide
        bouton_aide = tk.Button(root, image=photo_aide)
        bouton_aide.image = photo_aide
        bouton_aide.pack(pady=20)


#test rendu :
if __name__ == "__main__":
    root = tk.Tk()
    app = FenetreEquipe(root)
    root.mainloop()