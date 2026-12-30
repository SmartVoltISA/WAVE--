#!/usr/bin/env python3
"""Ω-LIGHT-008A: heterogeneous periodic Maxwell-Lorentz energy audit.

Two material regions with different epsilon_inf and Lorentz strength are
joined on a periodic Yee-staggered grid. Maxwell subflow is advanced by a
dense exact matrix exponential; each local material subflow by a 3x3 exact
matrix exponential. Symmetric Strang composition is used. This is a reference
energy test, not yet an open-boundary scattering solver.
"""
import csv, math
import numpy as np
import scipy.linalg as la

F0=0.12
CASES=((32,1.0),(64,0.5),(128,0.25))
DTS=(0.5,0.25)
GAMMAS=(0.0,2.0*math.pi*0.025)
T_END=20.0

def material_matrix(eps,de,w0,gamma):
    return np.array([[0.0,0.0,-1.0/eps],
                     [0.0,0.0,1.0],
                     [de*w0*w0,-w0*w0,-gamma]],dtype=float)

def run_case(n,dx,dt,gamma):
    w0=2.0*math.pi*F0
    eps=np.where(np.arange(n)<n//2,1.5,2.0)
    de=np.where(np.arange(n)<n//2,2.5,1.2)
    G=np.zeros((n,n))
    for i in range(n):
        G[i,i]=-1.0/dx
        G[i,(i+1)%n]=1.0/dx
    # A maps [E,H] to [eps^-1 G^T H, -G E] and is skew-adjoint
    # in the weighted field-energy inner product.
    A=np.block([[np.zeros((n,n)),G.T/eps[:,None]],
                [-G,np.zeros((n,n))]])
    maxwell_half=la.expm(A*(dt/2.0))
    x=np.arange(n)*dx; length=n*dx
    E=0.01*np.sin(2*np.pi*x/length)+0.003*np.sin(6*np.pi*x/length)
    H=0.002*np.cos(4*np.pi*(x+0.5*dx)/length)
    P=0.001*np.sin(2*np.pi*x/length)
    V=0.0003*np.cos(6*np.pi*x/length)
    masks=(np.arange(n)<n//2,np.arange(n)>=n//2)
    props=((1.5,2.5),(2.0,1.2))
    mats={}; quadrature_flows={}
    z,weights=np.polynomial.legendre.leggauss(12)
    for ei,di in props:
        B=material_matrix(ei,di,w0,gamma)
        mats[(ei,di)]=la.expm(B*dt)
        quadrature_flows[(ei,di)]=[(0.5*dt*(zz+1.0),ww,la.expm(B*(0.5*dt*(zz+1.0)))) for zz,ww in zip(z,weights)]
    def energy():
        return 0.5*dx*float(np.sum(eps*E*E+H*H+P*P/de+V*V/(de*w0*w0)))
    u0=energy(); loss=0.0; steps=round(T_END/dt)
    for _ in range(steps):
        y=maxwell_half@np.r_[E,H]
        E,H=y[:n],y[n:]
        for prop,mask in zip(props,masks):
            ei,di=prop
            local=np.vstack((E[mask],P[mask],V[mask]))
            next_local=mats[prop]@local
            if gamma:
                for _,weight,flow in quadrature_flows[prop]:
                    vmid=(flow@local)[2]
                    loss += 0.5*dt*weight*gamma*dx*float(np.sum(vmid*vmid))/(di*w0*w0)
            E[mask],P[mask],V[mask]=next_local[0],next_local[1],next_local[2]
        y=maxwell_half@np.r_[E,H]
        E,H=y[:n],y[n:]
    uf=energy()
    return dict(N=n,dx=dx,dt=dt,steps=steps,gamma=gamma,
        eps_left=1.5,de_left=2.5,eps_right=2.0,de_right=1.2,
        U_initial=u0,U_final=uf,damping_loss=loss,
        balance_residual=uf+loss-u0,relative_balance_residual=(uf+loss-u0)/u0)

def main():
    rows=[run_case(n,dx,dt,gamma) for n,dx in CASES for dt in DTS for gamma in GAMMAS]
    with open("omega_light_008a_heterogeneous_energy.csv","w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)
    for row in rows: print(row)

if __name__=="__main__": main()
