import numpy as np

# Données du problème
#                       M1  M2  M3
matrice_couts = np.array([[5, 3, 4],    # D1
                          [6, 7, 2]])   # D2

offres = [8, 9]          # containers disponibles dans D1, D2
demandes = [4, 5, 8]     # containers commandes par M1, M2, M3

def decoder(x):
    # Une position est un vecteur de 6 nombres entre 0 et 1 (un par case dépôt-magasin) :
    # on classe les cases selon leur nombre, ce qui donne l'ordre de remplissage.
    # Chaque case reçoit le maximum possible : la solution respecte toujours les offres et les demandes.
    reste_offre = offres[:]
    reste_demande = demandes[:]
    solution = np.zeros((len(offres), len(demandes)), dtype=int)
    for case in np.argsort(x):
        i, j = divmod(case, len(demandes))
        quantite = min(reste_offre[i], reste_demande[j])
        solution[i][j] = quantite
        reste_offre[i] -= quantite
        reste_demande[j] -= quantite
    return solution

def objective_function(x):
    # Calcul de la valeur de la fonction objectif pour le vecteur x donné : le coût total du transport
    return np.sum(decoder(x) * matrice_couts)

def pso(num_particles, num_iterations, inertia_weight_min, inertia_weight_max, cognitive_coeff, social_coeff,
        position_min, position_max, velocity_min, velocity_max, n):
    # Initialiser les positions et les vitesses des particules de manière aléatoire dans les bornes spécifiées
    particles_position = np.random.uniform(position_min, position_max, size=(num_particles, n))
    particles_velocity = np.random.uniform(velocity_min, velocity_max, size=(num_particles, n))

    # Initialiser les positions et les valeurs personnelles meilleures en fonction des positions initiales
    personal_best_positions = particles_position.copy()
    personal_best_values = np.array([objective_function(p) for p in particles_position])

    # Initialiser la position globale meilleure en fonction de la particule ayant la plus petite valeur personnelle meilleure
    global_best_index = np.argmin(personal_best_values)
    global_best_position = personal_best_positions[global_best_index, :]

    for iteration in range(num_iterations):
        # Mettre à jour le poids d'inertie en fonction du numéro d'itération
        inertia_weight = inertia_weight_min + (inertia_weight_max - inertia_weight_min) * (iteration / num_iterations)

        for i in range(num_particles):
            r1, r2 = np.random.rand(), np.random.rand()

            # Mettre à jour la vitesse en utilisant les équations de mise à jour PSO
            new_velocity = (inertia_weight * particles_velocity[i, :]
                            + cognitive_coeff * r1 * (personal_best_positions[i, :] - particles_position[i, :])
                            + social_coeff * r2 * (global_best_position - particles_position[i, :]))

            # Clipper la vitesse pour rester dans les bornes spécifiées
            particles_velocity[i, :] = np.clip(new_velocity, velocity_min, velocity_max)

            # Mettre à jour la position en fonction de la vitesse mise à jour
            particles_position[i, :] = np.clip(particles_position[i, :] + particles_velocity[i, :], position_min,
                                               position_max)

            # Mettre à jour le meilleur personnel si une meilleure solution est trouvée
            current_value = objective_function(particles_position[i, :])
            if current_value < personal_best_values[i]:
                personal_best_positions[i, :] = particles_position[i, :]
                personal_best_values[i] = current_value

        # Mettre à jour le meilleur global en fonction de la particule ayant la plus petite valeur personnelle meilleure
        global_best_index = np.argmin(personal_best_values)
        global_best_position = personal_best_positions[global_best_index, :]

    # Meilleure solution finale et sa valeur
    best_solution = global_best_position
    best_value = objective_function(best_solution)

    return best_solution, best_value

# Définir les paramètres pour l'algorithme PSO
num_particles = 50
num_iterations = 100
inertia_weight_min = 0.4
inertia_weight_max = 0.9
cognitive_coeff = np.random.uniform(0, 3)
social_coeff = np.random.uniform(0, 3)
position_min, position_max = 0, 1
velocity_min, velocity_max = -1.0, 1.0
n = 6

# Exécuter l'algorithme PSO avec les paramètres spécifiés
best_solution, best_value = pso(num_particles, num_iterations, inertia_weight_min, inertia_weight_max, cognitive_coeff,
                                social_coeff, position_min, position_max, velocity_min, velocity_max, n)

# Afficher les résultats
print("Meilleure solution trouvée :", decoder(best_solution).tolist())
print("Meilleure valeur trouvée :", best_value)
