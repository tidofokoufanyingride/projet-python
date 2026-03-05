from jeton import Jeton
from case import Case


class Grille:
    """
    Classe représentant la grille de jeu de PuissanceQuatre.

    Attributes:
        nb_lignes (int): Nombre de lignes de la grille (défaut: 6)
        nb_colonnes (int): Nombre de colonnes de la grille (défaut: 7)
        cases (dict): Associe les coordonnées des cases (tuples de deux entiers) aux cases (objets cases) de la grille
            - Chaque clé du dictionnaire est donc un tuple de format (colonne, ligne). Les index des colonnes et des
              lignes commencent à 0. La colonne d'index d'index 0 correspond à la gauche de la grille et la ligne
              d'index 0 correspond au haut de la grille.
            - Chaque valeur du dictionnaire est un objet Case

        position_dernier_coup (tuple): Coordonnées du dernier coup joué, ou None en début de partie
        suite_gagnante (list): Ensemble de coordonnées menant à la victoire d'un des joueurs, ou None en l'absence de
            gagnant.
    """

    def __init__(self, nb_lignes=6, nb_colonnes=7):
        """
        Constructeur initialisant une nouvelle grille.

        Args:
            nb_lignes (int) : Le nombre de lignes de la grille de jeu
            nb_colonnes (int) : Le nombre de colonnes de la grille de jeu
        """
        self.nb_lignes = nb_lignes
        self.nb_colonnes = nb_colonnes
        self.cases = {}
        self.initialiser_cases()

        self.position_dernier_coup = None
        self.couleur_dernier_coup = None
        self.suite_gagnante = None

    def initialiser_cases(self):
        """
        Méthode initialisant le dictionaire de cases de la grille.
        
        Notez ici que les clés du dictionnaire sont des tuples tuple (colonne, ligne).
        """
        self.cases = {}

        for col in range(self.nb_colonnes):
            for ligne in range(self.nb_lignes):
                self.cases[(col, ligne)] = Case()

    def obtenir_case(self, position):
        """
        Récupère une case dans la grille à partir de sa position.

        Args :
            position (tuple) : La position sous la forme (colonne, ligne)

        Returns :
            Case : la case correspondante sinon.
        """
        if position not in self.cases.keys():
            raise KeyError(f'Il n\'y a pas de cases à la position \"{position}\"')

        return self.cases[position]

    def position_dans_la_grille(self, position):
        """
        Vérifie si la position correspond à une coordonnée valide dans la grille.

        Args:
             position (tuple) : La position sous la forme (colonne, ligne)

        Returns:
            bool : True si la position est à l'interieur de la grille, False sinon.
        """
        return 0 <= position[0] and position[0] < self.nb_colonnes and 0 <= position[1] and position[1] < self.nb_lignes

    def coup_dans_les_limites(self, colonne):
        """
        Vérifie si un coup est dans les limites de la grille.

        Dans notre cas, comme un coup est simplement l'index d'une colonne, on vérifie que le coup est un entier positif
        et inférieur à self.nb_colonnes.

        Args :
            colonne (int): index de la colonne du coup

        Returns :
            bool : True si le coup est dans les limites, False sinon
        """
        # TODO
        return colonne >= 0 and colonne < self.nb_colonnes


    def colonne_est_pleine(self, colonne):
        """
        Vérifie si une colonne est pleine.

        Pour vérifier qu'une case est occupée, il suffit de valider que le jeton de la case n'est pas None.

        Args :
            colonne (int) : index de la colonne qui nous intéresse

        Returns :
            bool : True si la colonne est pleine, False sinon
        """
        # TODO
        for lig in range(0, self.nb_lignes):
            position = (colonne, lig)
            return not self.cases[position].jeton == None

    def grille_est_pleine(self):
        """
        Méthode qui vérifie si la grille est pleine.

        Une grille est pleine si toutes ses colonnes sont pleines.

        Returns :
            bool : True si la grille est pleine, False sinon
        """
        # TODO
        for col in range(0, self.nb_colonnes):
            if not self.colonne_est_pleine(col) and col < self.nb_colonnes:
                return False
            elif self.colonne_est_pleine(col) and col == self.nb_colonnes - 1:
                return True

    def case_est_disponible(self, position_case):
        """
        Méthode vérifiant si une case est disponible pour l'insertion d'un jeton.

        Une certaine position est disponible si elle est contenue dans les clés du dictionaire de cases ET qu'il n'y a
        pas déjà un jeton à la case à cette position.

        Args :
            position_case (tuple) : position tentée sous la forme (colonne, ligne)

        Returns :
            True si la case est disponible, False sinon
        """
        # TODO
        return position_case in self.cases.keys() and self.cases[position_case].jeton == None

    def obtenir_coups_possibles(self):
        """
        Identifie les index des colonnes où il est possible de jouer, c'est-à-dire les colonnes qui ne sont pas pleines.

        Returns :
            list : liste des index des colonnes non-pleines de la grille
        """
        # TODO
        liste_index = ()
        for col in range(0, self.nb_colonnes):
            if not self.colonne_est_pleine(col):
                liste_index += (col,)
        return liste_index


    def jouer_coup(self, colonne, couleur):
        """
        Insère un jeton de la couleur "couleur" dans la colonne "colonne".

        Cette méthode doit donc :
        - Trouver la position à laquelle le jeton sera joué dans la colonne
        - Mettre le jeton de la bonne couleur à la position déterminée
        - Mettre à jour les attributs couleur_dernier_coup et position_dernier_coup

        ATTENTION:  Ne dupliquez pas de code! Vous avez à implémenter la méthode case_est_diponible() pour vérifier
        si un jeton peut être inséré à une position.

        Args : 
            colonne (int): index de la colonne où on ajoute le jeton
            couleur (str): nom de la couleur du jeton ajouté
        """
        # TODO
        for lig in range(0, self.nb_lignes):
            position = (colonne, lig)
            if self.case_est_disponible(position):
                self.position_dernier_coup = position
                self.couleur_dernier_coup = couleur
        return self.cases[self.position_dernier_coup].mettre_jeton(Jeton(couleur))


    def obtenir_suite_direction(self, position, couleur, direction):
        """
        Méthode pour obtenir la liste complète de positions des cases consécutives contenant des jetons d'une
        même couleur, obtenue en partant d'une position en suivant une direction donnée.

        Args :
            position (tuple) : position de départ sous la forme (colonne, ligne)
            couleur (str) : string de la couleur du jeton
            direction (tuple) : Deux entiers (int) représentant la direction de recherche, soit
                (1,1), (-1,-1), (1,-1) ou (-1,1) pour une recherche en diagonale
                (1,0) ou (-1,0) pour une recherche sur une ligne
                (0,1) ou (0,-1) pour une recherche sur une colonne

        Returns :
            list : Une liste représentant toutes les positions de même couleur suivant le vecteur direction,
                   excluant la position de départ
        """
        # TODO
        liste_suite_direction = []
        col = position[0] + direction[0]
        lig = position[1] + direction[1]
        while self.position_dans_la_grille((col, lig)) and self.cases[(col, lig)].est_de_couleur(couleur):
            if not self.case_est_disponible((col, lig)):
                liste_suite_direction.append((col, lig))
            col += direction[0]
            lig += direction[1]

        return liste_suite_direction



    def rechercher_suite_gagnante(self):
        """
        Méthode déterminant si la grille actuelle possède un gagnant et qui retourne les positions gagnantes

        Pour des raisons d'efficacité de calcul, nous vous demandons d'implémenter est basée sur la
        position du dernier coup. Pensez donc à utiliser les arguments couleur_dernier_coup et position_dernier_coup.
        La méthode obtenir_suite_direction devrait aussi vous être très utile.

        Returns :
             list : Liste des positions qui forme une séquence gagnante
                    ou None s'il n'y a aucune suite gagnante dans la grille
        """
        # TODO
        directions_possibles = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)]
        if self.position_dernier_coup == None:
            return None
        else:
            for direction in directions_possibles:
                self.suite_gagnante = self.obtenir_suite_direction(self.position_dernier_coup,
                                                                   self.couleur_dernier_coup, direction)
                if len(self.suite_gagnante) >= 4:
                    return self.suite_gagnante
                else:
                    return None

    def surligner_suite_gagnante(self, suite_gagnante):
        """
        Cette méthode doit appeler Case.surligner() sur toutes les cases contenues dans l'attribut suite_gagnante.

        Args :
            suite_gagnante (list) : La suite des positions gagnantes

        """
        for position_case in suite_gagnante:
            self.obtenir_case(position_case).surligner()

    def convertir_en_chaine(self):
        """
        Retourne une chaîne de caractères où chaque case est écrite sur une ligne distincte.
        Chaque ligne contient l'information suivante : colonne,ligne,couleur

        Note : Cette méthode est utilisée pour sauvegarder une grille dans un fichier.

        Returns :
            str : La chaîne de caractères dans désirée.
        """
        chaine = ""

        for position, case in self.cases.items():
            if not case.vide:
                chaine += f"{position[0]},{position[1]},{case.jeton.couleur}\n"

        return chaine

    def charger_dune_chaine(self, chaine):
        """
        Remplit la grille à partir d'une chaîne de caractères comportant l'information d'une case sur chaque ligne.
        Chaque ligne contient l'information suivante : colonne,ligne,couleur

        Args :
            chaine (str): chaîne de caractères représentant le dictionnaire de cases formatté
        """
        self.initialiser_cases()
        #TODO
        liste = chaine.split('\n')
        for ligne_chaine in liste:
            car = ligne_chaine.split(',')
            if car != ['']:
                col = int(car[0])
                lig = int(car[1])
                coul = car[2]
                self.cases[col, lig].mettre_jeton(Jeton(coul))
            else:
                del(car)




    def __repr__(self):
        """
        Cette méthode spéciale permet de modifier le comportement d'une instance de la classe Grille pour l'affichage.
        Ainsi, l'"expression «print(une_grille)» affichera la grille à l'écran.

        Returns:
            str: La représentation de la grille.
        """
        separateur_ligne = '  +' + '---+' * self.nb_colonnes + '\n'
        resultat = '\n'
        resultat += separateur_ligne

        for ligne in range(self.nb_lignes):
            resultat += '  |'

            for colonne in range(self.nb_colonnes):
                case_formatee = "{:^3s}".format(str(self.cases[(colonne, ligne)]))
                resultat += case_formatee + '|'

            resultat += ' \n'
            resultat += separateur_ligne

        resultat += '   '

        for colonne in range(self.nb_colonnes):
            resultat += "{:^4d}".format(colonne)

        resultat += '\n'

        return resultat


