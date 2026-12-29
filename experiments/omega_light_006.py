#!/usr/bin/env python3
"""Ω-LIGHT-006: energy-compatible Yee-grid / Lorentz ADE reference.

E and P are located at electric nodes; H is located on interleaved magnetic
edges. Time integration uses implicit midpoint, not conventional explicit
leapfrog Yee. Periodic boundaries remove boundary-flux terms; no source is
applied after initialization. This checks the exact discrete energy identity.
"""
import csv
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

CASES = ((32, 4.0, 0.20), (64, 2.0, 0.10), (128, 1.0, 0.05))
GAMMAS = (0.0, 2.0 * np.pi * 0.025)
T_END = 100.0
EPS_INF, DELTA_EPS, F_RESONANCE = 1.5, 2.5, 0.12

def build_operator(n, dx, gamma):
    w0 = 2.0 * np.pi * F_RESONANCE
    rows = np.repeat(np.arange(n), 2)
    cols = np.column_stack((np.arange(n), (np.arange(n) + 1) % n)).ravel()
    vals = np.tile(np.array([-1.0 / dx, 1.0 / dx]), n)
    G = sp.csr_matrix((vals, (rows, cols)), shape=(n, n))
    I, Z = sp.eye(n, format="csr"), sp.csr_matrix((n, n))
    A = sp.bmat([
        [Z, G.T / EPS_INF, Z, -I / EPS_INF],
        [-G, Z, Z, Z],
        [Z, Z, Z, I],
        [DELTA_EPS * w0*w0*I, Z, -w0*w0*I, -gamma*I],
    ], format="csc")
    Q = sp.diags(np.r_[
        np.full(n, EPS_INF), np.ones(n),
        np.full(n, 1.0 / DELTA_EPS),
        np.full(n, 1.0 / (DELTA_EPS * w0*w0)),
    ], format="csc")
    return A, Q

def run_case(n, dx, dt, gamma, keep_trace=False):
    A, Q = build_operator(n, dx, gamma)
    left = sp.eye(4*n, format="csc") - 0.5*dt*A
    right = sp.eye(4*n, format="csc") + 0.5*dt*A
    solve = spla.factorized(left)
    x = np.arange(n)*dx
    length = n*dx
    E = 0.01*np.sin(2*np.pi*x/length) + 0.003*np.sin(6*np.pi*x/length)
    H = 0.002*np.cos(4*np.pi*x/length)
    P = 0.001*np.sin(2*np.pi*x/length)
    V = 0.0003*np.cos(6*np.pi*x/length)
    state = np.r_[E, H, P, V]
    def energy(y):
        return 0.5*dx*float(y @ (Q @ y))
    steps = round(T_END/dt)
    u_initial = energy(state)
    cumulative_loss = 0.0
    max_step_residual = 0.0
    trace = []
    for k in range(steps):
        next_state = solve(right @ state)
        midpoint = 0.5*(next_state + state)
        vmid = midpoint[3*n:]
        step_loss = gamma*float(vmid @ vmid)/(DELTA_EPS*(2*np.pi*F_RESONANCE)**2)*dx*dt
        residual = energy(next_state)-energy(state)+step_loss
        max_step_residual = max(max_step_residual, abs(residual))
        cumulative_loss += step_loss
        state = next_state
        if keep_trace:
            trace.append((k+1, (k+1)*dt, energy(state), cumulative_loss,
                          energy(state)+cumulative_loss-u_initial))
    u_final = energy(state)
    residual = u_final+cumulative_loss-u_initial
    row = dict(N=n, dx=dx, dt=dt, steps=steps, gamma=gamma,
        U_initial=u_initial, U_final=u_final, damping_loss=cumulative_loss,
        global_residual=residual, relative_global_residual=residual/u_initial,
        max_step_residual=max_step_residual)
    return row, trace

def main():
    summary, histories = [], []
    for n, dx, dt in CASES:
        for gamma in GAMMAS:
            row, trace = run_case(n, dx, dt, gamma, keep_trace=(n == 128))
            summary.append(row)
            for step, time, stored, loss, residual in trace:
                histories.append(dict(N=n, dx=dx, dt=dt, gamma=gamma, step=step,
                    time=time, stored_energy=stored, cumulative_damping_loss=loss,
                    balance_residual=residual))
    for name, data in (("omega_light_006_summary.csv", summary),
                       ("omega_light_006_finest_energy_history.csv", histories)):
        with open(name, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(data[0]))
            writer.writeheader()
            writer.writerows(data)
    for row in summary:
        print(row)

if __name__ == "__main__":
    main()
