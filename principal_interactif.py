"""
Programme principal permettant de jouer à Puissance Quatre en mode intéractif.

Exécutez ce programme pour jouer avec un ou deux joueurs humain, ou encore pour voir le déroulement d'une
partie entre joueurs ordinateurs un tour à la fois.
"""
from partie_puissance_quatre import PartiePuissanceQuatre

partie = PartiePuissanceQuatre()

reponse = input("Entrez un nom de fichier pour charger une partie existante, ou appuyez sur 'Entrer' pour débuter "
                "une nouvelle partie: ")

reponse = reponse.strip()
nouvelle_partie = len(reponse) < 1

if not nouvelle_partie:
    try:
        partie.charger(reponse)
    except IOError:
        print("Erreur de chargement de fichier; Création d'une nouvelle partie.")
        nouvelle_partie = True

if nouvelle_partie:
    partie.demander_et_creer_joueurs()

partie.jouer()

