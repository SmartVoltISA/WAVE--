#!/usr/bin/env python3
"""Ω-LIGHT-019: open-boundary sponge + heterogeneous Lorentz energy/flux audit.

Implicit-midpoint 1-D Maxwell-Lorentz reference with PEC outer termination and
graded conductivity sponge layers. The sponge is an approximate open boundary;
energy leaving the physical region is accounted as conductivity loss, while
remaining PEC return is measured by directional probe flux.
"""
import csv
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

L = 256.0
N = 256
T_END = 320.0
F0 = 0.04
SIGMA_PULSE = 9.0
GAMMA = 2.0 * np.pi * 0.025
SIGMA_MAX = 0.12
DT_VALUES = (0.1, 0.05)
CONFIGS = (
    ("lorentz_sponge_30", True, True, 30.0, GAMMA),
    ("lorentz_sponge_50", True, True, 50.0, GAMMA),
    ("lorentz_hard_pec", True, False, 0.0, GAMMA),
    ("vacuum_sponge_30", False, True, 30.0, 0.0),
    ("vacuum_sponge_50", False, True, 50.0, 0.0),
    ("vacuum_hard_pec", False, False, 0.0, 0.0),
    ("lorentz_lossless_sponge_30", True, True, 30.0, 0.0),
)

def build_system(material, absorber, layer, gamma):
    dx = L / N
    m = N - 1
    rows, cols, vals = [], [], []
    for i in range(N):
        if i > 0:
            rows.append(i); cols.append(i-1); vals.append(-1.0/dx)
        if i < m:
            rows.append(i); cols.append(i); vals.append(1.0/dx)
    D = sp.csr_matrix((vals, (rows, cols)), shape=(N, m))
    xE = np.arange(1, N) * dx
    xH = (np.arange(N) + 0.5) * dx
    eps = np.ones(m)
    active = np.where((xE >= 0.35*L) & (xE <= 0.65*L))[0] if material else np.array([], dtype=int)
    eps[active] = 1.5
    k = len(active)
    sigmaE = np.zeros(m)
    sigmaH = np.zeros(N)
    if absorber:
        dE = np.minimum(xE, L-xE)
        dH = np.minimum(xH, L-xH)
        sigmaE = np.where(dE < layer, SIGMA_MAX*((layer-dE)/layer)**3, 0.0)
        sigmaH = np.where(dH < layer, SIGMA_MAX*((layer-dH)/layer)**3, 0.0)
    w0 = 2*np.pi*0.12
    A = sp.bmat([
        [sp.diags(-sigmaE/eps), sp.diags(1.0/eps)@D.T,
         sp.csr_matrix((m,k)), sp.csr_matrix((-np.ones(k)/eps[active], (active,np.arange(k))), shape=(m,k))],
        [-D, sp.diags(-sigmaH), sp.csr_matrix((N,k)), sp.csr_matrix((N,k))],
        [sp.csr_matrix((k,m)), sp.csr_matrix((k,N)), sp.csr_matrix((k,k)), sp.eye(k,format="csr")],
        [sp.csr_matrix((k,m)) if k == 0 else sp.csr_matrix((2.5*w0*w0*np.ones(k),(np.arange(k),active)),shape=(k,m)),
         sp.csr_matrix((k,N)), -w0*w0*sp.eye(k,format="csr"), -gamma*sp.eye(k,format="csr")]
    ], format="csc")
    q = np.r_[eps, np.ones(N), np.full(k,1/2.5), np.full(k,1/(2.5*w0*w0))]
    Q = sp.diags(q, format="csc")
    return A, Q, xE, xH, eps, sigmaE, sigmaH, active

def run_case(label, material, absorber, layer, gamma, dt):
    A,Q,xE,xH,eps,sigmaE,sigmaH,active = build_system(material,absorber,layer,gamma)
    I = sp.eye(A.shape[0],format="csc")
    solve = spla.factorized(I-0.5*dt*A)
    right = I+0.5*dt*A
    m=N-1; k=len(active); dx=L/N; w0=2*np.pi*0.12
    x0=50.0
    E=0.01*np.exp(-((xE-x0)/SIGMA_PULSE)**2)*np.cos(2*np.pi*F0*(xE-x0))
    H=0.01*np.exp(-((xH-x0)/SIGMA_PULSE)**2)*np.cos(2*np.pi*F0*(xH-x0))
    state=np.r_[E,H,np.zeros(k),np.zeros(k)]
    def energy(y):
        return 0.5*dx*float(y@(Q@y))
    U0=energy(state)
    probe=int(np.argmin(np.abs(xE-195.0)))
    incident=reflected=lorentz_loss=conductivity_loss=max_step=0.0
    steps=round(T_END/dt)
    for n in range(steps):
        nxt=solve(right@state)
        mid=0.5*(state+nxt)
        Em=mid[:m]
        Hm=mid[m:m+N]
        Vm=mid[m+N+k:]
        hprobe=0.5*(Hm[probe]+Hm[probe+1])
        flux=Em[probe]*hprobe
        tm=(n+0.5)*dt
        if 130.0 <= tm <= 210.0 and flux > 0:
            incident += flux*dt
        if 210.0 < tm <= T_END and flux < 0:
            reflected += (-flux)*dt
        ll=dt*dx*gamma*np.sum(Vm*Vm/(2.5*w0*w0))
        cl=dt*dx*(np.sum(sigmaE*Em*Em)+np.sum(sigmaH*Hm*Hm))
        max_step=max(max_step,abs(energy(nxt)-energy(state)+ll+cl))
        lorentz_loss += ll
        conductivity_loss += cl
        state=nxt
    Uf=energy(state)
    residual=Uf+lorentz_loss+conductivity_loss-U0
    return {
        "case":label,"dt":dt,"N":N,"dx":dx,"steps":steps,
        "material":material,"absorber":absorber,"absorber_layer":layer,"gamma":gamma,
        "probe_x":float(xE[probe]),"incident_directional_flux":incident,
        "reflected_directional_flux":reflected,
        "reflected_to_incident_flux_ratio":reflected/max(incident,1e-30),
        "initial_energy":U0,"final_energy":Uf,
        "lorentz_dissipation":lorentz_loss,"sponge_dissipation":conductivity_loss,
        "relative_energy_balance_residual":residual/max(U0,1e-30),
        "max_one_step_energy_residual":max_step,
    }

def main():
    rows=[]
    for dt in DT_VALUES:
        for spec in CONFIGS:
            rows.append(run_case(*spec,dt))
    with open("omega_light_019_open_boundary_audit.csv","w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    for row in rows:
        print(row)

if __name__=="__main__":
    main()
