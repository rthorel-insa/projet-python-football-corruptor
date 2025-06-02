import numpy as np



def calcul_perf_aleatoires(perf_moy, ecart_type, liste_joueur) :
    # Génération des performances aléatoires
    # On utilise une méthode python qui calcule une perf aléatoire (ici sur 100) suivant une loi normale
    
    performances = np.random.normal(loc = perf_moy, scale = ecart_type, size=len(liste_joueur))

    return performances.mean()    


"""
# Liste des joueurs
liste_joueur = ["Mbappé", "Messi", "Ronaldo", "Haaland", "De Bruyne"]

# Paramètres de la loi normale : moyenne et écart-type de performance
# Par exemple, sur 10, moyenne autour de 7, variabilité +/-1

perf_moy = 70 #moyenne mu
ecart_type = 10 #ecart type sigma

performances = calcul_perf_aleatoires(perf_moy, ecart_type, liste_joueur)


# Affichage arrondi des résultats
for joueur, perf in zip(liste_joueur, performances):
    print(f"{joueur} : {round(perf, 2)} / 100")
"""