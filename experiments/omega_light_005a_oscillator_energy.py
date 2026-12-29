#!/usr/bin/env python3
"""Ω-LIGHT-005A: standalone discrete Lorentz ADE oscillator identity test.
This isolates the material oscillator; it is NOT the full Maxwell energy audit.
"""
import csv, math
import numpy as np

DT = 0.03125
W0 = 2*math.pi*0.12
DELTA_EPS = 2.5
N = 20000
GAMMAS = (0.0, 2*math.pi*0.025)

def run(gamma):
    t=np.arange(N+1)*DT
    E=np.exp(-0.5*((t-80)/15)**2)*np.sin(2*math.pi*0.10*(t-80))
    P=np.zeros(N+1)
    for n in range(1,N):
        P[n+1]=((2-(W0*DT)**2)*P[n]-(1-gamma*DT/2)*P[n-1]
                +DELTA_EPS*W0**2*DT**2*E[n])/(1+gamma*DT/2)
    storage=np.zeros(N); work=np.zeros(N); loss=np.zeros(N)
    step_residual=[]
    for n in range(N):
        storage[n]=((P[n+1]-P[n])**2/(2*DT**2*DELTA_EPS*W0**2)
                    +P[n+1]*P[n]/(2*DELTA_EPS))
        if n>=1:
            pd=(P[n+1]-P[n-1])/(2*DT)
            work[n]=E[n]*pd*DT
            loss[n]=gamma*pd**2/(DELTA_EPS*W0**2)*DT
            step_residual.append((storage[n]-storage[n-1])-work[n]+loss[n])
    return {
      "gamma":gamma,
      "max_abs_step_residual":float(np.max(np.abs(step_residual))),
      "rms_step_residual":float(np.sqrt(np.mean(np.square(step_residual)))),
      "max_abs_P":float(np.max(np.abs(P))),
      "final_oscillator_storage":float(storage[-1]),
      "cumulative_damping_loss":float(np.sum(loss)),
      "integrated_field_to_oscillator_work":float(np.sum(work)),
      "relative_balance_residual":float(abs(storage[-1]-np.sum(work)+np.sum(loss))/(abs(np.sum(work))+1e-30))
    }

def main():
    rows=[run(g) for g in GAMMAS]
    with open("omega_light_005a_oscillator_energy.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    for row in rows: print(row)
if __name__=="__main__": main()
