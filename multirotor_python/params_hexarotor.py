# === params_hexarotor.py ===
import numpy as np

def get_params():
    p = lambda: None
    p.m  = 2.4
    p.g  = 9.81
    p.Ix = 0.10; p.Iy = 0.12; p.Iz = 0.20
    p.Jr = 1e-4
    p.l  = 0.30
    p.b_thrust = 5.5e-5
    p.b_drag   = 1.2e-6

    p.a = np.zeros(11)
    p.b = np.array([p.l*p.b_thrust/p.Ix,
                    p.l*p.b_thrust/p.Iy,
                    p.b_drag/p.Iz])

    # Allocation classique hexa (octogone régulier simplifié)
    s60 = np.sqrt(3)/2
    c60 = 0.5
    p.alloc = p.b_thrust * np.array([
        [1,1,1,1,1,1],
        [s60, 0, -s60, -s60, 0, s60],
        [c60, 1, c60, -c60, -1, -c60],
        [1/p.b_thrust*p.b_drag, -1, 1, -1, 1, -1]
    ]).T   # 6×4

    p.n_motors = 6
    p.Omega_r = 0.0
    return p