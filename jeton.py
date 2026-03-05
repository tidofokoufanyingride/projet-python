import colorama


class Jeton:
    """
     Classe représentant un jeton du jeu de Puissance Quatre

     Attributes:
         symbole (str): caractère représentant le jeton
         couleur (str): La couleur du jeton ("jaune" ou "rouge")
         surligner (bool): Indique si l'affichage du jeton doit être surligné, ce qui représente un jeton
            appartenant à la suite gagnante
    """
    def __init__(self, couleur):
        """
        Constructeur de la classe Jeton.

        Args:
            couleur (str): La couleur du jeton ("jaune" ou "rouge")
        """
        if couleur not in ('jaune', 'rouge'):
            raise ValueError(f'Couleur de jeton invalide: "{couleur}".')

        self.symbole = u"\u25CF"
        self.couleur = couleur
        self.surligner = False

    def activer_surlignement(self):
        """
        Active le surlignement lors de l'affichage, ce qui représente un jeton appartenant à la suite gagnante.
        """
        self.surligner = True

    def __str__(self):
        """
        Méthode spéciale retournant la représentation textuelle du jeton.
        Grâce au module colorama, les jetons seront affichés en couleur dans la console.

        Returns:
            str : La représentation textuelle du jeton.
        """
        chaine = " " + self.symbole + " "

        if self.couleur == "jaune":
            chaine = colorama.Fore.LIGHTYELLOW_EX + chaine + colorama.Fore.RESET
        elif self.couleur == "rouge":
            chaine = colorama.Fore.LIGHTRED_EX + chaine + colorama.Fore.RESET

        if self.surligner:
            chaine = colorama.Back.LIGHTGREEN_EX + chaine + colorama.Back.RESET

        return chaine

