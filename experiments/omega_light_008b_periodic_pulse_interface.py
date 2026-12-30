#!/usr/bin/env python3
"""Ω-LIGHT-008B: periodic pulse/interface scattering and energy audit.

The domain is periodic and contains two interfaces. The run is stopped before
the pulse can return from the remote periodic interface to the observation
probes. The lossless pulse flux split is a finite-window diagnostic. The
strongly damped case is used for global energy/dissipation accounting only:
attenuation before the probes makes its local R/T ratios unsuitable as
interface coefficients.
"""
import csv, math
import numpy as np
import scipy.linalg as la

N, DX, DT, T_END = 256, 1.0, 0.125, 350.0
INTERFACE, X0, X_LEFT, X_RIGHT, WIDTH = 96.0, 45.0, 65.0, 112.0, 7.0
F_CARRIER, F_RESONANCE = 0.07, 0.12
GAMMAS = (0.0, 2.0*math.pi*0.025)

def run(gamma):
    x=np.arange(N)*DX
    eps=np.where(x<INTERFACE,1.5,2.0)
    de=np.where(x<INTERFACE,2.5,1.2)
    w0,wc=2*math.pi*F_RESONANCE,2*math.pi*F_CARRIER
    epsL=1.5+2.5*w0*w0/(w0*w0-wc*wc-1j*gamma*wc)
    nL=np.sqrt(epsL)
    G=np.zeros((N,N))
    for i in range(N):
        G[i,i]=-1/DX
        G[i,(i+1)%N]=1/DX
    A=np.block([[np.zeros((N,N)),G.T/eps[:,None]],
                [-G,np.zeros((N,N))]])
    maxwell_half=la.expm(A*DT/2)
    material={}
    for ei,di in ((1.5,2.5),(2.0,1.2)):
        B=np.array([[0,0,-1/ei],[0,0,1],
                    [di*w0*w0,-w0*w0,-gamma]],dtype=float)
        material[(ei,di)]=la.expm(B*DT)
    envelope=np.exp(-0.5*((x-X0)/WIDTH)**2)
    phase=np.exp(1j*(wc*nL.real)*(x-X0))
    E=0.01*np.real(envelope*phase)
    chi=2.5*w0*w0/(w0*w0-wc*wc-1j*gamma*wc)
    P=0.01*np.real(envelope*phase*chi)
    V=0.01*np.real(envelope*phase*(-1j*wc*chi))
    xe=x+0.5*DX
    H=0.01*np.real(np.exp(-0.5*((xe-X0)/WIDTH)**2)*
                    np.exp(1j*(wc*nL.real)*(xe-X0))*nL)
    il,ir=round(X_LEFT/DX),round(X_RIGHT/DX)
    steps=round(T_END/DT)
    trace=np.zeros((steps,5))
    Uhist=np.zeros(steps); Lhist=np.zeros(steps)
    loss=0.0
    masks=(x<INTERFACE,x>=INTERFACE)
    props=((1.5,2.5),(2.0,1.2))
    def energy():
        return 0.5*DX*float(np.sum(eps*E*E+H*H+P*P/de+V*V/(de*w0*w0)))
    u0=energy()
    for k in range(steps):
        y=maxwell_half@np.r_[E,H]
        E[:],H[:]=y[:N],y[N:]
        for prop,mask in zip(props,masks):
            ei,di=prop
            old=0.5*DX*float(np.sum(eps[mask]*E[mask]**2+
                P[mask]**2/di+V[mask]**2/(di*w0*w0)))
            loc=np.vstack((E[mask],P[mask],V[mask]))
            nxt=material[prop]@loc
            E[mask],P[mask],V[mask]=nxt[0],nxt[1],nxt[2]
            new=0.5*DX*float(np.sum(eps[mask]*E[mask]**2+
                P[mask]**2/di+V[mask]**2/(di*w0*w0)))
            loss+=old-new
        y=maxwell_half@np.r_[E,H]
        E[:],H[:]=y[:N],y[N:]
        trace[k]=(DT*(k+1),E[il],0.5*(H[il-1]+H[il]),
                  E[ir],0.5*(H[ir-1]+H[ir]))
        Uhist[k]=energy()
        Lhist[k]=loss
    # Finite-window directional flux diagnostic. H is interpolated to E nodes,
    # so the impedance includes cos(k*dx/2) for this centered interpolation.
    eR=2.0+1.2*w0*w0/(w0*w0-wc*wc-1j*gamma*wc)
    nR=np.sqrt(eR)
    kL=2/DX*np.arcsin(np.clip(wc*nL.real*DX/2,-0.999,0.999))
    kR=2/DX*np.arcsin(np.clip(wc*nR.real*DX/2,-0.999,0.999))
    zL=float(np.real(1/(nL*np.cos(kL*DX/2))))
    zR=float(np.real(1/(nR*np.cos(kR*DX/2))))
    t=trace[:,0]; el,hl,er,hr=trace[:,1],trace[:,2],trace[:,3],trace[:,4]
    fw=0.5*(el+zL*hl); bw=0.5*(el-zL*hl); tf=0.5*(er+zR*hr)
    def integ(a,b,y,z):
        m=(t>=a)&(t<=b)
        return float(np.trapezoid(y[m]**2,t[m])/z)
    inc=integ(0,150,fw,zL)
    ref=integ(130,330,bw,zL)
    trans=integ(120,330,tf,zR)
    uf=energy()
    row=dict(gamma=gamma,N=N,dx=DX,dt=DT,T=T_END,steps=steps,
        U_initial=u0,U_final=uf,damping_loss=loss,
        global_balance_residual=uf+loss-u0,
        relative_global_balance_residual=(uf+loss-u0)/u0,
        dissipated_fraction=loss/u0,
        incident_probe_flux=inc,reflected_probe_flux=ref,
        transmitted_probe_flux=trans,
        probe_R_diagnostic=ref/inc if inc else "",
        probe_T_diagnostic=trans/inc if inc else "",
        probe_R_plus_T_diagnostic=(ref+trans)/inc if inc else "",
        probe_flux_status=("finite-window diagnostic only; lossless run"
            if gamma==0 else "NOT AN INTERFACE R/T: strong pre-probe absorption"))
    return row,trace,Uhist,Lhist

def main():
    rows=[]
    with open("omega_light_008b_probe_traces.csv","w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f)
        writer.writerow(["gamma","time","E_left","H_left_centered","E_right","H_right_centered"])
        for gamma in GAMMAS:
            row,tr,uh,lh=run(gamma); rows.append(row)
            for item in tr: writer.writerow([gamma,*item])
    with open("omega_light_008b_summary.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    for row in rows: print(row)
if __name__=="__main__": main()
