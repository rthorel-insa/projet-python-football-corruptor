# -*- coding: utf-8 -*-
"""
Created on Thu May 29 15:14:58 2025

@author: thore
"""

import csv
import random as rd
from Sponsor import Sponsor

class Sponsoring :
    
    def __init__(self):
        
        #ici on initialise des listes de marques selon leur importance/taille, plus une entreprise est grande plus le partenariat apportera au club
        self.liste_grandes_marques = []
        self.liste_moyennes_marques = []
        self.liste_petites_marques = []
        self.creation_dicos_sponsors()
        
    def creation_dicos_sponsors(self):
        """
        Cette fonction a pour but de récupérer dans un csv les attributs nécéssaires à la création d'un objet de classe sponsor, puis de créer cet
        objet. Une fois le sponsor crée, il est ajouté dans une liste adéquate (en fonction de sa taille)
        """
        with open("data/Marque.csv", 'r', encoding= 'utf-8') as f:
            csvReader = csv.reader(f, delimiter=',') #interprête le fichier comme un csv avec délimiteur
            for row in csvReader:
                if row[1] == 'G':
                    s = Sponsor(row[0], int(row[2]), int(row[3]), int(row[4]))
                    self.liste_grandes_marques.append(s)
                elif row[1] == 'M':
                    s = Sponsor(row[0], int(row[2]), int(row[3]), int(row[4]))
                    self.liste_moyennes_marques.append(s)
                else:
                    s = Sponsor(row[0], int(row[2]), int(row[3]), int(row[4]))
                    self.liste_petites_marques.append(s)
                    
    def get_sponsors(self):
        """
        Cette fonction a pour but de prendre au hasard un sponsor de chaque taille pour le proposer au joueur au moment de son action
        """
        g1 = rd.randint(0,len(self.liste_grandes_marques)-1)
        m1 = rd.randint(0,len(self.liste_moyennes_marques)-1)
        p1 = rd.randint(0,len(self.liste_petites_marques)-1)
        
        return self.liste_grandes_marques[g1], self.liste_moyennes_marques[m1], self.liste_petites_marques[p1]
    
    def signature(self, fame_joueur, note):
        """ 
        Cette fonction a pour but de valider ou non le partenariat entre un sponsor et l'équipe du joueur, en fonction de la réputation du club
        et de celle de la marque
        Input :
            fame_joueur : note en pourcentage de la popularité de l'equipe du joueur
            note : int; note qui determine la popularite d'une marque
        Output :
            sign : bool; permet de savoir si la marque a accepter de signer ou non
        """
        sign = False
        if fame_joueur > note: #si la réputation du club est supérieure à celle exigée par le sponsor, le partenariat est validé
            sign = True
        else: #sinon on appelle une fonction random et la probabilité que le sponsor accepte devient aléatoire
            diff_inv = 1/(note - fame_joueur)
            numero = rd.uniform(0,1)
            if numero < diff_inv :
                sign = True
        return sign
            

    
        
        
                    
                    
        
                    
                    
                    
                    
                    
                    
                    
                    
                    