#!/usr/bin/env python3
"""Ω-LIGHT-007B: all-Fourier-mode amplification audit of explicit Lorentz Yee/ADE."""
import csv, math
import numpy as np
EPS_INF, DELTA_EPS, F0, S = 1.5, 2.5, 0.12, 0.25
CASES=((32,2.0),(64,1.0),(128,0.5))
GAMMAS=(0.0,2.0*math.pi*0.025)

def amplification_matrix(n,dx,mode,gamma):
    dt=S*dx; w0=2*math.pi*F0; q=2*math.pi*mode/n
    g=(np.exp(1j*q)-1)/dx; gt=(np.exp(-1j*q)-1)/dx
    den=1+gamma*dt/2
    a=(2-(w0*dt)**2)/den
    b=-(1-gamma*dt/2)/den
    c=DELTA_EPS*w0*w0*dt*dt/den
    M=np.zeros((4,4),dtype=complex)
    # State [E^n,H^(n-1/2),P^n,P^(n-1)], D^n=eps_inf E^n+P^n.
    M[1,0],M[1,1]=-dt*g,1
    M[2,0],M[2,2],M[2,3]=c,a,b
    M[3,2]=1
    M[0,0]=(EPS_INF-dt*dt*gt*g-c)/EPS_INF
    M[0,1]=dt*gt/EPS_INF
    M[0,2]=(1-a)/EPS_INF
    M[0,3]=-b/EPS_INF
    return M

def main():
    rows=[]
    for n,dx in CASES:
        for gamma in GAMMAS:
            modes=[]
            for mode in range(n//2+1):
                eig=np.linalg.eigvals(amplification_matrix(n,dx,mode,gamma))
                rho=float(np.max(np.abs(eig)))
                modes.append((mode,rho))
                rows.append(dict(N=n,dx=dx,dt=S*dx,courant=S,gamma=gamma,
                    fourier_mode=mode,max_eigenvalue_modulus=rho,
                    classification="no_amplification_above_roundoff" if rho<=1+1e-10 else "growing_mode"))
            print({"N":n,"dx":dx,"gamma":gamma,"modes_tested":len(modes),
                "max_spectral_radius":max(v for _,v in modes),
                "mode_at_max":max(modes,key=lambda z:z[1])[0],
                "min_spectral_radius":min(v for _,v in modes)})
    with open("omega_light_007b_all_modes.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
if __name__=="__main__": main()
