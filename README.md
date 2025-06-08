# Projet ISN - FOOTBALL CORRUPTOR
# Mandallaz - Thorel - Claude - Bonzom
# Groupe 48

Bienvenue dans notre super projet : Football Corruptor !
Nous avons implémenté de nombreuses fonctionnalités pour rendre le jeu vivant. Vous aurez la possibilité d'effectuer des actions de triche comme de la corruption d'arbitre ou encore du sabotage d'adversaire.


### Lancer le jeu :

Pour lancer le jeu, il faut ouvrir le fichier "0_test.py" à l'aide de votre IDE préféré et lancer le code. Un premier affichage apparait : vous pouvez commencer  jouer !


### Explication du jeu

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


### Algorithme non trivial

Cette fonction doit permettre d’attribuer 5 joueurs par équipe tenant en compte de deux choses : le profil recherché par chaque club (c'est-à-dire défensif ou offensif) ainsi qu’une contrainte, le budget attribué. Ainsi, l’objectif est d’obtenir une liste d’équipes ayant chacune les 5 meilleurs joueurs possibles correspondant au profil demandé.

L’usage de cette fonction requiert tout d’abord une liste de joueurs, qui doivent chacun avoir les attributs suivants : nom, attaque, défense et valeur. Pour cela, nous utilisons un csv ayant des prénoms et des noms et nous créons donc des patronymes aléatoires à partir de ces csv. On leur attribue également aléatoirement leurs statistiques, une note allant de 0 à 100, avec la fonction randint de la bibliothèque random. La valeur du joueur est donné par le calcul suivant : (attaque + défense)*1000, ainsi le meilleur joueur possible vaut 200 000 €. 
La fonction requiert également une liste d’équipe, pour faciliter l’usage des logos sur l’interface et également pour permettre un jeu équilibré, nous avons utilisé un csv avec des attributs pré-générés que nous mettons en place avant la fonction.

Ceci étant fait, nous allons trier par ordre croissant de budget les clubs à l’aide du tri fusion récursif, afin que les équipes les moins riches puissent choisir leurs joueurs en premier car elles ont moins de choix. Nous allons aussi trier de la même façon les joueurs par valeur, pour éviter qu’un joueur trop cher soit acheté par une équipe et qu’elle ne puisse plus avoir le nombre minimum requis. Nous allons aussi vérifier si la base de donnée de joueurs est valide, pour cela on appelle la fonction test_base_de_donnes qui va vérifier si les 5 joueurs avec le moins de valeur sont achetable par le club ayant le moins de budget, puis que les 5 suivant puissent se faire acheter par le deuxième club et ainsi de suite. Nous prenons quand même la précaution de créer un grand nombre de joueurs pour pouvoir maximiser les chances de réussite à ce test.

Ensuite nous pouvons appeler la fonction attribution_joueurs_par_equipe, elle va prendre chaque club un par un par ordre croissant de budget et va ajouter à l’équipe du club les cinq premiers joueurs libres de la liste, que le club est censé pouvoir s’offrir car le test sert à cette éventualité. Les joueurs achetés seront stockés dans une liste. Une fois fait, l’algorithme parcourt la liste des joueurs et va commencer par tester si le joueur n’a pas une valeur trop élevée par rapport au budget restant du club. Si non, on passe au joueur suivant, il y a d’ailleurs là une optimisation évidente en mettant un while à la place du for range car si un club ne peut pas acheter le joueur k, il ne pourra acheter le joueur k+1 car la liste est triée. Si oui, nous regardons le profil du club et nous cherchons le pire joueur de l’équipe actuelle dans cet attribut. Pour cela, on va utiliser un algorithme de recherche du minimum, qui va retourner la position du joueur le plus faible dans la liste. Là aussi, nous pourrions optimiser en faisant l’opération uniquement après que l’équipe change. Une fois trouvé, on cherche si le footballeur achetable est meilleur que notre joueur le plus mauvais, si oui, on le rajoute dans l’équipe, l’ancien joueur rejoint la joueur des listes libres et le budget est remis à jour. 
A la fin de la liste, nous rentrons l’équipe finale dans l’objet club qui possède un attribut dico_equipe où les noms sont les clés et l’objet footballeur la valeur. Les avantages d’utiliser un dictionnaire plutôt qu’une liste ne sont pas utilisés dans notre programme mais pourraient s’avérer utiles si nous mettons plus d’importance sur les joueurs dans l’application (en retenant le nombre de buts marqués par exemple). Enfin, avant de passer au club suivant, on re-trie la liste.
La fonction retourne donc la liste de clubs avec leur équipe remplie et s’est retrouvée être rapide (C’est aussi dû au faible nombre de joueurs à traiter mais il pourrait être grandement optimisé comme nous avons pu le préciser durant le dernier paragraphe), efficace et très satisfaisante. En effet, elle fonctionne sans erreurs et attribue à toutes les équipes le nombre de joueurs minimums, nous remarquons aussi que les budgets restants sont inférieurs à l’achat d’un joueur pouvant améliorer l’équipe, ce qui signifie que chaque club exploite bien leur budget. Nous voyons aussi ici une piste d’amélioration où l’objectif serait que chaque club finisse avec un budget final proche de 0. Pour cela, nous pourrions par exemple récupérer le joueur le plus faible de l’équipe actuelle avant la condition budget > valeur_nouveau_joueur afin de récupérer la valeur de ce joueur et de transformer la condition en budget + valeur_joueur_le_plus_faible > valeur_nouveau_joueur.

En conclusion, cet algorithme répond bien aux besoins et aux conditions imposées et permet de jouer à un jeu équilibré. Il en reste néanmoins perfectible comme nous avons pu le dire précédemment, mais le manque de temps a fait placer en priorité le fonctionnement global du jeu plutôt que l’optimisation d’une fonction qui marche déjà plutôt bien.



