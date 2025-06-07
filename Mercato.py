from Equipe import Equipe
from Footballer import Footballer
import random as rd
import csv

class Mercato :
    """
    Cette classe gère toutes les choses relatives aux joueurs et aux équipes
    que ce soit la gestion des transferts ou l'attribution des joueurs aux équipes
    """   
    def __init__(self, nb_j_equipe, choix_difficulte, nom_equipe_joueur) :
        
        self.liste_equipes = []
        self.liste_joueurs = []
        self.nb_j_equipe = nb_j_equipe
        self.choix_difficulte = choix_difficulte
        self.nom_equipe_joueur = nom_equipe_joueur
        
        self.recup_liste_joueurs()
        self.recup_liste_equipes()

        self.attribution_joueurs_par_equipe()
        
    def recup_liste_joueurs(self):
        """
        La fonction fabrique des joueurs et les met dans une liste qu'elle trie par la
        même occasion
        """
        liste_prenoms = []
        liste_noms    = []
        with open("data/prenoms.csv", 'r', encoding= 'utf-8') as f:
            csvReader = csv.reader(f, delimiter=',') #interprête le fichier comme un csv avec délimiteur
            for row in csvReader:
                liste_prenoms.append(row[0])
        with open("data/noms.csv", 'r', encoding= 'utf-8') as f:
            csvReader = csv.reader(f, delimiter=',')
            for row in csvReader:
                liste_noms.append(row[0])
        
        for i in range(200):
            rd_prenom = rd.randint(0, len(liste_prenoms)-1)
            rd_nom    = rd.randint(0, len(liste_noms)-1)
            prenom_nom = liste_prenoms[rd_prenom] + " " + liste_noms[rd_nom]
            attaque = rd.randint(0,100)
            if attaque < 20:
                defense = rd.randint(0,50)
            elif attaque < 40:
                defense = rd.randint(20, 70)
            elif attaque < 60:
                defense = rd.randint(30, 80)
            elif attaque < 80:
                defense = rd.randint(30, 100)
            else:
                defense = rd.randint(50, 100)
            
            joueur = Footballer(prenom_nom, attaque, defense)
            self.liste_joueurs.append(joueur)
            
        self.liste_joueurs = self.tri(self.liste_joueurs, "j")
                
    def recup_liste_equipes(self):
        """
        La fonction créé les attributs d'équipe du joueur en fonction de la difficulté
        choisie et créé les autres équipes à partir d'un csv avec les infos correspondantes
        """
        while self.test_base_de_donnees() != True:
            self.liste_joueurs = []
            self.recup_liste_joueurs()
            
        # Création de l'équipe des joueurs
        attribut = "offensif"
        if self.choix_difficulte == "facile":
            budget_equipe = 700000
        elif self.choix_difficulte == "moyen":
            budget_equipe = 500000
        else:
            budget_equipe = 300000
            
        equipe_joueur = Equipe(self.nom_equipe_joueur, budget_equipe, attribut)
        self.liste_equipes.append(equipe_joueur)
        
        with open("data/equipes.csv", 'r', encoding= 'utf-8') as f:
            csvReader = csv.reader(f, delimiter=',')
            for row in csvReader:
                equipe = Equipe(row[0], int(row[1]), row[2])
                self.liste_equipes.append(equipe)

    def test_base_de_donnees(self):
        """
        vérifie que la base de données (liste_joueurs) fonctionne (que chaque équipe puisse acheter assez de joueurs avec son budget)
        prend les listes de joueurs et d'équipes déjà triée
        return true ou false
        """
        base_correcte = True
        for i_eq in range(len(self.liste_equipes)):
            if self.liste_joueurs[2 * i_eq].valeur + self.liste_joueurs[(2 * i_eq) + 1].valeur > self.liste_equipes[i_eq].budget:
                base_correcte = False 
        return base_correcte   

    def fusion_triee(self, l1, l2, attribut):
        """
        voir tri, la fonction prend 2 listes et prend un attribut pour savoir ce qu'elle
        doit trier
        """
        i = 0
        j = 0
        l = []
        # Tant que nous n’avons pas atteint la fin de l’un des tableaux
        while i < len(l1) and j < len(l2):
            if attribut == "eq":
                a = l1[i].budget
                b = l2[j].budget
            elif attribut == "j":
                a = l1[i].valeur
                b = l2[j].valeur
            elif attribut == "s":
                a = l1[i][1]
                b = l2[j][1]
            else:
                raise ValueError("Attribut inconnu")

            # Comparer les éléments actuels des deux tableaux
            if a < b:
                l.append(l1[i])
                i += 1
            else:
                l.append(l2[j])
                j += 1

        # Copiez tous les éléments restants du tableau non vide
        while i < len(l1):
            l.append(l1[i])
            i += 1

        while j < len(l2):
            l.append(l2[j])
            j += 1

        return l
    
    def tri_fusion(self, l, debut, fin, attribut):
        """
        Cette fonction fait un tri fusion par récursivité

        """
        # Par défaut, la liste résultat contient l’unique élément T[debut]
        resultat = [l[debut]]

        # Si la liste a plus qu’un seul élément (cas récursif)
        if fin > debut:
            # Trouvez le point milieu pour diviser le tableau en deux morceaux
            milieu = (fin + debut) // 2
            # Appelez triFusion pour la première partie du tableau:
            l1 = self.tri_fusion(l, debut, milieu, attribut)
            # Appelez triFusion pour la deuxième partie du tableau:
            l2 = self.tri_fusion(l, milieu + 1, fin, attribut)
            # Fusionnez les deux morceaux
            resultat = self.fusion_triee(l1, l2, attribut)

        # retourner le résultat
        return resultat

    def tri(self, l, attribut):
        """
        La fonction commande les autres fonctions de tri
        """
        return self.tri_fusion(l, 0, len(l) - 1, attribut)
    
    def cherche_min(self, liste, profil):
        """
        Renvoie l'indice minimum d'une liste

        """
        mini_def = float('inf')
        mini_att = float('inf')
        for i in range(len(liste)):
            if liste[i].defense < mini_def:
                mini_def = liste[i].defense
                i_min_def = i
            if liste[i].attaque < mini_att:
                mini_att = liste[i].attaque
                i_min_att = i
                
        if profil == "défensif" :
            return i_min_def
        else:
            return i_min_att
        
    def cherche_max(self, dico, profil):
        """
        renvoie la statistique maximum d'un dico

        """
        maxi_def = -float('inf')
        maxi_att = -float('inf')
        i = 0
        for joueur in dico.values():
            if joueur.defense > maxi_def:
                maxi_def = joueur.defense
                i_max_def = i
            if joueur.attaque > maxi_att:
                maxi_att = joueur.attaque
                i_max_att = i
            i += 1
        
        if profil == "défensif":
            return maxi_def
        else:
            return maxi_att
        
    def attribution_joueurs_par_equipe(self):
        """
        chaque équipe se voit attribuer 5 joueurs en fonction de leur budget
        Input : None
        Output : Renvoie la liste des equipes complétées
        """                              
        for club in self.liste_equipes:                  
            if club.dico_equipe == {}:
                
                l_j_club = [] 
                i_joueur_depart = 0
                
                while i_joueur_depart < len(self.liste_joueurs) and len(l_j_club) < self.nb_j_equipe:                           
                    if self.liste_joueurs[i_joueur_depart].valeur < club.budget: #Mettre une condition si liste_joueurs est plus grande que le nombre de joueurs joués
                        l_j_club.append(self.liste_joueurs[i_joueur_depart])
                        club.budget -= self.liste_joueurs[i_joueur_depart].valeur
                        self.liste_joueurs.pop(i_joueur_depart) 
                    i_joueur_depart += 1
         
                for i in range(len(self.liste_joueurs)):   
                    if club.budget > self.liste_joueurs[i].valeur:
                        
                            if club.profil == "défensif": 
                                i_joueur = self.cherche_min(l_j_club, "défensif")
                                
                                if self.liste_joueurs[i].defense > l_j_club[i_joueur].defense:
                                    l_j_club.append(self.liste_joueurs[i])
                                    club.budget -= self.liste_joueurs[i].valeur
                                    self.liste_joueurs[i] = l_j_club[i_joueur]
                                    club.budget += l_j_club[i_joueur].valeur
                                    l_j_club.pop(i_joueur)

                                    
                            elif club.profil == "offensif":
                                i_joueur = self.cherche_min(l_j_club, "offensif")
                                
                                if self.liste_joueurs[i].attaque > l_j_club[i_joueur].attaque:
                                    l_j_club.append(self.liste_joueurs[i])
                                    club.budget -= self.liste_joueurs[i].valeur
                                    self.liste_joueurs[i] = l_j_club[i_joueur]
                                    club.budget += l_j_club[i_joueur].valeur
                                    l_j_club.pop(i_joueur)                              
                                    
                for joueur in l_j_club:
                    club.dico_equipe[joueur.nom] = joueur
                    
        return self.liste_equipes
    
    def recup_liste_achat(self):
        """
        la fonction trouve 3 joueurs dans la liste des joueurs n'ayant pas de club
        pour les proposer à l'achat

        """
        self.l_choix_joueurs = []
        liste_indice = []
        equipe_joueur = self.liste_equipes[0]
        defense_max = self.cherche_max(equipe_joueur.dico_equipe, "défensif")
        attaque_max = self.cherche_max(equipe_joueur.dico_equipe, "offensif")
        
        i_joueur = 0
        joueur_offensif_trouve = False
        joueur_defensif_trouve = False
        while i_joueur < len(self.liste_joueurs) and not joueur_offensif_trouve and not joueur_defensif_trouve:
            
            #print(f"attaque : {attaque_max} et défense : {defense_max}")
            
            if self.liste_joueurs[i_joueur].attaque > attaque_max and not joueur_offensif_trouve:
                self.l_choix_joueurs.append(self.liste_joueurs[i_joueur])
                joueur_offensif_trouve = True
                liste_indice.append(i_joueur)
                
            elif self.liste_joueurs[i_joueur].defense > defense_max and not joueur_defensif_trouve:
                self.l_choix_joueurs.append(self.liste_joueurs[i_joueur])
                joueur_defensif_trouve = True
                liste_indice.append(i_joueur)
                
            i_joueur += 1
            
        for i in range(3-len(self.l_choix_joueurs)):
            numero = rd.randint(0, len(self.liste_joueurs)-1)
            self.l_choix_joueurs.append(self.liste_joueurs[numero]) 
            liste_indice.append(i_joueur)
            
        return self.l_choix_joueurs, liste_indice
    
    def transfert(self, nv_joueur, nom_joueur_actuel, i_joueur_dans_liste):
        """
        s'occupe du transfert et donc de rendre libre le joueur remplacé

        Input :
        nv_joueur : Objet joueur
        nom_joueur_actuel : str
        i_joueur_dans_liste : int; indice dans lequel se situe le joueur à changer
        """
        self.liste_joueurs.append(self.liste_equipes[0].dico_equipe[nom_joueur_actuel]) # On retire le joueur de notre l'équipe et on l'envoie dans la liste des joueurs libres
        del self.liste_equipes[0].dico_equipe[nom_joueur_actuel]
        self.liste_equipes[0].dico_equipe[nv_joueur.nom] = nv_joueur # On met le nouveau joueur dans l'équipe
        self.liste_joueurs.pop(i_joueur_dans_liste) # On retire le nouveau joueur de la liste des joueurs libres
        
        return self.liste_equipes[0]
    
    def infos_equipe_du_joueur(self):
        """
        trouve et calcule les statistiques de l'équipe du joueur pour l'affichage notamment
        """
        defense_equipe = 0
        attaque_equipe = 0
        niveau_equipe = 0
        for joueur in self.liste_equipes[0].dico_equipe.values():
            defense_equipe += joueur.defense
            attaque_equipe += joueur.attaque
        niveau_equipe = (attaque_equipe + defense_equipe) / 2
        defense_equipe /= self.nb_j_equipe
        attaque_equipe /= self.nb_j_equipe
        niveau_equipe /= self.nb_j_equipe
        
        return niveau_equipe, attaque_equipe, defense_equipe
        
    def valeur_equipe_du_joueur(self):
        """
        retourne la valeur totale de l'équipe du joueur pour le calcul des points en fin de partie
        """
        valeur = 0
        for joueur in self.liste_equipes[0].dico_equipe.values():
            valeur += joueur.valeur
        return valeur
 
       
if __name__ == '__main__' :
    mercato = Mercato(5, "facile", "joueur")
    
    for equipe in mercato.liste_equipes:
        print(equipe.nom)
        print(equipe.budget)
        for joueur in equipe.dico_equipe.values():
            print(f'{joueur.nom}, attaque : {joueur.attaque}, défense : {joueur.defense}')
        print()





        