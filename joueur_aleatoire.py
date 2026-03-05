from joueur import Joueur
import random


class JoueurAleatoire(Joueur):
    """
    Classe modélisant un joueur ordinateur qui place son jeton au hasard.
    """

    def __init__(self, couleur):
        """
        Constructeur du joueur aléatoire.
        """
        super().__init__(couleur)

    def obtenir_type_joueur(self):
        return "Aleatoire"

    def jouer_sur_grille(self, grille):
        """
        Méthode qui choisie aléatoirement un coup parmi les coups possibles sur la grille.

        Args :
            grille (Grille), la grille sur laquelle le joueur joue
        """
        return random.choice(grille.obtenir_coups_possibles())
