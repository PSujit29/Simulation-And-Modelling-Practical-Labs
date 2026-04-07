# implementation of dynamic physical model representing wheel suspension system

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# 1. Model Parameters (Standard values for a passenger car)
m_s = 300.0    # Sprung mass (kg)
m_u = 50.0     # Unsprung mass (kg)
k_s = 15000.0  # Suspension stiffness (N/m)
c_s = 1000.0   # Suspension damping (N-s/m)
k_t = 150000.0 # Tire stiffness (N/m)

# 2. Road Profile Function (A 10cm step bump)
def road_profile(t):
    return 0.1 if 1.0 <= t <= 1.2 else 0.0

# 3. Equations of Motion (State-Space form)
# State vector X = [x_s, v_s, x_u, v_u]
def quarter_car_dynamics(t, X):
    x_s, v_s, x_u, v_u = X
    x_r = road_profile(t)
    
    # Force from suspension (spring + damper)
    f_susp = k_s * (x_s - x_u) + c_s * (v_s - v_u)
    # Force from tire (spring only)
    f_tire = k_t * (x_u - x_r)
    
    # Accelerations (a = F/m)
    a_s = -f_susp / m_s
    a_u = (f_susp - f_tire) / m_u
    
    return [v_s, a_s, v_u, a_u]

# 4. Run Numerical Simulation
t_eval = np.linspace(0, 3, 500)
sol = solve_ivp(quarter_car_dynamics, [0, 3], [0, 0, 0, 0], t_eval=t_eval)

# 5. Visualization
plt.figure(figsize=(10, 5))
plt.plot(sol.t, sol.y[0], label='Car Body (Sprung Mass)')
plt.plot(sol.t, sol.y[2], label='Wheel (Unsprung Mass)')
plt.plot(sol.t, [road_profile(t) for t in sol.t], 'k--', label='Road Profile')
plt.title('Quarter Car Suspension Response to a Bump')
plt.xlabel('Time (s)')
plt.ylabel('Displacement (m)')
plt.legend()
plt.grid(True)
plt.show()
