#!/usr/bin/env python3
"""Ω-LIGHT-007D: energy-preserving explicit split Maxwell-Lorentz reference.

This is not conventional leapfrog Yee/ADE. It uses exact Fourier propagation
for the periodic staggered Maxwell subflow and an exact local 3x3 Lorentz
material subflow, composed symmetrically (Strang splitting).
"""
import csv, math
import numpy as np

EPS_INF, DELTA_EPS, F0 = 1.5, 2.5, 0.12
N, DX, T_END = 64, 1.0, 100.0
DT_VALUES = (0.5, 0.25, 0.125)
GAMMAS = (0.0, 2.0 * math.pi * 0.025)

def maxwell_exact(E, H, tau, dx, eps):
    """Exact flow of periodic staggered Maxwell subsystem via Fourier modes."""
    n = len(E)
    q = 2.0 * math.pi * np.fft.fftfreq(n)
    g = (np.exp(1j*q) - 1.0) / dx
    ef, hf = np.fft.fft(E), np.fft.fft(H)
    omega = np.abs(g) / math.sqrt(eps)
    c, s = np.cos(omega*tau), np.ones_like(omega)
    nz = omega > 1e-14
    s[nz] = np.sin(omega[nz]*tau) / omega[nz]
    en = c*ef + s*np.conj(g)*hf/eps
    hn = c*hf - s*g*ef
    return np.fft.ifft(en).real, np.fft.ifft(hn).real

def material_matrix(eps, de, w0, gamma):
    # y=[E,P,V], with eps E_dot=-V, P_dot=V,
    # V_dot=de*w0^2 E-w0^2 P-gamma V.
    return np.array([[0.0, 0.0, -1.0/eps],
                     [0.0, 0.0, 1.0],
                     [de*w0*w0, -w0*w0, -gamma]], dtype=float)

def energy(E,H,P,V,dx,eps,de,w0):
    return 0.5*dx*float(np.sum(eps*E*E + H*H + P*P/de + V*V/(de*w0*w0)))

def run_case(dt, gamma):
    eps, de, w0 = EPS_INF, DELTA_EPS, 2.0*math.pi*F0
    x = np.arange(N)*DX
    length = N*DX
    E = 0.01*np.sin(2*np.pi*x/length) + 0.003*np.sin(6*np.pi*x/length)
    H = 0.002*np.cos(4*np.pi*(x+0.5*DX)/length)
    P = 0.001*np.sin(2*np.pi*x/length)
    V = 0.0003*np.cos(6*np.pi*x/length)
    A = material_matrix(eps,de,w0,gamma)
    vals, vec = np.linalg.eig(A)
    inv = np.linalg.inv(vec)
    exp_full = vec @ np.diag(np.exp(vals*dt)) @ inv
    z, weights = np.polynomial.legendre.leggauss(16)
    u0 = energy(E,H,P,V,DX,eps,de,w0)
    loss = 0.0
    steps = round(T_END/dt)
    for _ in range(steps):
        # A(dt/2): exact periodic Maxwell flow.
        E,H = maxwell_exact(E,H,dt/2,DX,eps)
        # B(dt): exact local Lorentz flow.
        y = np.vstack((E,P,V))
        yn = exp_full @ y
        if gamma:
            quad = 0.0
            for zz,ww in zip(z,weights):
                tau = 0.5*dt*(zz+1.0)
                ex = vec @ np.diag(np.exp(vals*tau)) @ inv
                vm = (ex @ y)[2].real
                quad += ww*float(np.sum(vm*vm))
            loss += 0.5*dt*gamma*DX*quad/(de*w0*w0)
        E,P,V = yn[0].real,yn[1].real,yn[2].real
        # A(dt/2): second exact Maxwell half-flow.
        E,H = maxwell_exact(E,H,dt/2,DX,eps)
    uf = energy(E,H,P,V,DX,eps,de,w0)
    return dict(N=N,dx=DX,dt=dt,steps=steps,gamma=gamma,U_initial=u0,
        U_final=uf,damping_loss=loss,balance_residual=uf+loss-u0,
        relative_balance_residual=(uf+loss-u0)/u0)

def main():
    rows = [run_case(dt,gamma) for dt in DT_VALUES for gamma in GAMMAS]
    with open("omega_light_007d_split_energy.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    for row in rows: print(row)

if __name__ == "__main__":
    main()
