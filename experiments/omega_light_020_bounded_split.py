#!/usr/bin/env python3
"""Ω-LIGHT-020: bounded local Maxwell-Lorentz split with an electric sponge."""
import csv
import numpy as np
import scipy.linalg as la

N=256
DX=1.0
W0=2*np.pi*0.12
T_END=300.0
DTS=(0.1,0.05)
THICKNESSES=(0,30,50)
KINDS=("vacuum","lorentz")
x=np.arange(1,N+1)*DX
xh=np.arange(N+1)*DX
B=np.zeros((N+1,N))
B[0,0]=1/DX
for i in range(1,N):
    B[i,i]=1/DX
    B[i,i-1]=-1/DX
B[N,N-1]=-1/DX

def material(kind):
    eps=np.ones(N); de=np.zeros(N); gamma=np.zeros(N)
    if kind=="lorentz":
        m=(x>=100)&(x<=160)
        eps[m]=1.5; de[m]=2.5; gamma[m]=2*np.pi*0.025
    return eps,de,gamma

def sponge(thickness):
    sigma=np.zeros(N)
    if thickness:
        m=x>(256-thickness)
        sigma[m]=0.12*((x[m]-(256-thickness))/thickness)**3
    return sigma

def lorentz_matrix(eps,de,gamma):
    return np.array([[0.,0.,-1/eps],[0.,0.,1.],
                     [de*W0*W0,-W0*W0,-gamma]])

def run(kind,thickness,dt):
    eps,de,gamma=material(kind)
    sigma=sponge(thickness)
    E=np.exp(-0.5*((x-65)/9.)**2)*np.cos(2*np.pi*0.04*(x-65))
    H=np.exp(-0.5*((xh-65)/9.)**2)*np.cos(2*np.pi*0.04*(xh-65))
    P=np.zeros(N); V=np.zeros(N)
    nodes=np.where(de>0)[0]
    if len(nodes):
        M=lorentz_matrix(eps[nodes[0]],de[nodes[0]],gamma[nodes[0]])
        L=la.expm(dt*M)
        qn,qw=np.polynomial.legendre.leggauss(8)
        qops=[la.expm(dt*0.5*(q+1)*M) for q in qn]
    h=dt/2
    def energy():
        bh=B.T@H
        u=0.5*(np.sum(eps*E*E)+np.sum(H*H)-h*h/4*np.sum(bh*bh/eps))
        if len(nodes):
            u+=0.5*(np.sum(P[nodes]**2/de[nodes])+
                    np.sum(V[nodes]**2/(de[nodes]*W0*W0)))
        return float(u)
    def maxwell():
        nonlocal E,H
        E += (h/2)*(B.T@H)/eps
        H -= h*(B@E)
        E += (h/2)*(B.T@H)/eps

    u0=energy(); sponge_loss=0.; lorentz_loss=0.
    probe_flux=[]; probe_times=[]
    damp=np.exp(-sigma*dt/2)
    for n in range(round(T_END/dt)):
        ub=energy(); E*=damp; sponge_loss+=ub-energy()
        maxwell()
        if len(nodes):
            Y0=np.column_stack((E[nodes],P[nodes],V[nodes]))
            for weight,op in zip(qw,qops):
                vq=Y0@op[2,:]
                lorentz_loss += dt*0.5*weight*np.sum(
                    gamma[nodes]*vq*vq/(de[nodes]*W0*W0))
            Y=Y0@L.T
            E[nodes],P[nodes],V[nodes]=Y[:,0],Y[:,1],Y[:,2]
        maxwell()
        ub=energy(); E*=damp; sponge_loss+=ub-energy()
        ip=179
        probe_flux.append(float(E[ip]*0.5*(H[ip]+H[ip+1])))
        probe_times.append((n+1)*dt)
    uf=energy()
    tt=np.asarray(probe_times); ff=np.asarray(probe_flux)
    incident=float(np.trapezoid(np.maximum(ff,0)*((tt>=90)&(tt<=180)),tt))
    reflected=float(-np.trapezoid(np.minimum(ff,0)*((tt>=180)&(tt<=300)),tt))
    return {
        "kind":kind,"sponge_thickness_cells":thickness,"dt":dt,
        "initial_modified_energy":u0,"final_modified_energy":uf,
        "sponge_dissipation":sponge_loss,"lorentz_dissipation":lorentz_loss,
        "relative_energy_balance_residual":(uf+sponge_loss+lorentz_loss-u0)/u0,
        "incident_probe_flux":incident,"returned_probe_flux":reflected,
        "returned_to_incident_flux_ratio":reflected/incident if incident else float("nan")
    }

def main():
    rows=[run(k,t,dt) for k in KINDS for t in THICKNESSES for dt in DTS]
    with open("omega_light_020_bounded_split.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    for row in rows: print(row)

if __name__=="__main__":
    main()
