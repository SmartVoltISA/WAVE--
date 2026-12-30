#!/usr/bin/env python3
"""Ω-LIGHT-010: coupled implicit-midpoint Maxwell–Lorentz plus CN conductivity.

PEC electric boundary values are fixed to zero. Conductivity layers are inside
the domain. The discrete Q-energy and dissipation identity are audited directly.
This is a 1-D reference solver, not a CPML or explicit leapfrog ADE solver.
"""
import csv
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

L = 128.0
EPS_MAT = 1.5
DELTA_EPS = 2.5
F0 = 0.12
GAMMA_DAMPED = 2.0*np.pi*0.025
SIGMA_MAX = 0.12
TOTAL_TIME = 150.0


def build_system(N, gamma, absorber, material, layer_physical=20.0):
    dx = L/N
    m = N-1
    rows, cols, vals = [], [], []
    # D maps interior E nodes to N magnetic edges; E=0 at both PEC ends.
    for i in range(N):
        if i > 0:
            rows.append(i); cols.append(i-1); vals.append(-1.0/dx)
        if i < m:
            rows.append(i); cols.append(i); vals.append(1.0/dx)
    D = sp.csr_matrix((vals, (rows, cols)), shape=(N, m))
    xE = np.arange(1, N)*dx
    xH = (np.arange(N)+0.5)*dx
    eps = np.ones(m)
    active = np.where((xE >= 0.35*L) & (xE <= 0.65*L))[0] if material else np.array([], dtype=int)
    eps[active] = EPS_MAT
    k = len(active)
    sigmaE = np.zeros(m)
    sigmaH = np.zeros(N)
    if absorber:
        de = np.minimum(xE, L-xE)
        dh = np.minimum(xH, L-xH)
        sigmaE = np.where(de < layer_physical,
                          SIGMA_MAX*((layer_physical-de)/layer_physical)**3, 0.0)
        sigmaH = np.where(dh < layer_physical,
                          SIGMA_MAX*((layer_physical-dh)/layer_physical)**3, 0.0)
    w0 = 2*np.pi*F0
    Aee = sp.diags(-sigmaE/eps)
    Aeh = sp.diags(1.0/eps) @ D.T
    Aev = sp.csr_matrix((-np.ones(k)/eps[active], (active, np.arange(k))), shape=(m, k))
    Ahe = -D
    Ahh = sp.diags(-sigmaH)
    App = sp.csr_matrix((k, k))
    Apv = sp.eye(k, format="csr")
    Ave = sp.csr_matrix((DELTA_EPS*w0*w0*np.ones(k), (np.arange(k), active)), shape=(k, m))
    Avp = -w0*w0*sp.eye(k, format="csr")
    Avv = -gamma*sp.eye(k, format="csr")
    A = sp.bmat([
        [Aee, Aeh, sp.csr_matrix((m,k)), Aev],
        [Ahe, Ahh, sp.csr_matrix((N,k)), sp.csr_matrix((N,k))],
        [sp.csr_matrix((k,m)), sp.csr_matrix((k,N)), App, Apv],
        [Ave, sp.csr_matrix((k,N)), Avp, Avv]
    ], format="csc")
    q = np.r_[eps, np.ones(N), np.full(k, 1.0/DELTA_EPS),
              np.full(k, 1.0/(DELTA_EPS*w0*w0))]
    Q = sp.diags(q, format="csc")
    r = np.r_[sigmaE, sigmaH, np.zeros(k),
              np.full(k, gamma/(DELTA_EPS*w0*w0))]
    R = sp.diags(r, format="csc")
    return A, Q, R, xE, eps, sigmaE, sigmaH, active


def run_case(N, dt, control, material, absorber, gamma, zero=False, layer=20.0):
    A,Q,R,xE,eps,sigmaE,sigmaH,active = build_system(
        N,gamma,absorber,material,layer)
    dim=A.shape[0]
    I=sp.eye(dim,format="csc")
    solve=spla.factorized(I-0.5*dt*A)
    right=I+0.5*dt*A
    m=N-1; k=len(active)
    E=np.zeros(m); H=np.zeros(N); P=np.zeros(k); V=np.zeros(k)
    if not zero:
        E=0.01*np.exp(-((xE-0.2*L)/5.0)**2)
    state=np.r_[E,H,P,V]
    dx=L/N
    def energy(y):
        return 0.5*dx*float(y@(Q@y))
    U0=energy(state)
    lorentz_loss=conductivity_loss=0.0
    max_step_residual=0.0
    for _ in range(round(TOTAL_TIME/dt)):
        nxt=solve(right@state)
        mid=0.5*(state+nxt)
        Emid=mid[:m]
        Hmid=mid[m:m+N]
        Vmid=mid[m+N+k:]
        lL=dt*dx*gamma*np.sum(Vmid**2/(DELTA_EPS*(2*np.pi*F0)**2))
        lC=dt*dx*(np.sum(sigmaE*Emid**2)+np.sum(sigmaH*Hmid**2))
        step=energy(nxt)-energy(state)+lL+lC
        max_step_residual=max(max_step_residual,abs(step))
        lorentz_loss+=lL
        conductivity_loss+=lC
        state=nxt
    final=energy(state)
    residual=final+lorentz_loss+conductivity_loss-U0
    qmin=float(np.min(Q.diagonal()))
    defect=Q@A+A.T@Q+2*R
    op_defect=float(np.max(np.abs(defect.data))) if defect.nnz else 0.0
    return dict(control=control,N=N,dx=dx,dt=dt,steps=round(TOTAL_TIME/dt),
        gamma=gamma,absorber=absorber,material=material,layer_physical=layer,
        U_initial=U0,U_final=final,lorentz_loss=lorentz_loss,
        conductivity_loss=conductivity_loss,source_work=0.0,
        global_residual=residual,relative_residual=residual/max(U0,1e-30),
        max_step_residual=max_step_residual,min_energy_weight=qmin,
        operator_identity_max_abs=op_defect)


def run_source_control(N=256,dt=0.125):
    gamma=GAMMA_DAMPED
    A,Q,R,xE,eps,sigmaE,sigmaH,active=build_system(N,gamma,True,True,20.0)
    dx=L/N; m=N-1; k=len(active)
    I=sp.eye(A.shape[0],format="csc")
    solve=spla.factorized(I-0.5*dt*A); right=I+0.5*dt*A
    src_idx=int(np.argmin(np.abs(xE-0.2*L)))
    shape=np.zeros(m); shape[src_idx]=1.0
    state=np.zeros(A.shape[0])
    def energy(y): return 0.5*dx*float(y@(Q@y))
    work=lorentz_loss=conductivity_loss=0.0
    for n in range(round(TOTAL_TIME/dt)):
        tm=(n+0.5)*dt
        amp=0.0002*np.exp(-0.5*((tm-15.0)/4.0)**2)*np.sin(2*np.pi*F0*(tm-15.0))
        J=amp*shape
        force=np.r_[J/eps,np.zeros(N+2*k)]
        nxt=solve(right@state+dt*force)
        mid=0.5*(state+nxt)
        Emid=mid[:m]; Hmid=mid[m:m+N]; Vmid=mid[m+N+k:]
        work+=dt*dx*np.sum(J*Emid)
        lorentz_loss+=dt*dx*gamma*np.sum(Vmid**2/(DELTA_EPS*(2*np.pi*F0)**2))
        conductivity_loss+=dt*dx*(np.sum(sigmaE*Emid**2)+np.sum(sigmaH*Hmid**2))
        state=nxt
    residual=energy(state)+lorentz_loss+conductivity_loss-work
    return dict(control="source_work_combined",N=N,dx=dx,dt=dt,
        steps=round(TOTAL_TIME/dt),source_work=work,
        lorentz_loss=lorentz_loss,conductivity_loss=conductivity_loss,
        U_final=energy(state),global_residual=residual,
        relative_residual=residual/max(abs(work),1e-30))


def main():
    rows=[]
    gamma=GAMMA_DAMPED
    for N in (128,256,512):
        dx=L/N
        for factor in (0.25,0.125):
            dt=factor*dx
            specs=[
                ("vacuum_no_absorber",False,False,0.0,False,20.0),
                ("vacuum_absorber",False,True,0.0,False,20.0),
                ("lorentz_no_absorber_damped",True,False,gamma,False,20.0),
                ("lorentz_absorber_damped",True,True,gamma,False,20.0),
                ("lorentz_no_absorber_lossless",True,False,0.0,False,20.0),
                ("zero_field_combined",True,True,gamma,True,20.0),
                ("lorentz_absorber_thick_layer",True,True,gamma,False,40.0),
            ]
            for label,mat,absorb,g,zero,layer in specs:
                rows.append(run_case(N,dt,label,mat,absorb,g,zero,layer))
    rows.append(run_source_control())
    with open("omega_light_010_coupled_energy_audit.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    for row in rows: print(row)

if __name__=="__main__":
    main()
