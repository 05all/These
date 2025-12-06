```
Multirotor_Project/
│
├── parameters/
│   ├── params_quadrotor.m
│   ├── params_hexarotor.m
│   └── params_octorotor.m
│
├── dynamics/
│   └── multirotor_dynamics.m          ← LE FICHIER MAGIQUE (identique pour les 3)
│
├── control/
│   ├── linearize_and_LQR.m            ← Identique pour les 3
│   └── control_allocation.m           ← Identique pour les 3
│
├── simulation/
│   └── sim_multirotor.slx             ← Un seul modèle Simulink pour les 3
│
└── main.m                                 ← Choisissez ici quad/hexa/octo
```