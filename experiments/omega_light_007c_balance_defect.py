#!/usr/bin/env python3
"""Ω-LIGHT-007C: exact balance-defect audit for explicit Lorentz Yee/ADE."""
import csv, math
import numpy as np
EPS_INF, DELTA_EPS, F0, S, T_END = 1.5, 2.5, 0.12, 0.25, 100.0
CASES=((64,1.0,0.0),(64,1.0,2.0*math.pi*0.025))
def run_case(n,dx,gamma):
    dt=S*dx; w0=2*math.pi*F0; x=np.arange(n)*dx; length=n*dx
    E=.01*np.sin(2*math.pi*x/length)+.003*np.sin(6*math.pi*x/length)
    Hm=.002*np.cos(4*math.pi*(x+.5*dx)/length)
    P=.001*np.sin(2*math.pi*x/length); Pm=P.copy()
    Hp=Hm-dt/dx*(np.roll(E,-1)-E)
    den=1+gamma*dt/2
    a=(2-(w0*dt)**2)/den; b=-(1-gamma*dt/2)/den
    c=DELTA_EPS*w0*w0*dt*dt/den
    def oscillator(p1,p0):
        v=(p1-p0)/dt
        return .5*dx*np.sum(v*v/(DELTA_EPS*w0*w0)+p1*p0/DELTA_EPS)
    def field(e,hp,hm):
        return .5*dx*np.sum(EPS_INF*e*e)+.5*dx*np.sum(hp*hm)
    u0=field(E,Hp,Hm)+oscillator(P,Pm)
    loss_total=defect_total=0.0; max_identity_difference=0.0
    steps=round(T_END/dt)
    for _ in range(steps):
        D=EPS_INF*E+P
        Dnext=D+dt/dx*(np.roll(Hp,1)-Hp)
        Pnext=a*P+b*Pm+c*E
        Enext=(Dnext-Pnext)/EPS_INF
        Hnext=Hp-dt/dx*(np.roll(Enext,-1)-Enext)
        vmid=(Pnext-Pm)/(2*dt)
        loss=gamma*np.sum(vmid**2)/(DELTA_EPS*w0*w0)*dx*dt
        uold=field(E,Hp,Hm)+oscillator(P,Pm)
        unew=field(Enext,Hnext,Hp)+oscillator(Pnext,P)
        residual=unew-uold+loss
        defect=dx*np.sum(-.5*(Enext+E)*(Pnext-P)+.5*E*(Pnext-Pm))
        max_identity_difference=max(max_identity_difference,abs(residual-defect))
        loss_total+=loss; defect_total+=defect
        E,Pm,P=Enext,P,Pnext
        Hm,Hp=Hp,Hnext
    uf=field(E,Hp,Hm)+oscillator(P,Pm)
    return dict(N=n,dx=dx,dt=dt,gamma=gamma,steps=steps,U_initial=u0,U_final=uf,
        damping_loss=loss_total,global_balance_residual=uf+loss_total-u0,
        accumulated_derived_defect=defect_total,max_step_identity_difference=max_identity_difference,
        relative_residual=(uf+loss_total-u0)/u0)
def main():
    rows=[run_case(*case) for case in CASES]
    with open("omega_light_007c_balance_defect.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for r in rows: print(r)
if __name__=="__main__": main()
