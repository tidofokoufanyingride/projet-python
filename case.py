
class Case:
    """
    Classe représentant une case de la grille de jeu.

    Attributes :
        vide (bool) : True si la case est vide, False si elle contient un jeton
        jeton (Jeton): Un objet représentant le jeton de la case, ou None si la case est vide
    """
    def __init__(self):
        """
        Constructeur de la classe Case
        """
        self.vide = True
        self.jeton = None

    def mettre_jeton(self, jeton):
        """

        Args:
            jeton:
        """
        self.vide = False
        self.jeton = jeton

    def est_de_couleur(self, couleur):
        """
        Permet de vérifier si le jeton est d'une certaine couleur.

        Args:
            couleur (str) : Le nom de la couleur.

        Returns:
            bool : True si la case contient un jeton de la couleur spécifiée, False sinon
        """
        if self.vide:
            return False

        return self.jeton.couleur == couleur

    def surligner(self):
        """
        Active le surlignement du jeton
        """
        self.jeton.activer_surlignement()
    
    def __str__(self):
        """
        Méthode spéciale retournant une représentation de la case sous la forme d'une chaîne de caractères.

        Returns:
            str: Texte représentant de la case.
        """
        if self.vide:
            return " "
        else:
            return str(self.jeton)
        
