from grille import Grille
from joueur_humain import JoueurHumain
from joueur_aleatoire import JoueurAleatoire
from joueur_robot import JoueurRobot


class PartiePuissanceQuatre:
    """
    Gère de déroulement d'une partie de Puissance Quatre

    Attributes:
        grille (Grille) : La grille où seront joués les jetons
        joueur_jaune (Joueur) : Le premier joueur
        joueur_rouge (Joueur) : Le deuxième joueur
        joueur_courant (Joueur) : Référence sur le joueur dont c'est le tour
        gagnant_partie (str) : Si la partie est terminée et non-nulle, couleur du joueur gagnant
        suite_gagnante (list) : Si la partie est terminée et non-nulle, positions des jetons ayant menés à la victoire
        partie_nulle (bool) : True, Si la partie est terminée et elle est nulle, False sinon
    """
    def __init__(self):
        """
        Méthode d'initialisation d'une partie.
        """
        self.grille = Grille()

        self.joueur_jaune = None
        self.joueur_rouge = None
        self.joueur_courant = None

        self.gagnant_partie = None
        self.suite_gagnante = None
        self.partie_nulle = False

    def demander_et_creer_joueurs(self):
        """
        Demande à l'usager quels types de joueurs il désire pour la partie.
        """

        types_joueurs = {'h': 'Humain', 'a': 'Aleatoire', 'r': 'Robot'}
        joueurs = {}

        for couleur in ('jaune', 'rouge'):
            print("Quel type de joueur désirez-vous pour la couleur " + couleur + "?")

            for cle in types_joueurs:
                print(f"({cle}) {types_joueurs[cle]}")
            choix = input('Choix: ')

            while choix not in types_joueurs:
                print("Le type entré est invalide. Recommencez.")
                choix = input('Choix: ')

            self.creer_joueur_selon_type(types_joueurs[choix], couleur)

        self.joueur_courant = self.joueur_jaune

    def creer_joueurs(self, type_joueur_jaune, type_joueur_rouge):
        """
        Créé les objets correspondant aux joueurs avant le début de la partie

        Args :
            type_joueur_jaune (str) : Le type du joueur jaune
            type_joueur_rouge (str) : Le type du joueur rouge
        """
        self.creer_joueur_selon_type(type_joueur_jaune, "jaune")
        self.creer_joueur_selon_type(type_joueur_rouge, "rouge")
        self.joueur_courant = self.joueur_jaune

    def creer_joueur_selon_type(self, type_joueur, couleur):
        """
        Crée l'objet Joueur approprié, selon le type passé en paramètre.

        Args :
            type_joueur (str) : le type de joueur, "Humain", "Aleatoire" ou "IA"
            couleur (str) : la couleur du jeton joué par le jouer, "jaune" ou "rouge"
        """
        if type_joueur == 'Humain':
            joueur = JoueurHumain(couleur)
        elif type_joueur == 'Aleatoire':
            joueur = JoueurAleatoire(couleur)
        elif type_joueur == 'Robot':
            joueur = JoueurRobot(couleur)
        else:
            raise ValueError(f'Type de joueur invalide: "{type_joueur}".')

        if couleur == 'jaune':
            self.joueur_jaune = joueur
        elif couleur == 'rouge':
            self.joueur_rouge = joueur
        else:
            raise ValueError(f'Couleur invalide: "{couleur}".')

    def jouer(self, mode_silencieux=False):
        """
        Méthode implémentant la boucle principale de jeu.

        Args :
            mode_silencieux (bool) : Lorsque le mode silencieux est activé (True), seulement la grille à la fin du jeu
                est affichée. Cela permet de faire des parties rapides entre les joueurs Aléatoire et Robot.

        Returns :
            str : le vainqueur de la partie ("jaune" ou "rouge") ou "nulle" si la partie est nulle.
        """
        if not mode_silencieux:
            print(f'Partie entre {self.joueur_jaune.obtenir_type_joueur()} (jetons jaunes) et '
                  f'{self.joueur_rouge.obtenir_type_joueur()} (jetons rouges)!')
            print(self.grille)

        continuer_partie = True

        while continuer_partie:
            if not mode_silencieux:
                print(f"C'est au tour du joueur {self.joueur_courant.couleur} de jouer.")

            coup = self.joueur_courant.jouer_sur_grille(self.grille)
            self.grille.jouer_coup(coup, self.joueur_courant.couleur)

            if not mode_silencieux:
                print(f"Le joueur {self.joueur_courant.couleur} a placé son jeton en position {coup}.")
                print(self.grille)

            if self.partie_terminee():
                continuer_partie = False
                self.afficher_fin_partie()
            else:
                self.changer_joueur()

            if continuer_partie and not mode_silencieux:
                choix = input("Entrez 'q' pour quitter la partie, ou une autre touche pour continuer. ")
                if choix.lower().strip() == "q":
                    continuer_partie = False
                    choix = input("Si vous désirez sauvegarder la partie, entrez un nom de fichier "
                                  "('Entrer' pour quitter directement):  ")

                    if choix.lower().strip() != "":
                        self.sauvegarder(choix)

        if self.partie_nulle:
            return "nulle"
        return self.gagnant_partie

    def partie_terminee(self):
        """
        Méthode vérifiant si la partie est terminée.

        Si la grille est pleine, on ajuste l'attribut partie_nulle à True.
        Si la grille possède un gagnant, on assigne la couleur du joueur courant à l'attribut gagnant_partie et on
            met à jour l'attribut suite_gagnante.

        Returns :
            bool : True si la partie est terminée, False sinon
        """
        if self.grille.grille_est_pleine():
            self.partie_nulle = True
            return True

        suite = self.grille.rechercher_suite_gagnante()

        if suite is not None:
            self.gagnant_partie = self.joueur_courant.couleur
            self.suite_gagnante = suite
            return True

        return False
        
    def changer_joueur(self):
        """
        En fonction de la couleur du joueur courant actuel, met à l'attribut joueur_courant et couleur_joueur_courant.
        """
        if self.joueur_courant.couleur == "jaune":
            self.joueur_courant = self.joueur_rouge
        else:
            self.joueur_courant = self.joueur_jaune

    def afficher_fin_partie(self):
        """
        Méthode qui gère le comportement de fin de partie.

        Si l'attribut gagnant_partie n'est pas None, on surligne la séquence gagnante de la grille et on affiche un
        message approprié pour féliciter le gagnant en plus d'afficher la grille avec la séquence gagnante surlignée.

        Sinon, on affiche le message d'un match nul.
        """
        if self.gagnant_partie is not None:
            self.grille.surligner_suite_gagnante(self.suite_gagnante)
            print(f"Le gagnant de la partie est le joueur {self.gagnant_partie}!")
            print(self.grille)
        else:
            print("Match nul! Aucun des deux joueurs n'a réussi à l'emporter.")
            print(self.grille)

    def sauvegarder(self, nom_fichier):
        """
        Sauvegarde une partie dans un fichier. Le fichier contiendra :
        - Une ligne indiquant la couleur du joueur courant.
        - Une ligne contenant le type du joueur jaune.
        - Une ligne contenant le type du joueur rouge.
        - Le reste des lignes correspondant à la grille. Voir la
          méthode convertir_en_chaine de la grille pour le
          format.

        Args :
            nom_fichier, le string du nom du fichier où sauvegarder.
        """
        fichier = open(nom_fichier, "w")
        fichier.write(f"{self.joueur_courant.couleur}\n")
        fichier.write(f"{self.joueur_jaune.obtenir_type_joueur()}\n")
        fichier.write(f"{self.joueur_rouge.obtenir_type_joueur()}\n")
        fichier.writelines(self.grille.convertir_en_chaine())
        fichier.close()

    def charger(self, nom_fichier):
        """
        Charge une partie dans à partir d'un fichier. Le fichier a le même format que la méthode de sauvegarde.

        Args:
            nom_fichier (str) : Le nom du fichier à charger.
        """
        # TODO
        fichier = open(nom_fichier, "r")
        self.joueur_courant = (fichier.readline()).split('\n')
        self.joueur_jaune.obtenir_type_joueur = (fichier.readline()).split('\n')
        self.joueur_rouge.obtenir_type_joueur = (fichier.readline()).split('\n')
        self.grille.charger_dune_chaine(fichier.read())
        fichier.close()
