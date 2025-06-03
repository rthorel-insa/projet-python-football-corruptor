# -*- coding: utf-8 -*-
"""
Created on Thu Apr 17 09:06:12 2025

@author: natha
"""

import tkinter as tk
from PIL import Image, ImageTk
from tkinter import scrolledtext

from Fenetre_secondaire import Fenetre_secondaire


class FenetreEquipe(tk.Tk):
    def __init__(self, root, controlleur):
        self.root = root
        self.root.title("Fenetre principale - Football Corruptor - Best game ever")
        self.root.geometry("1000x700")
        
        self.test = 'test'
        
        
        self.controlleur = controlleur
        
        self.nom_equipe = tk.StringVar(value="Nom par défaut")
        self.niveau = tk.StringVar(value="facile")

        self.creer_widgets_depart()
        

    def creer_widgets_depart(self):
        """ Implemente les widgets de debut de jeu pour que l'utilisateur choissise le 
        nom de son equipe et le niveau du jeu (facile/moyen/difficile)"""
        
        # Mot de bienvenue
        self.label_bienvenu = tk.Label(self.root, text="Bienvenu dans Football Corruptor ! ", font=("Georgia", 23, "bold"), bg="lightblue")
        self.label_bienvenu.pack(pady=20,side=tk.TOP,fill=tk.X)
        self.label_intro = tk.Label(self.root, text="Dans ce jeu, vous incarnerez une équie de foot qui affrontera de nombreuses équipes adverses lors d'un championnat. Pour cela, choisissez d'abord un nom d'équipe et un niveau de jeu, puis lancer le jeu !", font=("Helvetica", 12), wraplength=800)
        self.label_intro.pack(pady=30,side=tk.TOP)
        
        #Etiquette de nom d'equipe
        self.label_nom_equipe = tk.Label(self.root, text="Choisissez votre nom d'équipe : ", font=("Helvetica", 15,"bold"))
        self.label_nom_equipe.pack(pady=20, padx=40, anchor=tk.W)

        #zone de choix du nom
        self.entry_nom = tk.Entry(self.root, textvariable=self.nom_equipe, font=("Helvetica", 12))
        self.entry_nom.pack(pady=20)

        #etiquette de choix de niveau
        self.label_niveau = tk.Label(self.root, text="Choisissez un niveau :", font=("Helvetica", 15, "bold"))
        self.label_niveau.pack(pady=30, padx=40, anchor=tk.W)

        # radiobutton pour le coix du niveau
        self.radio_facile = tk.Radiobutton(self.root, text="Facile", font=("Helvetica", 12), variable=self.niveau, value="facile")
        self.radio_moyen = tk.Radiobutton(self.root, text="Moyen", font=("Helvetica", 12), variable=self.niveau, value="moyen")
        self.radio_difficile = tk.Radiobutton(self.root, text="Difficile", font=("Helvetica", 12), variable=self.niveau, value="difficile")
        self.radio_facile.pack(pady=10)
        self.radio_moyen.pack(pady=10)
        self.radio_difficile.pack(pady=10)

        #bouton du lancement du jeu
        self.bouton_lancer = tk.Button(self.root, text="Lancer", font=("Helvetica", 25, "bold"), bg="lightblue")
        self.bouton_lancer.pack(pady=30)
        self.bouton_lancer.bind('<Button-1>', self.lancer)


    def lancer(self, event):
        """ recupere les choix de l'utilisateur quant au nom et au niveau et modifie la fenetre en supprimant
        les anciens widgets et ajoutant des nouveaux widgets de l'interface de jeu"""
        
        print('lancer la vue')
        
        ##### Récupération des choix de l'utilisateur
        nom = self.nom_equipe.get()
        niveau = self.niveau.get()
        
        self.controlleur.difficulte = niveau
        self.controlleur.valeur_selon_diff(nom)
        
        
        
        #Recuperation des informations :
        argent = self.controlleur.argent
        fame = self.controlleur.fame
        attaque = self.controlleur.attaque_equipe
        defense = self.controlleur.defense_equipe
        niveau_equipe=self.controlleur.niveau_equipe
        #recuperation du prochain match pour l'affichage des logos :
        nom_adversaire_suivant  = self.controlleur.championnat.adversaire_suivant.nom

        

        ##### Suppression des anciens widgets (de la fenetre de depart)
        for widget in self.root.winfo_children() :
            widget.destroy()

        ####################### Affichage de la nouvelle interface ##################################"
        
        #######################  Decomposition en frames
        
        #Frame haut
        self.frame_haut = tk.Frame(self.root, bg="lightblue", height=100)
        self.frame_haut.pack(side="top", fill="x")
        
        #Frame separation haut
        self.frame_separation_haut = tk.Frame(self.root, bg="black", height=5)
        self.frame_separation_haut.pack(side="top", fill="x")
        
        #Frame bas
        self.frame_bas = tk.Frame(self.root, bg="lightblue",height=150)
        self.frame_bas.pack(side="bottom", fill="x")
        
        #Frame separation bas
        self.frame_separation_bas = tk.Frame(self.root, bg="black", height=5)
        self.frame_separation_bas.pack(side="bottom", fill="x")

        #Frame gauche
        self.frame_gauche = tk.Frame(self.root, bg="lightgrey", width=300)
        self.frame_gauche.pack(side="left", fill="y")
        
        #Frame separation gauche
        self.frame_separation_gauche = tk.Frame(self.root, bg="black", width=5)
        self.frame_separation_gauche.pack(side="left", fill="y")

        #Frame droite
        self.frame_droite = tk.Frame(self.root, bg="lightgrey",width=300)
        self.frame_droite.pack(side="right", fill="y")
        
        #Frame separation droite
        self.frame_separation_droite = tk.Frame(self.root, bg="black", width=5)
        self.frame_separation_droite.pack(side="right", fill="y")
        
        #Frame milieu haut (logo equipes)
        self.frame_milieu_haut = tk.Frame(self.root, bg="white", height=450)
        self.frame_milieu_haut.pack(side="top", fill="x")
        
        #Frame separation milieu 
        self.frame_separation_milieux = tk.Frame(self.root, bg="black", height=5)
        self.frame_separation_milieux.pack(side="top", fill="x")
        
        
        #######################  Widgets du frame du haut
        
        #creation de l'image pour l'aide
        self.image_aide = Image.open("Images/aide_point_interrogation.png")
        self.image_aide = self.image_aide.resize((60, 60))
        self.photo_aide = ImageTk.PhotoImage(self.image_aide)
        # Création d'un bouton avec l'image d'aide
        self.bouton_aide = tk.Button(self.frame_haut, image=self.photo_aide, bg="lightblue")
        self.bouton_aide.image = self.photo_aide
        self.bouton_aide.pack(side="right", pady=5)
        self.bouton_aide.bind('<Button-1>', self.aide)
        
        #en tete de la page : nom du jeu et nom d'equipe
        self.label_nom = tk.Label(self.frame_haut, text=f"Football Corruptor - {nom}", font=("Georgia", 23, "bold"),bg="lightblue")
        self.label_nom.pack(pady=20)
        
        
        #######################  Widgets du frame de gauche

        self.label_varibles = tk.Label(self.frame_gauche, text="Variables de jeu : ", font=("Helvetica", 15, "bold"), bg="lightgrey")
        self.label_varibles.pack(side="top", pady=20, padx=10)


        self.label_niveau = tk.Label(self.frame_gauche, text=f"Difficulté choisie : \n{niveau.capitalize()}", font=("Helvetica", 12), bg="lightgrey")
        self.label_niveau.pack(pady=15, padx=25)
        
        self.label_argent = tk.Label(self.frame_gauche, text=f"Argent : \n{argent} €", font=("Helvetica", 12), bg="lightgrey")
        self.label_argent.pack(pady=15, padx=25)
        
        self.label_fame = tk.Label(self.frame_gauche, text=f"Popularité : \n{fame} %", font=("Helvetica", 12), bg="lightgrey")
        self.label_fame.pack(pady=15, padx=25)
        
        self.label_attaque = tk.Label(self.frame_gauche, text=f"Points d'attaque : \n{attaque} %", font=("Helvetica", 12), bg="lightgrey")
        self.label_attaque.pack(pady=15, padx=25)
        
        self.label_defense = tk.Label(self.frame_gauche, text=f"Points de défense : \n{defense} %", font=("Helvetica", 12), bg="lightgrey")
        self.label_defense.pack(pady=15, padx=25)
        
        self.label_defense = tk.Label(self.frame_gauche, text=f"Niveau d'équipe : \n{niveau_equipe} %", font=("Helvetica", 12), bg="lightgrey")
        self.label_defense.pack(pady=15, padx=25)

        #######################  Widgets du frame de droite
        
        self.label_classement = tk.Label(self.frame_droite, text="Classement : ", font=("Helvetica", 15, "bold"), bg="lightgrey")
        self.label_classement.pack(pady=20, padx=50)
        
        
        txt_classement=""
        for i in range(len(self.controlleur.championnat.classement)):
            txt_classement += f"   {i+1} : {self.controlleur.championnat.classement[i][0]}\n        Points : {self.controlleur.championnat.classement[i][1]} \n\n"
            
        
        self.scrolled_classement_ordre = scrolledtext.ScrolledText(self.frame_droite, width=30,font=("Helvetica", 10), bg="lightgrey")
        self.scrolled_classement_ordre.insert(tk.INSERT,txt_classement)
        self.scrolled_classement_ordre.config(state='disabled') #bloque les modifications depuis la fenetre de jeu
        
        self.scrolled_classement_ordre.pack(pady=5, padx=15)
        
        #######################  Widgets du frame du milieu haut (logos equipes)
        
        self.label_prochain_match = tk.Label(self.frame_milieu_haut, text=f"Prochain match : {nom_adversaire_suivant} ", font=("Helvetica", 15, "bold"), bg="white")
        self.label_prochain_match.pack(side="top", pady=20, padx=40)
        
        #logo de notre equipe
        self.image_equipe = Image.open("Images/logo_insa.png")
        self.image_equipe = self.image_equipe.resize((150, 150))  
        self.photo_equipe = ImageTk.PhotoImage(self.image_equipe)
        self.label_image = tk.Label(self.frame_milieu_haut, image=self.photo_equipe)
        self.label_image.pack(side="left", pady=5, padx=30)
        
        #logo equipe adverse 
        txt_adverse="Images/" + str(nom_adversaire_suivant) + ".png"
        self.image_adverse = Image.open(txt_adverse)
        self.image_adverse = self.image_adverse.resize((150, 150))  
        self.photo_adverse = ImageTk.PhotoImage(self.image_adverse)
        self.label_image = tk.Label(self.frame_milieu_haut, image=self.photo_adverse, bg="white")
        self.label_image.pack(side="right", pady=5, padx=15)
        
        #logo vs
        self.image_vs = Image.open("Images/vs.png")
        self.image_vs = self.image_vs.resize((70, 70))  
        self.photo_vs = ImageTk.PhotoImage(self.image_vs)
        self.label_image = tk.Label(self.frame_milieu_haut, image=self.photo_vs, bg="white")
        self.label_image.pack(pady=30, padx=30)
        
        
        #######################  Widgets du frame du milieu bas (action)

        self.label_actions = tk.Label(self.root, text="Actions : ", font=("Helvetica", 15, "bold"))
        self.label_actions.pack(side="top", pady=20, padx=40)
        
        
        # RadioButtons du choix des actions
        self.choix_action = tk.StringVar()
        self.choix_action.set("Non")

        self.radio1 = tk.Radiobutton(self.root, text="Pas d'action", font=("Helvetica", 12), variable=self.choix_action, value= "Non")
        self.radio1.pack(pady=10)
        self.radio2 = tk.Radiobutton(self.root, text="Sponsoring", font=("Helvetica", 12), variable=self.choix_action, value="Sponsoring")
        self.radio2.pack(pady=10)
        self.radio3 = tk.Radiobutton(self.root, text="Achat joueur", font=("Helvetica", 12), variable=self.choix_action, value="Achat")
        self.radio3.pack(pady=10)
        self.radio4 = tk.Radiobutton(self.root, text="Triche", font=("Helvetica", 12), variable=self.choix_action, value="Triche")
        self.radio4.pack(pady=10)
        
        
        #######################  Widgets du frame du bas
        
        self.bouton_prochain_tour = tk.Button(self.frame_bas,text="Prochain tour",font=("Helvetica", 16, "bold"), bg="dodger blue3", fg="white")
        self.bouton_prochain_tour.pack(side="right", pady=20, padx=30)
        self.bouton_prochain_tour.bind('<Button-1>', self.lancer_tour)
    
    
    def aide(self, event):
        tk.messagebox.showinfo("Besoin d'aide ?" , "Bienvenu dans la fenetre principale de FOOTBALL CORRUPTOR !\n\n"
                                   "A gauche vous avez vos variables de jeu (argent, popularité, niveaux).\n"
                                   "A droite s'affiche le classement du championnat en cours\nAu centre en haut vous trouverez les logos de votre équipe (a gauche) et celui de votre prochaine equipe adverse (a droite).\n"
                                   "Au centre en bas vous pouvez choisir l'action à effectuer pour le prochain tour.\n"
                                   "Enfin, vous pouvez passer au prochain tour avec le bouton dédié en bas à droite !\n\n"
                                   "Besoin de plus d'aide ? Appelez Romain Thorel au 07 67 ** ** ** (il sait pas que j'ai mit son numero ici, il sera content de vous répondre :)\n\n et si j'ai vu Nathan, donc allez le voir plutôt lui, il habite en face du ishop 69 ;)"
                                   "\n\nBon jeu !")
        
      
    def lancer_tour(self,event):
        #Doit reuperer le choix d'action
        choix = self.choix_action.get() #choix de l'action (triche, sponso, etc)
        
        if choix != "Non" :
            
            if choix == "Sponsoring":
                if self.controlleur.sponsor_actuel == None:              
                    fenetre_secondaire = Fenetre_secondaire(self.controlleur, choix)
                    fenetre_secondaire.mainloop()
                else:
                    print("a")
            
            else:
                
                fenetre_secondaire = Fenetre_secondaire(self.controlleur, choix)
                fenetre_secondaire.mainloop()
                
        
        else :
            self.controlleur.execute_choix_action()
            
            
            
    def mise_a_jour(self):
        #récupération des variables qui ont varié
        argent = self.controlleur.argent
        fame = self.controlleur.fame
        attaque = self.controlleur.attaque_equipe
        defense = self.controlleur.defense_equipe
        niveau_equipe=self.controlleur.niveau_equipe
        #recuperation du prochain match pour l'affichage des logos :
        nom_adversaire_suivant  = self.controlleur.championnat.adversaire_suivant.nom
        
        #mise à jour des variables qui ont varié dans les labels (facile)
        self.label_argent.config(text=f"Argent : \n{argent} €")
        self.label_fame.config(text=f"Popularité : \n{fame} %")
        self.label_attaque.config(text=f"Points d'attaque : \n{attaque} %")
        self.label_defense.config(text=f"Points de défense : \n{defense} %")
        self.label_niveau_equipe.config(text=f"Niveau d'équipe : \n{niveau_equipe} %")
        self.label_prochain_match.config(text=f"Prochain match : {nom_adversaire_suivant} ")
        
        #mise à jour de l'image de l'adversaire
        chemin_image = f"Images/{nom_adversaire_suivant}.png"
        image = Image.open(chemin_image)
        image = image.resize((150, 150))
        self.photo_adverse = ImageTk.PhotoImage(image)
        self.label_image.config(image=self.photo_adverse)
        
        #mise à jour du classement
        self.scrolled_classement_ordre.config(state='normal')
        self.scrolled_classement_ordre.delete("1.0", tk.END)   # Supprimer l'ancien texte

        txt_classement = ""
        for i, (nom, points) in enumerate(self.controlleur.championnat.classement):
            txt_classement += f"   {i+1} : {nom}\n        Points : {points} \n\n"

        self.scrolled_classement_ordre.insert(tk.INSERT, txt_classement)  # Insérer le nouveau classement
        self.scrolled_classement_ordre.config(state='disabled')
        
      
 
  
    
    
    
    
    
    
    