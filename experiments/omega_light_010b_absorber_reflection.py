#!/usr/bin/env python3
"""Ω-LIGHT-010B: vacuum-only reflection diagnostic for the CN absorber.

The probe is outside the conductivity layer. Directional flux is E*H with
H interpolated to the electric probe. Incident and reflected time windows are
fixed at [40,75] and (75,180], respectively. This is an absorber-only vacuum
diagnostic, not a dispersive-interface reflection measurement.
"""
import csv
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

L=128.0
SIGMA_MAX=0.12
TOTAL_TIME=200.0


def run_case(N,dt,layer,absorber):
    dx=L/N; m=N-1
    rows=[];cols=[];vals=[]
    for i in range(N):
        if i>0:
            rows.append(i);cols.append(i-1);vals.append(-1.0/dx)
        if i<m:
            rows.append(i);cols.append(i);vals.append(1.0/dx)
    D=sp.csr_matrix((vals,(rows,cols)),shape=(N,m))
    xE=np.arange(1,N)*dx
    sigmaE=np.zeros(m);sigmaH=np.zeros(N)
    if absorber:
        de=np.minimum(xE,L-xE)
        xH=(np.arange(N)+0.5)*dx
        dh=np.minimum(xH,L-xH)
        sigmaE=np.where(de<layer,SIGMA_MAX*((layer-de)/layer)**3,0.0)
        sigmaH=np.where(dh<layer,SIGMA_MAX*((layer-dh)/layer)**3,0.0)
    A=sp.bmat([
        [sp.diags(-sigmaE),D.T],
        [-D,sp.diags(-sigmaH)]
    ],format="csc")
    I=sp.eye(A.shape[0],format="csc")
    solve=spla.factorized(I-0.5*dt*A)
    right=I+0.5*dt*A
    E=0.01*np.exp(-((xE-0.2*L)/5.0)**2)
    H=np.zeros(N)
    state=np.r_[E,H]
    probe=int(np.argmin(np.abs(xE-0.65*L)))
    incident=reflected=0.0
    for n in range(round(TOTAL_TIME/dt)):
        state=solve(right@state)
        Ep=state[:m]
        Hp=state[m:]
        hprobe=0.5*(Hp[probe]+Hp[probe+1])
        flux=Ep[probe]*hprobe
        t=(n+1)*dt
        if 40.0<=t<=75.0 and flux>0:
            incident+=flux*dt
        if 75.0<t<=180.0 and flux<0:
            reflected+=(-flux)*dt
    return dict(N=N,dx=dx,dt=dt,steps=round(TOTAL_TIME/dt),
        absorber=absorber,layer_physical=layer,probe_x=float(xE[probe]),
        incident_flux=incident,reflected_flux=reflected,
        reflection_ratio=reflected/max(incident,1e-30))


def main():
    rows=[]
    for N in (128,256,512):
        dx=L/N
        for factor in (0.25,0.125):
            dt=factor*dx
            rows.append(run_case(N,dt,20.0,False))
            rows.append(run_case(N,dt,20.0,True))
            rows.append(run_case(N,dt,40.0,True))
    with open("omega_light_010b_absorber_reflection.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)
    for row in rows: print(row)

if __name__=="__main__":
    main()
