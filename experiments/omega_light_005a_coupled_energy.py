#!/usr/bin/env python3
"""Ω-LIGHT-005A: coupled periodic Maxwell-Lorentz midpoint energy audit.

This is an implicit-midpoint, collocated-in-space reference solver with a
skew-symmetric periodic central-difference derivative. It is deliberately
NOT the Yee leapfrog/ADE solver. Its purpose is to validate the coupled
Maxwell + Lorentz energy identity independently before transferring the
balance to the staggered Yee discretization.
"""
import csv
import numpy as np
from scipy.linalg import solve

EPS_INF = 1.5
DELTA_EPS = 2.5
F_RESONANCE = 0.12
GAMMA_DAMPED = 2*np.pi*0.025
CASES = ((32, 4.0, 0.20), (64, 2.0, 0.10), (128, 1.0, 0.05))
GAMMAS = (0.0, GAMMA_DAMPED)
T_END = 100.0

def run_case(n, dx, dt, gamma):
    w0 = 2*np.pi*F_RESONANCE
    derivative = np.zeros((n, n))
    for i in range(n):
        derivative[i, (i+1) % n] = 1/(2*dx)
        derivative[i, (i-1) % n] = -1/(2*dx)
    ident, zero = np.eye(n), np.zeros((n, n))
    # State y = [E, H, P, V], V = dP/dt.
    # eps_inf E_t = -D_x H - V; H_t = -D_x E;
    # P_t = V; V_t = de*w0^2 E - w0^2 P - gamma V.
    operator = np.block([
        [zero, -derivative/EPS_INF, zero, -ident/EPS_INF],
        [-derivative, zero, zero, zero],
        [zero, zero, zero, ident],
        [DELTA_EPS*w0*w0*ident, zero, -w0*w0*ident, -gamma*ident],
    ])
    x = np.arange(n)*dx
    length = n*dx
    state = np.concatenate((
        0.01*np.sin(2*np.pi*x/length) + 0.003*np.sin(6*np.pi*x/length),
        np.zeros(3*n)
    ))
    metric = np.zeros((4*n, 4*n))
    metric[:n, :n] = EPS_INF*ident
    metric[n:2*n, n:2*n] = ident
    metric[2*n:3*n, 2*n:3*n] = ident/DELTA_EPS
    metric[3*n:, 3*n:] = ident/(DELTA_EPS*w0*w0)
    # Implicit midpoint map; solve once, then reuse.
    lhs = np.eye(4*n) - dt*operator/2
    rhs = np.eye(4*n) + dt*operator/2
    update = solve(lhs, rhs)
    steps = round(T_END/dt)
    initial = 0.5*dx*state@metric@state
    cumulative_loss = 0.0
    max_step_residual = 0.0
    for _ in range(steps):
        next_state = update@state
        midpoint = 0.5*(next_state+state)
        v_mid = midpoint[3*n:]
        loss_step = gamma*np.sum(v_mid*v_mid)/(DELTA_EPS*w0*w0)*dx*dt
        old_energy = 0.5*dx*state@metric@state
        new_energy = 0.5*dx*next_state@metric@next_state
        max_step_residual = max(max_step_residual,
                                abs(new_energy-old_energy+loss_step))
        cumulative_loss += loss_step
        state = next_state
    final = 0.5*dx*state@metric@state
    residual = final+cumulative_loss-initial
    return {
        "N": n, "dx": dx, "dt": dt, "t_end": T_END, "gamma": gamma,
        "initial_total_energy": initial, "final_total_energy": final,
        "cumulative_damping_loss": cumulative_loss,
        "global_energy_residual": residual,
        "relative_global_energy_residual": residual/initial,
        "max_abs_step_residual": max_step_residual,
    }

def main():
    rows = [run_case(n, dx, dt, gamma)
            for n, dx, dt in CASES for gamma in GAMMAS]
    with open("omega_light_005a_coupled_energy.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(row)

if __name__ == "__main__":
    main()
