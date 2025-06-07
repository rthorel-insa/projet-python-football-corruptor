import numpy as np

def calcul_perf_aleatoires(perf_moy, ecart_type, liste_joueur) :
    # Génération des performances aléatoires
    # On utilise une méthode python qui calcule une perf aléatoire (ici sur 100) suivant une loi normale
    
    performances = np.random.normal(loc = perf_moy, scale = ecart_type, size=len(liste_joueur))

    return performances.mean()    