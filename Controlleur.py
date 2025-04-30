#Ici se feront tous les imports


#%%

class Controlleur :
    
    def __init__(self, largeur_vue, hauteur_vue) :
        
        self.largeur_vue = largeur_vue
        self.hauteur_vue = hauteur_vue
    
    def lie_vue(self, vue) :
        self.vue = vue 