#!/usr/bin/env python3
"""Ω-LIGHT-007B: all-Fourier-mode amplification audit of explicit Lorentz Yee/ADE."""
import csv, math
import numpy as np
EPS_INF, DELTA_EPS, F0, S = 1.5, 2.5, 0.12, 0.25
CASES=((32,2.0),(64,1.0),(128,0.5))
GAMMAS=(0.0,2.0*math.pi*0.025)
def matrix(n,dx,m,gamma):
 dt=S*dx; w0=2*math.pi*F0; q=2*math.pi*m/n
 g=(np.exp(1j*q)-1)/dx; gt=(np.exp(-1j*q)-1)/dx
 den=1+gamma*dt/2
 a=(2-(w0*dt)**2)/den; b=-(1-gamma*dt/2)/den
 c=DELTA_EPS*w0*w0*dt*dt/den
 M=np.zeros((4,4),complex)
 M[1,0],M[1,1]=-dt*g,1
 M[2,0],M[2,2],M[2,3]=c,a,b
 M[3,2]=1
 M[0,0]=(EPS_INF-dt*dt*gt*g-c)/EPS_INF
 M[0,1]=dt*gt/EPS_INF
 M[0,2]=(1-a)/EPS_INF
 M[0,3]=-b/EPS_INF
 return M
def main():
 rows=[]
 for n,dx in CASES:
  for gamma in GAMMAS:
   vals=[(m,float(np.max(np.abs(np.linalg.eigvals(matrix(n,dx,m,gamma)))))) for m in range(n//2+1)]
   rows.append(dict(N=n,dx=dx,dt=S*dx,courant=S,gamma=gamma,
    modes_checked=len(vals),max_spectral_radius=max(v for _,v in vals),
    mode_at_max=max(vals,key=lambda z:z[1])[0],min_spectral_radius=min(v for _,v in vals)))
 with open("omega_light_007b_all_modes.csv","w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 for r in rows: print(r)
if __name__=="__main__": main()
