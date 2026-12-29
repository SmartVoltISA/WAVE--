#!/usr/bin/env python3
"""Ω-LIGHT-007 diagnostic: periodic Fourier-mode amplification of Ω-LIGHT-004 ADE."""
import csv, math
import numpy as np

EPS_INF, DELTA_EPS, F0 = 1.5, 2.5, 0.12
S = 0.25
CASES = ((32, 2.0), (64, 1.0), (128, 0.5))
GAMMAS = (0.0, 2.0 * math.pi * 0.025)
MODE = 1

def amplification_eigenvalues(n, dx, gamma):
    dt = S * dx
    w0 = 2.0 * math.pi * F0
    q = 2.0 * math.pi * MODE / n
    g = (np.exp(1j*q) - 1.0) / dx
    gt = (np.exp(-1j*q) - 1.0) / dx
    den = 1.0 + gamma * dt / 2.0
    a = (2.0 - (w0*dt)**2) / den
    b = -(1.0 - gamma*dt/2.0) / den
    c = DELTA_EPS * w0*w0 * dt*dt / den
    # State [E^n, H^(n-1/2), P^n, P^(n-1)]. D^n=eps_inf*E^n+P^n.
    M = np.zeros((4,4), dtype=complex)
    M[1,0], M[1,1] = -dt*g, 1.0
    M[2,0], M[2,2], M[2,3] = c, a, b
    M[3,2] = 1.0
    M[0,0] = (EPS_INF - dt*dt*gt*g - c) / EPS_INF
    M[0,1] = dt*gt / EPS_INF
    M[0,2] = (1.0-a) / EPS_INF
    M[0,3] = -b / EPS_INF
    return np.linalg.eigvals(M)

def main():
    rows=[]
    for n,dx in CASES:
        dt=S*dx
        for gamma in GAMMAS:
            eig=amplification_eigenvalues(n,dx,gamma)
            rows.append({"N":n,"dx":dx,"dt":dt,"courant":S,"mode":MODE,
                "gamma":gamma,"max_eigenvalue_modulus":float(np.max(np.abs(eig))),
                "eigenvalues": ";".join(f"{z.real:.12g}{z.imag:+.12g}j" for z in eig),
                "periodic_single_mode_linear_stability_check":"bounded" if np.max(np.abs(eig)) <= 1.0+1e-10 else "growth"})
    with open("omega_light_007_amplification.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    for r in rows: print(r)
if __name__=="__main__": main()
