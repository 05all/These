# === params_octorotor.py ===
import numpy as np

def get_params():
    p = lambda: None
    p.m  = 4.0
    p.g  = 9.81
    p.Ix = 0.25; p.Iy = 0.25; p.Iz = 0.45
    p.Jr = 2e-4
    p.l  = 0.40
    p.b_thrust = 8.5e-5
    p.b_drag   = 2.0e-6

    p.a = np.zeros(11)
    p.b = np.array([p.l*p.b_thrust/p.Ix,
                    p.l*p.b_thrust/p.Iy,
                    p.b_drag/p.Iz])

    gamma = np.pi/8
    sg = np.sin(gamma); cg = np.cos(gamma)
    alloc_thrust = p.b_thrust * np.ones(8)
    alloc_roll   = p.l*p.b_thrust * np.array([sg,-sg,-cg,-cg,-sg,sg,cg,cg])
    alloc_pitch  = p.l*p.b_thrust * np.array([cg,cg,sg,-sg,-cg,-cg,-sg,sg])
    alloc_yaw    = p.b_drag * np.array([1,-1,-1,1,1,-1,-1,1])

    p.alloc = np.vstack([alloc_thrust, alloc_roll, alloc_pitch, alloc_yaw]).T  # 8×4

    p.n_motors = 8
    p.Omega_r = 0.0
    return p