#!/usr/bin/env python3
"""Ω-LIGHT-003: frequency-domain Lorentz dielectric slab baseline.
Analytic transfer-matrix sweep; NOT a time-domain FDTD/ADE run.
Normalized units c=epsilon0=mu0=1; vacuum outside the slab.
"""
import csv
import numpy as np

FREQUENCIES = np.linspace(0.025, 0.22, 80)
THICKNESSES = (5.0, 10.0, 20.0)
EPS_INF, DELTA_EPS = 1.5, 2.5
RESONANCE_FREQUENCY, DAMPING_FREQUENCY = 0.12, 0.025

def lorentz_epsilon(f, gamma=DAMPING_FREQUENCY):
    w, w0, g = 2*np.pi*f, 2*np.pi*RESONANCE_FREQUENCY, 2*np.pi*gamma
    return EPS_INF + DELTA_EPS*w0**2/(w0**2-w**2-1j*g*w)

def slab_coefficients(f, thickness, epsilon):
    n = np.sqrt(complex(epsilon))
    if n.imag < 0: n = -n
    if n.real < 0: n = -n
    r01, t01 = (1-n)/(1+n), 2/(1+n)
    r12, t12 = (n-1)/(n+1), 2*n/(n+1)
    phase = np.exp(1j*2*np.pi*f*n*thickness)
    den = 1+r01*r12*phase**2
    r, t = (r01+r12*phase**2)/den, t01*t12*phase/den
    R, T = abs(r)**2, abs(t)**2
    return n, R, T, 1-R-T

def main():
    rows=[]
    for d in THICKNESSES:
        for f in FREQUENCIES:
            eps=lorentz_epsilon(f); n,R,T,A=slab_coefficients(f,d,eps)
            rows.append(dict(thickness=d,frequency=f,epsilon_real=eps.real,
                epsilon_imag=eps.imag,n_real=n.real,n_imag=n.imag,
                R=R,T=T,A=A,closure=R+T+A))
    with open("omega_light_003_spectral_raw.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    summary=[]
    for d in THICKNESSES:
        s=[x for x in rows if x["thickness"]==d]
        summary.append(dict(thickness=d,R_min=min(x["R"] for x in s),
          R_max=max(x["R"] for x in s),T_min=min(x["T"] for x in s),
          T_max=max(x["T"] for x in s),A_min=min(x["A"] for x in s),
          A_max=max(x["A"] for x in s),
          max_abs_closure_error=max(abs(x["closure"]-1) for x in s)))
    with open("omega_light_003_summary.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(summary[0])); w.writeheader(); w.writerows(summary)
    lossless=[]
    for f0 in FREQUENCIES:
        _,_,_,a=slab_coefficients(f0,10,lorentz_epsilon(f0,gamma=0))
        lossless.append(abs(a))
    print("rows",len(rows)); print("summary",summary)
    print("lossless_control_max_abs_A",max(lossless))
if __name__=="__main__": main()
