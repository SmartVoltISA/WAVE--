#!/usr/bin/env python3
"""Ω-LIGHT-014: heterogeneous periodic Maxwell-Lorentz modified-energy audit."""
import csv
import numpy as np
import scipy.linalg as la

N = 64
DX = 1.0
DTS = (0.1, 0.05, 0.025)
GAMMAS = (0.0, 2 * np.pi * 0.025)
T_END = 20.0
F0 = 0.12
W0 = 2 * np.pi * F0
x = np.arange(N) * DX
EPS = np.where(x < N // 2, 1.5, 2.0)
DE = np.where(x < N // 2, 2.5, 1.2)
E0 = 0.01*np.sin(2*np.pi*x/N) + 0.003*np.sin(6*np.pi*x/N)
H0 = 0.002*np.cos(4*np.pi*x/N)
P0 = 0.001*np.sin(2*np.pi*x/N)
V0 = 0.0003*np.cos(6*np.pi*x/N)
# G is the forward-difference matrix: (G u)_j = (u_{j+1}-u_j)/DX.
G = (np.roll(np.eye(N), 1, axis=1) - np.eye(N)) / DX

def energy(E, H, P, V, h):
    # H^T [I - h^2/4 G diag(1/eps) G^T] H is the exact
    # modified magnetic quadratic form for the local Maxwell shear.
    magnetic = np.eye(N) - (h*h/4) * G @ np.diag(1.0/EPS) @ G.T
    return 0.5*DX*(np.sum(EPS*E*E) + np.sum(P*P/DE)
                   + np.sum(V*V/(DE*W0*W0)) + H @ magnetic @ H)

def maxwell_local(E, H, h):
    # Symmetric A(h/2)-B(h)-A(h/2) shear; nearest-neighbour only.
    E = E + (h/2) * (np.roll(H, 1)-H) / (DX*EPS)
    H = H - h * (np.roll(E, -1)-E) / DX
    E = E + (h/2) * (np.roll(H, 1)-H) / (DX*EPS)
    return E, H

def material_matrix(gamma, j):
    return np.array([[0.0, 0.0, -1.0/EPS[j]],
                     [0.0, 0.0, 1.0],
                     [DE[j]*W0*W0, -W0*W0, -gamma]])

def run(dt, gamma):
    h = dt/2
    # Two material regions; cache their exact local propagators.
    starts = (0, N//2)
    full = [la.expm(dt*material_matrix(gamma, j)) for j in starts]
    nodes, weights = np.polynomial.legendre.leggauss(24)
    quadrature = [[la.expm(dt*(q+1)*material_matrix(gamma, j)/2)
                   for j in starts] for q in nodes]
    E, H, P, V = [a.copy() for a in (E0, H0, P0, V0)]
    u0 = energy(E, H, P, V, h)
    loss = 0.0
    max_step = 0.0
    for _ in range(round(T_END/dt)):
        ui = energy(E, H, P, V, h)
        E, H = maxwell_local(E, H, h)
        Y = np.stack((E, P, V))
        Z = np.empty_like(Y)
        for k, j in enumerate(starts):
            sl = slice(j, j+N//2)
            Z[:, sl] = full[k] @ Y[:, sl]
        E, P, V = Z
        step_loss = 0.0
        for q, weight in enumerate(weights):
            for k, j in enumerate(starts):
                sl = slice(j, j+N//2)
                vq = (quadrature[q][k] @ Y[:, sl])[2]
                step_loss += dt*weight/2 * DX * np.sum(
                    gamma*vq*vq/(DE[j]*W0*W0))
        loss += step_loss
        E, H = maxwell_local(E, H, h)
        max_step = max(max_step, abs(energy(E, H, P, V, h)-ui+step_loss))
    uf = energy(E, H, P, V, h)
    magnetic = np.eye(N) - (h*h/4)*G@np.diag(1.0/EPS)@G.T
    return {
        "gamma": gamma, "dt": dt, "initial_modified_energy": u0,
        "final_modified_energy": uf, "lorentz_damping_loss": loss,
        "relative_global_balance_residual": (uf+loss-u0)/u0,
        "max_absolute_one_step_balance_residual": max_step,
        "damping_loss_fraction": loss/u0,
        "minimum_modified_magnetic_eigenvalue": np.linalg.eigvalsh(magnetic)[0],
        "positive_modified_energy": bool(np.linalg.eigvalsh(magnetic)[0] > 0),
        "material_regions": 2, "grid_points": N, "steps": round(T_END/dt),
    }

def main():
    rows = [run(dt, gamma) for gamma in GAMMAS for dt in DTS]
    with open("omega_light_014_heterogeneous_energy.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(row)

if __name__ == "__main__":
    main()
