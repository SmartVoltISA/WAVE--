#!/usr/bin/env python3
"""Ω-LIGHT-012: compare explicit candidate couplings against midpoint reference.

Candidates:
1) explicit midpoint / predictor-corrector RK2 for the semidiscrete ODE;
2) symmetric Strang split: exact spectral Maxwell subflow + exact local Lorentz flow;
3) centered Lorentz ADE leapfrog from Ω-LIGHT-004/007C.

The Strang candidate is globally explicit (no global implicit solve), but uses
FFT/spectral Maxwell propagation and local 3x3 matrix exponentials. It is not a
local explicit Yee update. Periodic homogeneous 1-D test only.
"""
import csv
import numpy as np
import scipy.linalg as la

N=64; DX=1.0; EPS=1.5; DE=2.5; F0=0.12; W0=2*np.pi*F0
GAMMAS=(0.0,2*np.pi*0.025); DTS=(0.1,0.05,0.025); T_END=100.0
x=np.arange(N)*DX
E0=0.01*np.sin(2*np.pi*x/N)+0.003*np.sin(6*np.pi*x/N)
H0=0.002*np.cos(4*np.pi*x/N)
P0=0.001*np.sin(2*np.pi*x/N)
V0=0.0003*np.cos(6*np.pi*x/N)

def energy(E,H,P,V):
    return 0.5*DX*np.sum(EPS*E*E+H*H+P*P/DE+V*V/(DE*W0*W0))

def derivative(E,H,P,V,gamma):
    return ((np.roll(H,1)-H)/DX/EPS-V/EPS,
            -(np.roll(E,-1)-E)/DX,
            V,
            DE*W0*W0*E-W0*W0*P-gamma*V)

def run_rk2(dt,gamma):
    E,H,P,V=[a.copy() for a in (E0,H0,P0,V0)]
    loss=0.0
    for _ in range(round(T_END/dt)):
        k1=derivative(E,H,P,V,gamma)
        mid=[a+0.5*dt*k for a,k in zip((E,H,P,V),k1)]
        k2=derivative(*mid,gamma)
        E,H,P,V=[a+dt*k for a,k in zip((E,H,P,V),k2)]
        Vm=mid[3]
        loss+=dt*DX*np.sum(gamma*Vm*Vm/(DE*W0*W0))
    return (energy(E,H,P,V)+loss-energy(E0,H0,P0,V0))/energy(E0,H0,P0,V0)

def run_strang(dt,gamma):
    theta=2*np.pi*np.fft.fftfreq(N)
    g=(np.exp(1j*theta)-1)/DX
    Mhalf=[la.expm(0.5*dt*np.array([[0,np.conj(gi)/EPS],[-gi,0]],complex)) for gi in g]
    B=np.array([[0,0,-1/EPS],[0,0,1],[DE*W0*W0,-W0*W0,-gamma]],float)
    L=la.expm(dt*B)
    qnodes,qweights=np.polynomial.legendre.leggauss(8)
    qprops=[(0.5*dt*qw,la.expm(0.5*dt*(qn+1.0)*B))
            for qn,qw in zip(qnodes,qweights)]
    E,H,P,V=[a.copy() for a in (E0,H0,P0,V0)]
    u0=energy(E,H,P,V); loss=0.0; maxstep=0.0
    for _ in range(round(T_END/dt)):
        step_initial=energy(E,H,P,V)
        ef=np.fft.fft(E); hf=np.fft.fft(H)
        for j,M in enumerate(Mhalf):
            ef[j],hf[j]=M@np.array([ef[j],hf[j]])
        E=np.fft.ifft(ef).real; H=np.fft.ifft(hf).real
        Y0=np.vstack([E,P,V])
        E,P,V=L@Y0
        step_loss=0.0
        for qw,Qprop in qprops:
            Vq=(Qprop@Y0)[2]
            step_loss+=qw*DX*np.sum(gamma*Vq*Vq/(DE*W0*W0))
        loss+=step_loss
        ef=np.fft.fft(E); hf=np.fft.fft(H)
        for j,M in enumerate(Mhalf):
            ef[j],hf[j]=M@np.array([ef[j],hf[j]])
        E=np.fft.ifft(ef).real; H=np.fft.ifft(hf).real
        maxstep=max(maxstep,abs(energy(E,H,P,V)-step_initial+step_loss))
    residual=(energy(E,H,P,V)+loss-u0)/u0
    return residual,maxstep,loss/u0

def run_centered_ade(dt,gamma):
    E=E0.copy(); Hm=H0.copy(); P=P0.copy(); Pm=P.copy()
    Hp=Hm-dt/DX*(np.roll(E,-1)-E)
    den=1+gamma*dt/2
    a=(2-(W0*dt)**2)/den; b=-(1-gamma*dt/2)/den
    c=DE*W0*W0*dt*dt/den
    def U(e,hp,hm,p,pm):
        vel=(p-pm)/dt
        return 0.5*DX*np.sum(EPS*e*e+hp*hm+vel*vel/(DE*W0*W0)+p*pm/DE)
    u0=U(E,Hp,Hm,P,Pm); loss=defect=0.0
    for _ in range(round(T_END/dt)):
        D=EPS*E+P
        Dn=D+dt/DX*(np.roll(Hp,1)-Hp)
        Pn=a*P+b*Pm+c*E
        En=(Dn-Pn)/EPS
        Hn=Hp-dt/DX*(np.roll(En,-1)-En)
        vm=(Pn-Pm)/(2*dt)
        loss+=gamma*DX*np.sum(vm*vm/(DE*W0*W0))*dt
        defect+=DX*np.sum(-0.5*(En+E)*(Pn-P)+0.5*E*(Pn-Pm))
        E,Pm,P=En,P,Pn; Hm,Hp=Hp,Hn
    return (U(E,Hp,Hm,P,Pm)+loss-u0)/u0,defect/u0

def modal_error(dt,gamma):
    k=2*np.sin(np.pi/N)/DX
    A=np.array([[0,-1j*k/EPS,0,-1/EPS],[-1j*k,0,0,0],
                [0,0,0,1],[DE*W0*W0,0,-W0*W0,-gamma]],complex)
    AM=np.array([[0,-1j*k/EPS,0,0],[-1j*k,0,0,0],
                 [0,0,0,0],[0,0,0,0]],complex)
    AL=A-AM; n=round(T_END/dt); x0=np.array([.01,.002,.001,.0003],complex)
    exact=la.expm(T_END*A)@x0
    RK=np.linalg.matrix_power(np.eye(4)+dt*A+0.5*dt*dt*A@A,n)@x0
    S=la.expm(0.5*dt*AM)@la.expm(dt*AL)@la.expm(0.5*dt*AM)
    SP=np.linalg.matrix_power(S,n)@x0
    return np.linalg.norm(RK-exact)/np.linalg.norm(exact),np.linalg.norm(SP-exact)/np.linalg.norm(exact)

def main():
    rows=[]
    for gamma in GAMMAS:
        for dt in DTS:
            sr,ss,sl=run_strang(dt,gamma)
            rr=run_rk2(dt,gamma)
            lr,ld=run_centered_ade(dt,gamma)
            re,se=modal_error(dt,gamma)
            rows.append(dict(gamma=gamma,dt=dt,strang_relative_balance_residual=sr,
                strang_max_step_residual=ss,strang_loss_fraction=sl,
                predictor_corrector_relative_balance_residual=rr,
                centered_ADE_relative_balance_residual=lr,
                centered_ADE_derived_coupling_defect=ld,
                RK2_modal_state_error=re,Strang_modal_state_error=se))
    with open('omega_light_012_explicit_candidates.csv','w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    for row in rows: print(row)
if __name__=='__main__': main()
