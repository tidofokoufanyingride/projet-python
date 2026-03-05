"""
Exécuter ce fichier pour effectuer les tests unitaire de la classe Grille.

Attention : Ces tests ne sont pas exhaustifs. D'autres tests seront utilisés lors de la correction
"""
from grille import Grille
from jeton import Jeton


def grille_pleine():
    grille = grille_base()

    for col in range(grille.nb_colonnes):
        for ligne in range(grille.nb_lignes):
            if (col + ligne) % 2 == 0:
                couleur = "jaune"
            else:
                couleur = "rouge"
            grille.cases[(col, ligne)].mettre_jeton(Jeton(couleur))
            
    grille.position_dernier_coup = (0, 0)
    grille.couleur_dernier_coup = "jaune"
            
    return grille


def grille_base():
    return Grille()


def grille_colonne0_pleine():
    grille = grille_base()

    for ligne in range(grille.nb_lignes):
        grille.cases[(0, ligne)].mettre_jeton(Jeton("jaune"))

    grille.position_dernier_coup = (0, 0)
    grille.couleur_dernier_coup = "jaune"

    return grille


def grilles_egales(grille_attendue, grille_retournee):
    if grille_attendue.keys() != grille_retournee.keys():
        return False

    for position, case in grille_attendue.items():
        jeton_attendu = case.jeton
        jeton_retourne = grille_attendue[position].jeton

        if jeton_attendu is None:
            if jeton_retourne is not None:
                return False
        else:
            if not grille_retournee[position].jeton.couleur == case.jeton.couleur:
                return False

    return True


# Tests 
def tests_grille_est_pleine():
    assert grille_pleine().grille_est_pleine(), \
        "Grille.grille_est_pleine() devrait retourner True quand la grille est pleine"
            
    assert not grille_base().grille_est_pleine(), \
        "Grille.grille_est_pleine() devrait retourner False quand la grille n'est pas pleine"
            
    assert not grille_colonne0_pleine().grille_est_pleine(), \
        "Grille.grille_est_pleine() devrait retourner False quand seulement une colonne est pleine"


def tests_colonne_pleine():
    assert grille_colonne0_pleine().colonne_est_pleine(0), \
        "Grille.colonne_est_pleine() devrait retourner True pour une colonne pleine"
            
    assert not grille_colonne0_pleine().colonne_est_pleine(1), \
        "Grille.colonne_est_pleine() devrait retourner False pour une colonne vide"
            
    grille_une_colonne_non_vide = grille_base()
    grille_une_colonne_non_vide.cases[(1, grille_une_colonne_non_vide.nb_lignes - 1)].mettre_jeton(Jeton("jaune"))
    
    assert not grille_une_colonne_non_vide.colonne_est_pleine(1), \
        "Grille.colonne_est_pleine() devrait retourner False pour une colonne non pleine"


def tests_coup_dans_les_limites():
    grille = grille_base()

    assert not grille.coup_dans_les_limites(-1), \
        "Grille.coup_dans_les_limites() devrait retourner False pour une colonne négative"
            
    assert not grille.coup_dans_les_limites(grille.nb_colonnes), \
        "Grille.coup_dans_les_limites() devrait retourner False pour une colonne >= N_COLONNES"
            
    assert grille.coup_dans_les_limites(3), \
        "Grille.coup_dans_les_limites() devrait retourner True pour une colonne dans les limites"


def tests_jouer_coup():
    grille_avec_coup = grille_base()

    grille_avec_coup.jouer_coup(3, "jaune")

    position_attendue_coup = (3, grille_avec_coup.nb_lignes - 1)

    assert grille_avec_coup.couleur_dernier_coup == "jaune", \
        "Grille.jouer_coup() devrait incrémenter l'attribut couleur_dernier_coup"
            
    assert grille_avec_coup.position_dernier_coup == position_attendue_coup, \
        "Grille.jouer_coup() devrait incrémenter l'attribut position_dernier_coup"
            
    assert grille_avec_coup.cases[position_attendue_coup].jeton is not None, \
        "Grille.jouer_coup() devrait ajouter un jeton dans le dictionaire de cases"
            
    assert grille_avec_coup.cases[position_attendue_coup].jeton.couleur == "jaune", \
        "Grille.jouer_coup() devrait ajouter un jeton de la bonne couleur dans le dictionaire de cases"


def tests_case_est_disponible():
    assert grille_base().case_est_disponible((0, 0)), \
        "Grille.case_est_disponible() devrait retourner True pour une case libre"
            
    assert not grille_base().case_est_disponible((-1, -1)), \
        "Grille.case_est_disponible() devrait retourner False pour une case hors limites"
            
    assert not grille_pleine().case_est_disponible((3, 3)), \
        "Grille.case_est_disponible() devrait retourner False pour une case déjà occupée"


def tests_rechercher_suite_gagnante():
    grille_sans_position_dernier_coup = grille_base()
    grille_sans_position_dernier_coup.position_dernier_coup = None
    
    assert grille_sans_position_dernier_coup.rechercher_suite_gagnante() is None, \
        "Grille.rechercher_suite_gagnante() devrait retourner None quand il n'y a pas de position dernier coup"
            
    grille_sans_gagnant = grille_base()
    grille_sans_gagnant.jouer_coup(0, "jaune")

    assert grille_sans_gagnant.rechercher_suite_gagnante() is None, \
        "Grille.rechercher_suite_gagnante() devrait retourner None quand il n'y a pas de gagnant"

    grille_avec_gagnant = grille_colonne0_pleine()
    
    assert len(grille_avec_gagnant.rechercher_suite_gagnante()) >= 4, \
        "Grille.rechercher_suite_gagnante() devrait retourner la suite gagnante"


def tests_obtenir_case():
    grille = grille_base()

    assert grille.obtenir_case((3, 5)).vide, \
        "Grille.obtenir_case() devrait retourner une case vide"

    grille.jouer_coup(3, "jaune")

    assert not grille.obtenir_case((3, 5)).vide, \
        "Grille.obtenir_case() devrait retourner une case non-vide"


def tests_chaine():
    chaine_attendue = "0,0,jaune\n0,1,jaune\n0,2,jaune\n0,3,jaune\n0,4,jaune\n0,5,jaune\n"

    assert grille_colonne0_pleine().convertir_en_chaine() == chaine_attendue, \
        "Grille.convertir_en_chaine() devrait retourner une chaine contenant " + \
        "toutes les cases au format spécifié."

    grille_attendue = grille_colonne0_pleine().cases

    grille = Grille()
    grille.charger_dune_chaine(chaine_attendue)

    grille_retournee = grille.cases

    assert grilles_egales(grille_attendue, grille_retournee), \
        "Grille.charger_dune_chaine() devrait retourner une grille contenant " + \
        "toutes les cases contenues dans la chaîne."


def tests_obtenir_suite_direction():
    grille = grille_base()
    grille.cases[(0, grille.nb_lignes - 1)].mettre_jeton(Jeton("jaune"))

    assert grille.obtenir_suite_direction((0, grille.nb_lignes - 1), "jaune", [1, -1]) == [], \
        "Grille.obtenir_sequence_vecteur() devrait retourner une liste vide " + \
        "quand il n'y a pas de jeton dans la direction du vecteur"

    sequence_attendue = []

    for i in range(1, 5):
        position = (i, grille.nb_lignes - (i + 1))
        sequence_attendue.append(position)
        grille.cases[position].mettre_jeton(Jeton("jaune"))

    assert grille.obtenir_suite_direction((0, grille.nb_lignes - 1), "jaune", [1, -1]) == sequence_attendue, \
        "Grille.obtenir_sequence_vecteur() devrait retourner tous les " + \
        "jetons de la bonne couleur dans la direction du vecteur"

    sequence_attendue = [(1, grille.nb_lignes - 2), (2, grille.nb_lignes - 3)]
    grille.cases[(3, grille.nb_lignes - 4)].mettre_jeton(Jeton("rouge"))

    assert grille.obtenir_suite_direction((0, grille.nb_lignes - 1), "jaune", [1, -1]) == sequence_attendue, \
        "Grille.obtenir_sequence_vecteur() devrait couper sa séquence de jetons " + \
        "lorsqu'un jeton d'une autre couleur est rencontré"


if __name__ == "__main__":
    print("Exécution des tests unitaires...")
    tests_grille_est_pleine()
    tests_colonne_pleine()
    tests_coup_dans_les_limites()
    tests_jouer_coup()
    tests_chaine()
    tests_obtenir_case()
    tests_case_est_disponible()
    tests_obtenir_suite_direction()
    tests_rechercher_suite_gagnante()
    print("Tests unitaires complétés avec succès!")