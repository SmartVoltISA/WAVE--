#!/usr/bin/env python3
"""Ω-LIGHT-013: local spatial Maxwell split + exact local Lorentz flow."""
import csv
import numpy as np
import scipy.linalg as la
N=64; DX=1.0; EPS=1.5; DE=2.5; F0=0.12; W0=2*np.pi*F0
GAMMAS=(0.0,2*np.pi*0.025); DTS=(0.1,0.05,0.025); T_END=100.0
x=np.arange(N)*DX
E0=0.01*np.sin(2*np.pi*x/N)+0.003*np.sin(6*np.pi*x/N)
H0=0.002*np.cos(4*np.pi*x/N); P0=0.001*np.sin(2*np.pi*x/N)
V0=0.0003*np.cos(6*np.pi*x/N)
def forward(u): return (np.roll(u,-1)-u)/DX
def backward(u): return (u-np.roll(u,1))/DX
def energy_modified(E,H,P,V,h):
    return 0.5*DX*np.sum(EPS*E**2+P**2/DE+V**2/(DE*W0**2)+H**2-h**2*forward(H)**2/(4*EPS))
def maxwell_local(E,H,h):
    E=E-(h/2)*backward(H)/EPS
    H=H-h*forward(E)
    E=E-(h/2)*backward(H)/EPS
    return E,H
def material_matrix(gamma):
    return np.array([[0,0,-1/EPS],[0,0,1],[DE*W0*W0,-W0*W0,-gamma]],float)
def all_mode_amplification(dt,gamma):
    h=dt/2; L4=np.eye(4,dtype=complex)
    L4[np.ix_([0,2,3],[0,2,3])]=la.expm(dt*material_matrix(gamma))
    maximum=0.0; unstable=0
    for m in range(N//2+1):
        k=2*np.sin(np.pi*m/N)/DX
        A=np.eye(4,dtype=complex); A[0,1]=-1j*k*h/(2*EPS)
        B=np.eye(4,dtype=complex); B[1,0]=-1j*k*h
        M=A@B@A; eig=np.linalg.eigvals(M@L4@M)
        radius=float(np.max(np.abs(eig))); maximum=max(maximum,radius)
        if radius>1+1e-10: unstable+=1
    return maximum,unstable
def run(dt,gamma):
    h=dt/2; B=material_matrix(gamma); L=la.expm(dt*B)
    qnodes,qweights=np.polynomial.legendre.leggauss(8)
    qprops=[(0.5*dt*qw,la.expm(0.5*dt*(q+1)*B)) for q,qw in zip(qnodes,qweights)]
    E,H,P,V=[a.copy() for a in (E0,H0,P0,V0)]
    u0=energy_modified(E,H,P,V,h); loss=0.0; max_step=0.0
    for _ in range(round(T_END/dt)):
        ui=energy_modified(E,H,P,V,h); E,H=maxwell_local(E,H,h)
        Y0=np.vstack((E,P,V)); E,P,V=L@Y0; step_loss=0.0
        for weight,Q in qprops:
            Vq=(Q@Y0)[2]
            step_loss+=weight*DX*np.sum(gamma*Vq**2/(DE*W0**2))
        loss+=step_loss; E,H=maxwell_local(E,H,h)
        max_step=max(max_step,abs(energy_modified(E,H,P,V,h)-ui+step_loss))
    uf=energy_modified(E,H,P,V,h)
    return dict(gamma=gamma,dt=dt,initial_modified_energy=u0,final_modified_energy=uf,
        lorentz_damping_loss=loss,relative_global_balance_residual=(uf+loss-u0)/u0,
        max_absolute_one_step_balance_residual=max_step,damping_loss_fraction=loss/u0)
def main():
    rows=[run(dt,gamma) for gamma in GAMMAS for dt in DTS]; kmax=2/DX
    for r in rows:
        r["minimum_modified_magnetic_weight"]=1-(r["dt"]/2)**2*kmax**2/(4*EPS)
        r["positive_modified_energy"]=r["minimum_modified_magnetic_weight"]>0
        radius,unstable=all_mode_amplification(r["dt"],r["gamma"])
        r["unique_fourier_modes_tested"]=N//2+1
        r["all_mode_max_eigenvalue_modulus"]=radius
        r["all_mode_unstable_count"]=unstable
    with open("omega_light_013_local_split.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for r in rows: print(r)
if __name__=="__main__": main()
