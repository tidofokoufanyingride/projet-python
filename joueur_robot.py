from joueur import Joueur


class JoueurRobot(Joueur):
    """
    Classe modélisant un joueur automatique qui choisie une colonne de manière "intelligente",
    c'est-à-dire qu'il prend en considération l'état de la grille pour choisir son coup.

    Vous devez compléter cette classe en utilisant la stratégie de votre invention.
    Vous pouvez ajouter autant de méthodes et d'attributs que vous le désirez

    Pour avoir tous les points, votre joueur doit gagner contre le joueur "aléatoire". Notez qu'il n'est pas
    nécessaire de créer une "intelligence artificielle" très évoluée pour atteindre cet objectif, il faut simplement
    être un peu plus futé que le hasard!

    Attributes:
        À vous de compléter!
    """

    def __init__(self, couleur):
        """
        Constructeur du joueur robot.
        """
        super().__init__(couleur)

    def obtenir_type_joueur(self):
        return "Robot"

    def jouer_sur_grille(self, grille):
        """
        Méthode qui choisie un coup parmi les coups possibles sur la grille de manière "Intelligente".

        Args :
            grille (Grille):
        """

        # TODO
        from random import randint
        directions_possibles = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)]
        coup = None
        if grille.position_dernier_coup == None:
            coup = randint(0, grille.nb_colonnes - 1)
        else:
            for direction in directions_possibles:
                liste_recherchee = grille.obtenir_suite_direction(grille.position_dernier_coup, grille.couleur_dernier_coup, direction)
                if len(liste_recherchee) >= 2:
                    coup = grille.position_dernier_coup[0] + direction[0]
                else:
                    liste = grille.obtenir_coups_possibles()
                    index = randint(0, len(liste)-1)
                    coup = liste[index]
        return coup


