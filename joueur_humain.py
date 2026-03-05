from joueur import Joueur


class JoueurHumain(Joueur):
    """
    Classe modélisant un joueur humain.
    """

    def __init__(self, couleur):
        """
        Cette méthode va construire un objet Joueur et l'initialiser avec la bonne couleur.
        """
        super().__init__(couleur)

    def obtenir_type_joueur(self):
        """

        Returns:
            str: Le type de jourur
        """
        return "Humain"

    def jouer_sur_grille(self, grille):
        """
        Demande à l'usager à quelle colonne il désire jouer.

        Tant que le coup entré par l'utilisateur n'est pas valide (pensez à grille.valider_coup()), on lui affiche un
        message d'erreur et on lui redemande.

        Une fois que l'on a obtenu un coup valide, on appelle ici grille.jouer_coup().

        Args :
            grille (Grille): la grille du jeu
        """

        coup_valide = False
        coup = None

        while not coup_valide:
            try:
                coup = int(input("Entrez l'index de la colonne où jouer votre jeton: "))
                if not grille.coup_dans_les_limites(coup):
                    print("Coup en dehors des limites de la grille!")
                elif grille.colonne_est_pleine(coup):
                    print("Coup dans une colonne déjà pleine!")
                else:
                    coup_valide = True
            except ValueError:
                print("Entrée invalide.")

        return coup
