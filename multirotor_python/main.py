import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.linalg import solve_continuous_are

# Import des paramètres
from params_quadrotor import get_params as get_quad
# Décommentez la ligne que vous voulez
# from params_hexarotor import get_params as get_quad
# from params_octorotor import get_params as get_quad

p = get_quad()

# Point d'équilibre
Xeq = np.zeros(12)
Ueq = np.array([p.m * p.g, 0, 0, 0])

# Linéarisation manuelle autour hover (petits angles)
A = np.zeros((12,12))
B = np.zeros((12,4))

A[0,1] = 1; A[2,3] = 1; A[4,5] = 1
A[6,7] = 1; A[8,9] = 1; A[10,11] = 1

# Couplages gravité
A[7,2] =  p.g   # θ → ẍ
A[9,0] = -p.g   # φ → ÿ

B[1,1] = p.b[0]
B[3,2] = p.b[1]
B[5,3] = p.b[2]
B[11,0] = 1/p.m

# LQR
Q = np.diag([20,10,20,10,10,10, 1,1,1,1,50,10])   # à tuner
R = np.diag([0.1, 1, 1, 1])
P = solve_continuous_are(A, B, Q, R)
K = np.linalg.inv(R) @ B.T @ P

print("Gain LQR K (4×12) :\n", np.round(K, 3))

# Fonction avec LQR en boucle fermée
def closed_loop(t, x):
    u = Ueq - K @ (x - Xeq)
    u[0] = max(u[0], 0)          # thrust ≥ 0
    return dynamics(t, x, u, p)

# Simulation
sol = solve_ivp(closed_loop, [0, 15], Xeq + [0,0,0,0,0,0, 0,0,0,0,1,0],
                method='RK45', rtol=1e-6)

# Plot
plt.figure(figsize=(10,6))
plt.subplot(2,1,1); plt.plot(sol.t, sol.y[10]); plt.grid(); plt.ylabel('z [m]')
plt.subplot(2,1,2); plt.plot(sol.t, np.rad2deg(sol.y[[0,2,4]]).T); plt.grid(); plt.legend(['φ','θ','ψ'])
plt.xlabel('Time [s]'); plt.show()