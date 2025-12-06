import numpy as np

def dynamics(t, x, u, p):
    """
    Équations dynamiques non-linéaires complètes
    x : état 12×1
    u : commande [U1, U2, U3, U4] (thrust, tau_x, tau_y, tau_z)
    p : structure de paramètres
    """
    phi, theta, psi = x[0], x[2], x[4]
    p_dot, q_dot, r_dot = x[1], x[3], x[5]

    # Trigonométrie exacte
    sp, cp = np.sin(phi),   np.cos(phi)
    st, ct = np.sin(theta), np.cos(theta)
    spsi, cpsi = np.sin(psi), np.cos(psi)

    # === Rotation ===
    dphi   = p_dot
    dtheta = q_dot
    dpsi   = r_dot

    dp_dot = (p.Iy - p.Iz)/p.Ix * q_dot*r_dot + p.Jr/p.Ix * q_dot*p.Omega_r + p.b[0]*u[1
    dq_dot = (p.Iz - p.Ix)/p.Iy * p_dot*r_dot - p.Jr/p.Iy * p_dot*p.Omega_r + p.b[1]*u[2]
    dr_dot = (p.Ix - p.Iy)/p.Iz * p_dot*q_dot + p.b[2]*u[3]

    # === Translation ===
    dx   = x[7]
    dy   = x[9]
    dz   = x[11]

    dvx = p.a[8]*x[7] + (u[0]/p.m) * (cp*spsi + sp*st*cpsi)
    dvy = p.a[9]*x[9] + (u[0]/p.m) * (cp*cpsi - sp*st*spsi)
    dvz = p.a[10]*x[11] + (u[0]/p.m) * (cp*ct) - p.g

    return np.array([
        dphi, dp_dot, dtheta, dq_dot, dpsi, dr_dot,
        dx, dvx, dy, dvy, dz, dvz
    ])