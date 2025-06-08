# Projet ISN

Bienvenue dans notre super projet : Football Corrupter !
Nous avons implémenté de nombreuses fonctionnalités pour rendre le jeu vivant. Vous aurez la possibilité d'effectuer des actions de triche comme de la corruption d'arbitre ou encore du sabotage d'adversaire.

Au fil de l'aventure vous pourrez changer votre équipe pour acheter des meilleurs joueurs et finir au sommet du championnat.
Le championnat se passe en 18 journées dans lesquelles chaque équipe auront l'occasion de s'affronter pour donner le meilleur d'elles-mêmes.
A l'issue de ces journées de matchs, le score du joueur sera calculé et ajouté à un fichier csv pour établir le 
classement des meilleurs joueurs du jeu.

Le jeu commence avec une fenêtre d'initialisation qui permet au joueur de choisir son nom d'équipe et le niveau de difficulté qu'il souhaite. Après cela les différents paramètres de jeu s'initialisent selon ses choix.

La fenêtre principale affiche les statistiques de l'équipe joueurs et ses ressources, le classement et l'adversaire suivant. Un effort particulier a été fait sur la mise en page de cette fenêtre étant donné que le joueur sera amené à la côtoyer souvent.
Sur cette fenêtre le joueur peut décider de l'action à effectuer parmi la triche, le sponsoring, l'achat de joueur ou ne rien faire.
Une action est possible avant chaque match. Aussi, si vous decider de changer d'avis lors de la selection de l'action que vous voulez faire, vous pouvez toujours fermer la fenetre secondaire pour revenir au choix de l'action.

Par la suite un match en 6 tours se lance en prenant en compte le choix du joueur. La probabilité de marquer se fait selon un calcul suivant une loi binomiale.
A l'issue de ce match, les ressources du joueur sont mises à jour et nous revenons à l'écran principal du jeu.

## Algorithme non trivial


