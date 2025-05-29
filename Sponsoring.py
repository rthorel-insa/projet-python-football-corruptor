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
        
        self.liste_grandes_marques = []
        self.liste_moyennes_marques = []
        self.liste_petites_marques = []
        self.creation_dicos_sponsors()
        
    def creation_dicos_sponsors(self):
        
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
        g1 = rd.randint(0,len(self.liste_grandes_marques)-1)
        m1 = rd.randint(0,len(self.liste_moyennes_marques)-1)
        p1 = rd.randint(0,len(self.liste_petites_marques)-1)
        
        return self.liste_grandes_marques[g1], self.liste_moyennes_marques[m1], self.liste_petites_marques[p1]
    
    def signature(self, fame_joueur, note):
        sign = False
        if fame_joueur > note:
            sign = True
        else:
            diff_inv = 1/(note - fame_joueur)
            numero = rd.uniform(0,1)
            if numero < diff_inv :
                sign = True
        return sign
            
        
        
        
                    
                    
        
                    
                    
                    
                    
                    
                    
                    
                    
                    