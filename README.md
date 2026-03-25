# ⚽ Football Corruptor

**Football Corruptor** est un jeu de simulation et de gestion sportive développé en Python. Il plonge le joueur dans les coulisses d'un championnat de football sur 18 journées, où la stratégie sportive se mêle à des mécaniques de jeu moins orthodoxes (corruption, sabotage, sponsoring). 

Ce projet a été réalisé dans le cadre de la spécialité ISN et met l'accent sur la génération procédurale de données, la gestion d'états dynamiques et l'implémentation d'algorithmes de tri et d'optimisation sous contraintes.

---

## 🚀 Fonctionnalités Principales

* **Moteur de match probabiliste :** Résolution des rencontres en 6 tours de jeu, basée sur des calculs de probabilités suivant une loi binomiale.
* **Gestion des ressources et Stratégie :** Interface d'avant-match permettant au joueur d'allouer son budget entre le recrutement légal, le sponsoring, la corruption d'arbitre ou le sabotage de l'équipe adverse.
* **Système de classement dynamique :** Mise à jour en temps réel des statistiques du championnat et persistance des scores des joueurs via une exportation en fichier `.csv`.
* **Génération procédurale :** Création dynamique des joueurs (noms, statistiques d'attaque/défense de 0 à 100) et calcul de leur valeur marchande selon la formule : `(Attaque + Défense) * 1000`.

---

## ⚙️ Détails Techniques : Algorithme de Mercato

La composante technique majeure de ce projet réside dans l'algorithme d'attribution initiale des joueurs. Ce module assure une distribution équilibrée de 5 joueurs par équipe, en respectant un budget strict et une orientation tactique spécifique (offensive ou défensive).

### Logique d'implémentation

1. **Pré-traitement et Tri :**
   * Tri des clubs par ordre croissant de budget via un algorithme de **Tri Fusion récursif** ($O(n \log n)$). Cela garantit que les clubs aux finances limitées se servent en premier sur le marché.
   * Tri des joueurs libres par valeur marchande croissante.
2. **Validation des données (`test_base_de_donnees`) :**
   * Vérification de la liquidité du marché : s'assure que le club le plus pauvre possède un budget suffisant pour acquérir les 5 joueurs les moins chers, prévenant ainsi les blocages de l'application (deadlocks).
3. **Attribution Gloutonne (Greedy) et Optimisation :**
   * Remplissage initial de l'effectif avec les 5 premiers joueurs accessibles.
   * Parcours de la base de données pour améliorer l'effectif : si le budget restant le permet, l'algorithme identifie le joueur le plus faible de l'effectif actuel (recherche de minimum) et le remplace par un meilleur joueur disponible correspondant au profil tactique du club.
4. **Structures de Données :**
   * Utilisation de dictionnaires (`dico_equipe`) au sein des instances de `Club`, permettant un accès en temps constant $O(1)$ aux objets `Footballeur` via leur nom en guise de clé.

> **Pistes d'optimisation futures :** > * Remplacement de la boucle `for` de parcours des joueurs par une boucle `while` (arrêt prématuré de la recherche si la valeur du joueur dépasse le budget, la liste étant déjà triée).
> * Implémentation de la revente de joueurs : intégrer la valeur du joueur remplacé au budget disponible (`budget + valeur_joueur_sortant > valeur_nouveau_joueur`) pour tendre vers une exploitation budgétaire optimale (budget final proche de $0$).

---

## 🛠️ Installation et Lancement

### Prérequis
* [Python 3.x](https://www.python.org/) installé sur votre machine.

### Exécution
1. Clonez ce dépôt ou téléchargez les fichiers sources.
2. Ouvrez votre terminal à la racine du projet.
3. Exécutez la commande suivante :

```bash
python main.py
