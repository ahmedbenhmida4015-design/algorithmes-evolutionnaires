import random
import numpy as np

# Données du problème
#                       M1  M2  M3
matrice_couts = np.array([[5, 3, 4],    # D1
                          [6, 7, 2]])   # D2

offres = [8, 9]          # containers disponibles dans D1, D2
demandes = [4, 5, 8]     # containers commandes par M1, M2, M3
nb_cases = len(offres) * len(demandes)

# Paramètres de l'algorithme ACO
nb_fourmis = 20
nb_iterations = 100
taux_evaporation = 0.5
depot_pheromones = 10.0
alpha = 1.0
beta = 2.0

# pheromones[a][b] : désirabilité de remplir la case b juste après la case a
pheromones = np.ones((nb_cases, nb_cases))
cout_cases = matrice_couts.flatten()

def decoder(ordre):
    # Chaque case reçoit le maximum possible dans l'ordre de remplissage choisi :
    # la solution respecte toujours les offres et les demandes
    reste_offre = offres[:]
    reste_demande = demandes[:]
    solution = np.zeros((len(offres), len(demandes)), dtype=int)
    for case in ordre:
        i, j = divmod(case, len(demandes))
        quantite = min(reste_offre[i], reste_demande[j])
        solution[i][j] = quantite
        reste_offre[i] -= quantite
        reste_demande[j] -= quantite
    return solution

def cout_total(ordre):
    return int(np.sum(decoder(ordre) * matrice_couts))

def construire_ordre():
    # La fourmi choisit l'ordre dans lequel les cases dépôt-magasin sont remplies
    ordre = [random.randrange(nb_cases)]
    while len(ordre) < nb_cases:
        restantes = [c for c in range(nb_cases) if c not in ordre]
        attrait = [(pheromones[ordre[-1]][c] ** alpha) * ((1 / cout_cases[c]) ** beta) for c in restantes]
        ordre.append(random.choices(restantes, weights=attrait)[0])
    return ordre

def mettre_a_jour_pheromones(ordres):
    global pheromones
    pheromones *= taux_evaporation
    for ordre in ordres:
        depot = depot_pheromones / cout_total(ordre)
        for a, b in zip(ordre, ordre[1:]):
            pheromones[a][b] += depot

def colonie_de_fourmis():
    meilleur_ordre, meilleur_cout = None, float('inf')
    for _ in range(nb_iterations):
        ordres = [construire_ordre() for _ in range(nb_fourmis)]
        mettre_a_jour_pheromones(ordres)
        ordre = min(ordres, key=cout_total)
        if cout_total(ordre) < meilleur_cout:
            meilleur_ordre, meilleur_cout = ordre, cout_total(ordre)
    return meilleur_ordre

ordre_final = colonie_de_fourmis()

# Afficher les résultats
print("Meilleure solution trouvée :", decoder(ordre_final).tolist())
print("Meilleure valeur trouvée :", cout_total(ordre_final))
