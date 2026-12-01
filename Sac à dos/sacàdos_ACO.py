import random
import numpy as np

# valeurs[i] et poids[i] : valeur et poids de l'objet i
valeurs = np.array([10, 5, 15, 7, 6, 18, 3, 12, 9, 8])
poids = np.array([2, 3, 5, 7, 1, 4, 1, 6, 3, 2])
# poids maximal que le sac peut contenir
capacite = 15
n = len(valeurs)

# Paramètres de l'algorithme ACO
nb_fourmis = 20
nb_iterations = 100
taux_evaporation = 0.5
depot_pheromones = 1.0
alpha = 1.0
beta = 2.0

# Phéromone par objet : désirabilité de mettre l'objet dans le sac
pheromones = np.ones(n)
# Information heuristique : rapport valeur / poids
heuristique = valeurs / poids

def valeur_sac(sac):
    return int(sum(valeurs[i] for i in sac))

def poids_sac(sac):
    return int(sum(poids[i] for i in sac))

def construire_sac():
    # La fourmi ajoute des objets un par un, parmi ceux qui rentrent encore dans le sac
    sac = []
    poids_courant = 0
    candidats = list(range(n))
    while True:
        candidats = [i for i in candidats if poids_courant + poids[i] <= capacite]
        if not candidats:
            return sac
        attrait = np.array([(pheromones[i] ** alpha) * (heuristique[i] ** beta) for i in candidats])
        choix = random.choices(candidats, weights=attrait)[0]
        sac.append(choix)
        poids_courant += poids[choix]
        candidats.remove(choix)

def mettre_a_jour_pheromones(sacs):
    global pheromones
    pheromones *= taux_evaporation
    for sac in sacs:
        # Plus le sac est précieux, plus il dépose de phéromones sur ses objets
        for i in sac:
            pheromones[i] += depot_pheromones * valeur_sac(sac) / valeurs.sum()

def colonie_de_fourmis():
    meilleur_sac, meilleure_valeur = None, -1
    for _ in range(nb_iterations):
        sacs = [construire_sac() for _ in range(nb_fourmis)]
        mettre_a_jour_pheromones(sacs)
        sac = max(sacs, key=valeur_sac)
        if valeur_sac(sac) > meilleure_valeur:
            meilleur_sac, meilleure_valeur = sac, valeur_sac(sac)
    return meilleur_sac

sac_final = colonie_de_fourmis()
solution = [1 if i in sac_final else 0 for i in range(n)]

# Afficher les résultats
print("Meilleure solution trouvée :", solution)
print("Meilleure valeur trouvée :", valeur_sac(sac_final))
print("Poids total :", poids_sac(sac_final))
