import numpy as np

# Exercice 3 : maximiser f(x) = -x^2 + 4x avec x dans [-5, 5] par PSO
borne_min, borne_max = -5, 5
c1 = 0.8   # inertie
c2 = 2     # accélération cognitive
c3 = 2     # accélération sociale

def f(x):
    return -x ** 2 + 4 * x

# ---------- Question 1 : calcul sur l'exemple (x1=2, x2=4, x3=-1, v=0) ----------
def question_1():
    x = np.array([2.0, 4.0, -1.0])
    v = np.zeros(3)

    # a) meilleure position de chaque particule : à l'initialisation, c'est sa position
    pbest = x.copy()
    print("a) pbest :", pbest, "f(pbest) :", f(pbest))

    # b) meilleure position globale : celle qui a le plus grand f
    gbest = pbest[np.argmax(f(pbest))]
    print("b) gbest :", gbest, "f(gbest) :", f(gbest))

    # c) première itération
    r1, r2 = np.random.rand(), np.random.rand()
    v = c1 * v + c2 * r1 * (pbest - x) + c3 * r2 * (gbest - x)
    x = np.clip(x + v, borne_min, borne_max)
    meilleur = f(x) > f(pbest)
    pbest = np.where(meilleur, x, pbest)
    gbest = pbest[np.argmax(f(pbest))]
    print(f"c) r1 = {r1:.3f}, r2 = {r2:.3f}")
    print("   nouvelles vitesses v1 :", v)
    print("   nouvelles positions x1 :", x)
    print("   nouveaux pbest :", pbest)
    print("   nouveau gbest :", gbest, "f(gbest) :", f(gbest))

# ---------- Question 2 a) : initialisation de n particules ----------
def initialiser(n):
    # Complexité O(n) : n tirages de position, n de vitesse, n évaluations de f
    x = np.random.uniform(borne_min, borne_max, n)
    v = np.random.uniform(-(borne_max - borne_min), borne_max - borne_min, n)
    pbest = x.copy()
    gbest = pbest[np.argmax(f(pbest))]
    return x, v, pbest, gbest

# ---------- Question 2 c) : algorithme PSO complet ----------
def pso(n=20, nb_iterations=100):
    x, v, pbest, gbest = initialiser(n)
    for _ in range(nb_iterations):
        r1, r2 = np.random.rand(n), np.random.rand(n)
        v = c1 * v + c2 * r1 * (pbest - x) + c3 * r2 * (gbest - x)
        x = np.clip(x + v, borne_min, borne_max)
        meilleur = f(x) > f(pbest)
        pbest = np.where(meilleur, x, pbest)
        gbest = pbest[np.argmax(f(pbest))]
    return gbest

print("=== Question 1 ===")
question_1()

print("\n=== Question 2 : PSO complet ===")
solution = pso()
print("Meilleur x trouvé :", solution)
print("f(x) :", f(solution), "(optimum théorique : x = 2, f = 4)")
