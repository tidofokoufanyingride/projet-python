"""
Programme principal permettant d'exécuter le jeu de Puissance Quatre en mode automatique.

Exécutez ce programme pour jouer automatiquement plusieurs parties entre joueurs ordinateurs.
En particulier, cela vous permet de tester les aptitudes de votre joueur "Robot" contre le joueur "Aléatoire"!
"""
from partie_puissance_quatre import PartiePuissanceQuatre

print("Choisissez un des trois modes de jeu automatique:")
print("(1) Joueur aléatoire contre joueur robot")
print("(2) Joueur robot contre joueur robot")
print("(3) Joueur aléatoire contre joueur aléatoire")
choix = input("Choix (défaut:1) : ").strip()

if choix not in ('1', '2', '3'):
    print("Choix invalide. Nous prenons le mode par défaut.")
    choix = '1'

if choix == '1':
    joueur_1, joueur_2 = "Aleatoire", "Robot"
elif choix == '2':
    joueur_1, joueur_2 = "Robot", "Robot"
else:
    joueur_1, joueur_2 = "Aleatoire", "Aleatoire"

try:
    nb_parties = int(input("Combien de parties? (défaut:10): ").strip())
    if nb_parties < 1:
        raise ValueError
except ValueError:
    print("Choix invalide. Nous prenons le nombre de parties par défaut.")
    nb_parties = 10


scores = {"nulle": 0, "jaune": 0, "rouge": 0,}
for i in range(nb_parties):
    print(f"----------------- Partie #{i} -----------------")
    partie = PartiePuissanceQuatre()
    partie.creer_joueurs(joueur_1, joueur_2)
    verdict = partie.jouer(mode_silencieux=True)
    scores[verdict] += 1

print(f"------------- Résultats finaux -------------")
for cle in scores:
    print(f'Parties "{cle}": {scores[cle]}')

