#!/usr/bin/env python3
"""Ω-LIGHT-004: 1-D Yee FDTD with Lorentz ADE; spectral comparison only."""
import csv, json
import numpy as np
FREQS=(.08,.10,.12,.14,.16); GRIDS=(.5,.25,.125); S=.25
DOMAIN=2400.; T_END=1200.; THICKNESS=10.
EPS_INF=1.5; DELTA_EPS=2.5; F_RESONANCE=.12; GAMMA_F=.025
def epsilon(f,gamma=GAMMA_F):
    w,w0,g=2*np.pi*f,2*np.pi*F_RESONANCE,2*np.pi*gamma
    return EPS_INF+DELTA_EPS*w0*w0/(w0*w0-w*w-1j*g*w)
def transfer(f,d,gamma=GAMMA_F):
    n=np.sqrt(epsilon(f,gamma)+0j)
    if n.imag<0:n=-n
    r01,t01=(1-n)/(1+n),2/(1+n); r12,t12=(n-1)/(n+1),2*n/(n+1)
    p=np.exp(1j*2*np.pi*f*n*d); den=1+r01*r12*p*p
    return abs((r01+r12*p*p)/den)**2,abs(t01*t12*p/den)**2
def simulate(dx,gamma=GAMMA_F,material=True):
    dt=S*dx; x=np.arange(round(DOMAIN/dx)+1)*dx; n=len(x)
    mask=(x>=1400)&(x<1410) if material else np.zeros(n,dtype=bool)
    ei=np.ones(n); ei[mask]=EPS_INF; de=np.zeros(n); de[mask]=DELTA_EPS
    w0,g=2*np.pi*F_RESONANCE,2*np.pi*gamma; den=1+g*dt/2
    a=(2-(w0*dt)**2)/den; b=-(1-g*dt/2)/den; c=de*w0*w0*dt*dt/den
    E=np.zeros(n); H=np.zeros(n-1); P=np.zeros(n); Pold=np.zeros(n)
    mur=(S-1)/(S+1); ol=ol2=orr=orr2=0.; il,ir,src=[round(z/dx) for z in (1250,1800,1000)]
    traces=np.zeros((round(T_END/dt),4)); loss=0.
    for k in range(len(traces)):
        H-=dt/dx*(E[1:]-E[:-1])
        D=ei[1:-1]*E[1:-1]+P[1:-1]-dt/dx*(H[1:]-H[:-1])
        pn=a*P[1:-1]+b*Pold[1:-1]+c[1:-1]*E[1:-1]
        if gamma>0 and np.any(mask):
            active=mask[1:-1]; pd=(pn-Pold[1:-1])/(2*dt)
            loss+=float(np.sum(g/(de[1:-1][active]*w0*w0)*pd[active]**2)*dx*dt)
        E[1:-1]=(D-pn)/ei[1:-1]; Pold[1:-1]=P[1:-1]; P[1:-1]=pn
        en1,enm1=E[1],E[-2]
        E[0]=ol2+mur*(E[1]-ol); E[-1]=orr2+mur*(E[-2]-orr)
        ol2,ol=ol,en1; orr2,orr=orr,enm1
        t=(k+1)*dt; E[src]+=np.exp(-.5*((t-150)/20)**2)*np.sin(2*np.pi*.12*(t-150))
        traces[k]=(E[il],.5*(H[il-1]+H[il]),E[ir],.5*(H[ir-1]+H[ir]))
    return np.arange(1,len(traces)+1)*dt,traces,loss
def dft(t,x,f):return np.trapezoid(x*np.exp(-2j*np.pi*f*t),t)
def run():
    rows=[]; losses=[]
    for dx in GRIDS:
        tv,vac,_=simulate(dx,material=False); tm,mat,loss=simulate(dx)
        losses.append({"dx":dx,"gamma_f":GAMMA_F,"cumulative_lorentz_damping_integral":loss})
        dt=S*dx
        for f in FREQS:
            Ei=(dft(tv,vac[:,0],f)+dft(tv,vac[:,1],f)*np.exp(-1j*np.pi*f*dt))/2
            Er=(dft(tm,mat[:,0],f)-dft(tm,mat[:,1],f)*np.exp(-1j*np.pi*f*dt))/2
            Et=(dft(tm,mat[:,2],f)+dft(tm,mat[:,3],f)*np.exp(-1j*np.pi*f*dt))/2
            R,T=abs(Er/Ei)**2,abs(Et/Ei)**2; Ra,Ta=transfer(f,THICKNESS)
            rows.append(dict(dx=dx,courant=S,gamma_f=GAMMA_F,frequency=f,R_measured=R,T_measured=T,
                R_transfer=Ra,T_transfer=Ta,abs_R_error=abs(R-Ra),abs_T_error=abs(T-Ta),spectral_remainder=1-R-T))
    summary=[]
    for dx in GRIDS:
        q=[r for r in rows if r["dx"]==dx]
        summary.append(dict(dx=dx,max_abs_R_error=max(r["abs_R_error"] for r in q),
          max_abs_T_error=max(r["abs_T_error"] for r in q),
          mean_abs_R_error=float(np.mean([r["abs_R_error"] for r in q])),
          mean_abs_T_error=float(np.mean([r["abs_T_error"] for r in q]))))
    for name,data in [("omega_light_004_spectral_raw.csv",rows),("omega_light_004_summary.csv",summary),("omega_light_004_dissipation.csv",losses)]:
        with open(name,"w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
    print(json.dumps({"summary":summary,"dissipation":losses},indent=2))
if __name__=="__main__":run()
