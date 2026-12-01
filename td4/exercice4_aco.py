import random
import numpy as np

valeurs = np.array([10, 5, 15, 7, 6, 18, 3, 12, 9, 8])
poids = np.array([2, 3, 5, 7, 1, 4, 1, 6, 3, 2])
capacite = 15
n = len(valeurs)

nb_fourmis = n
nb_iterations = 100
taux_evaporation = 0.5
Q = 1.0
alpha = 1.0
beta = 2.0

distance = np.tile(poids / valeurs, (n, 1))   # distance[i][j] = pj / Vj
tau = np.ones((n, n))

def valeur_sac(sac):
    return int(sum(valeurs[i] for i in sac))

def poids_sac(sac):
    return int(sum(poids[i] for i in sac))

def construire_sac(depart):
    sac = [depart]
    restants = [i for i in range(n) if i != depart]
    while True:
        restants = [j for j in restants if poids_sac(sac) + poids[j] <= capacite]
        if not restants:
            return sac
        i = sac[-1]
        attrait = [(tau[i][j] ** alpha) * ((1 / distance[i][j]) ** beta) for j in restants]
        j = random.choices(restants, weights=attrait)[0]
        sac.append(j)
        restants.remove(j)

def colonie_de_fourmis():
    global tau
    meilleur_sac, meilleure_valeur = None, -1
    for _ in range(nb_iterations):
        sacs = [construire_sac(random.randrange(n)) for _ in range(nb_fourmis)]
        tau *= taux_evaporation
        for sac in sacs:
            depot = Q * valeur_sac(sac) / valeurs.sum()
            for a, b in zip(sac, sac[1:]):
                tau[a][b] += depot
        sac = max(sacs, key=valeur_sac)
        if valeur_sac(sac) > meilleure_valeur:
            meilleur_sac, meilleure_valeur = sac, valeur_sac(sac)
    return meilleur_sac

print("Nombre de solutions candidates : 2^%d = %d" % (n, 2 ** n))
sac_final = colonie_de_fourmis()
print("Meilleure solution :", [1 if i in sac_final else 0 for i in range(n)])
print("Valeur totale :", valeur_sac(sac_final))
print("Poids total :", poids_sac(sac_final))
