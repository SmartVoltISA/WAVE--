#!/usr/bin/env python3
"""Ω-LIGHT-018: heterogeneous Lorentz dissipation and discrete energy audit."""
import csv
import numpy as np
import scipy.linalg as la

N, DX, T_END = 64, 1.0, 20.0
W0 = 2.0 * np.pi * 0.12
DTS = (0.1, 0.05, 0.025)
GAMMAS = (0.0, 2.0 * np.pi * 0.025)
x = np.arange(N) * DX
EPS = np.where(x < N/2, 1.5, 2.0)
DELTA = np.where(x < N/2, 2.5, 1.2)
MASKS = (x < N/2, x >= N/2)
MATERIALS = ((1.5, 2.5), (2.0, 1.2))
E0 = 0.01*np.sin(2*np.pi*x/N) + 0.003*np.sin(6*np.pi*x/N)
H0 = 0.002*np.cos(4*np.pi*x/N)
P0 = 0.001*np.sin(2*np.pi*x/N)
V0 = 0.0003*np.cos(6*np.pi*x/N)

def maxwell_local(E, H, h):
    E = E - (h/2)*(H-np.roll(H, 1))/(DX*EPS)
    H = H - h*(np.roll(E, -1)-E)/DX
    E = E - (h/2)*(H-np.roll(H, 1))/(DX*EPS)
    return E, H

def modified_energy(E, H, P, V, h):
    backward_h = (H-np.roll(H, 1))/DX
    magnetic = np.sum(H*H - (h*h/4)*backward_h*backward_h/EPS)
    material = np.sum(P*P/DELTA + V*V/(DELTA*W0*W0))
    return 0.5*DX*(np.sum(EPS*E*E) + magnetic + material)

def run(dt, gamma, quadrature_order=24, zero_control=False):
    h = dt/2
    matrices = [
        np.array([[0., 0., -1./ep], [0., 0., 1.],
                  [de*W0*W0, -W0*W0, -gamma]])
        for ep, de in MATERIALS
    ]
    propagators = [la.expm(dt*m) for m in matrices]
    nodes, weights = np.polynomial.legendre.leggauss(quadrature_order)
    qprops = [[la.expm(0.5*dt*(q+1)*m) for m in matrices] for q in nodes]
    state = [a.copy() for a in (E0, H0, P0, V0)]
    if zero_control:
        state = [np.zeros(N) for _ in range(4)]
    E, H, P, V = state
    initial = modified_energy(E, H, P, V, h)
    loss_by_region = np.zeros(2)
    max_step = 0.0
    for _ in range(round(T_END/dt)):
        before = modified_energy(E, H, P, V, h)
        E, H = maxwell_local(E, H, h)
        old_state = np.vstack((E, P, V))
        new_state = np.empty_like(old_state)
        for j, mask in enumerate(MASKS):
            new_state[:, mask] = propagators[j] @ old_state[:, mask]
        E, P, V = new_state
        step_loss = np.zeros(2)
        if gamma:
            for q, weight in enumerate(weights):
                for j, (_, de) in enumerate(MATERIALS):
                    vq = (qprops[q][j] @ old_state[:, MASKS[j]])[2]
                    step_loss[j] += (dt*weight/2*DX
                        * np.sum(gamma*vq*vq/(de*W0*W0)))
        loss_by_region += step_loss
        E, H = maxwell_local(E, H, h)
        after = modified_energy(E, H, P, V, h)
        max_step = max(max_step, abs(after-before+float(np.sum(step_loss))))
    final = modified_energy(E, H, P, V, h)
    total_loss = float(np.sum(loss_by_region))
    return {
        "dt": dt, "gamma": gamma, "zero_control": zero_control,
        "N": N, "steps": round(T_END/dt),
        "initial_modified_energy": float(initial),
        "final_modified_energy": float(final),
        "loss_region_1": float(loss_by_region[0]),
        "loss_region_2": float(loss_by_region[1]),
        "total_lorentz_dissipation": total_loss,
        "dissipation_fraction": float(total_loss/initial) if initial else 0.0,
        "relative_global_balance_residual": float((final+total_loss-initial)/initial) if initial else float(final),
        "max_one_step_balance_residual": float(max_step),
        "quadrature_order": quadrature_order,
    }

def main():
    rows = [run(dt, gamma) for gamma in GAMMAS for dt in DTS]
    rows.append(run(0.05, 2.0*np.pi*0.025, zero_control=True))
    with open("omega_light_018_dissipation_audit.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(row)

if __name__ == "__main__":
    main()
