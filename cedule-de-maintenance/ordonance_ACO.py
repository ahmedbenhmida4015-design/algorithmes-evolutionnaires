import random
import numpy as np

# les cas possibles de maintenance pour 1 & 2
groupe1 = ['1100', '0110', '0011']
# les cas possibles de maintenance pour 3 & 4 & 5 & 6 & 7
groupe2 = ['1000', '0100', '0010', '0001']
# capacité de chaque centrale électrique
capacite = [20, 15, 35, 40, 15, 15, 10]
capacite_totale = sum(capacite)
# consommation de l'énergie dans les quatre intervalles de l'année
intervalle = [80, 90, 65, 70]

# Paramètres de l'algorithme ACO
nb_fourmis = 20
nb_iterations = 100
taux_evaporation = 0.5
depot_pheromones = 1.0
alpha = 1.0

# codes possibles de chaque centrale
codes_centrale = [groupe1 if i < 2 else groupe2 for i in range(len(capacite))]
# pheromones[i][k] : désirabilité du k-ième code pour la centrale i
pheromones = [np.ones(len(codes)) for codes in codes_centrale]

def calculer_reserves(individu):
    # réserve de chaque intervalle = capacité totale - puissance en maintenance - demande
    reserves = []
    for i in range(4):
        puissance_perdue = sum(int(individu[j][i]) * capacite[j] for j in range(7))
        reserves.append(capacite_totale - puissance_perdue - intervalle[i])
    return reserves

def reserve_minimale(individu):
    return min(calculer_reserves(individu))

def construire_solution():
    # La fourmi choisit un code de maintenance pour chaque centrale
    return [random.choices(codes_centrale[i], weights=pheromones[i] ** alpha)[0] for i in range(len(capacite))]

def mettre_a_jour_pheromones(solutions):
    for p in pheromones:
        p *= taux_evaporation
    for individu in solutions:
        # La qualité (réserve minimale décalée pour rester positive) est déposée sur les codes choisis
        qualite = max(reserve_minimale(individu) + capacite_totale, 1) / capacite_totale
        for i, code in enumerate(individu):
            pheromones[i][codes_centrale[i].index(code)] += depot_pheromones * qualite

def colonie_de_fourmis():
    meilleure_solution, meilleure_reserve = None, -float('inf')
    for _ in range(nb_iterations):
        solutions = [construire_solution() for _ in range(nb_fourmis)]
        mettre_a_jour_pheromones(solutions)
        individu = max(solutions, key=reserve_minimale)
        if reserve_minimale(individu) > meilleure_reserve:
            meilleure_solution, meilleure_reserve = individu, reserve_minimale(individu)
    return meilleure_solution

solution_finale = colonie_de_fourmis()

# Afficher les résultats
print("Meilleure solution trouvée :", solution_finale)
print("Réserve minimale :", reserve_minimale(solution_finale))
