# === params_quadrotor.py ===
import numpy as np

def get_params():
    p = lambda: None                     # structure vide
    p.m  = 1.50
    p.g  = 9.81
    p.Ix = 0.034; p.Iy = 0.045; p.Iz = 0.097
    p.Jr = 6e-5
    p.l  = 0.23
    p.b_thrust = 3.13e-5
    p.b_drag   = 7.5e-7

    # Coefficients a et b
    p.a = np.zeros(11)
    p.b = np.array([p.l*p.b_thrust/p.Ix,
                    p.l*p.b_thrust/p.Iy,
                    p.b_drag/p.Iz])

    # Matrice d'allocation 4×4 (configuration +)
    p.alloc = np.array([
        [p.b_thrust,    p.b_thrust,     p.b_thrust,    p.b_thrust],
        [0,            -p.l*p.b_thrust, 0,            p.l*p.b_thrust],
        [-p.l*p.b_thrust, 0,            p.l*p.b_thrust, 0],
        [-p.b_drag,     p.b_drag,     -p.b_drag,     p.b_drag]
    ])

    p.n_motors = 4
    p.Omega_r = 0.0
    return p