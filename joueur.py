

class Joueur:
    """
    Classe de base représentant les joueurs.

    Attributes:
        couleur (str) : La couleur du joueur ("jaune" ou "rouge")
    """

    def __init__(self, couleur):
        """
        Le constructeur global de Joueur.

        Args : 
            couleur (str): La couleur du joueur ("jaune" ou "rouge").
        """
        if couleur not in ("jaune", "rouge"):
            raise ValueError("Couleur invalide.")

        self.couleur = couleur

    def obtenir_type_joueur(self):
        """
        Retourne l'identifiant du type de joueur,

        Cette méthode doit être implémentée par les classes dérivées.

        Returns :
            str : un identifiant
        """
        raise NotImplementedError("Cette méthode doit être appelée sur un objet d'une classe dérivée de Joueur.")

    def jouer_sur_grille(self, grille):
        """
        Méthode par laquelle un joueur choisit une colonne pour jouer son jeton.

        Cette méthode doit être implémentée par les classes dérivées.

        Args : 
            grille (Grille) : la grille du jeu

        Returns :
            int : L'index de la colonne où le joueur place son jeton.
        """
        raise NotImplementedError("Cette méthode doit être appelée sur un objet d'une classe dérivée de Joueur.")


