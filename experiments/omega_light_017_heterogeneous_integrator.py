#!/usr/bin/env python3
"""Ω-LIGHT-017 heterogeneous two-material periodic integrator pilot.

Compares the Ω local Maxwell-shear + exact local Lorentz split with RK4
on the same semi-discrete heterogeneous Maxwell-Lorentz equations.
A fine-step RK4 trajectory is the numerical reference. This is a pilot,
not a production Yee-ADE comparison or an open-boundary scattering test.
"""
import csv, time
import numpy as np
import scipy.linalg as la

LENGTH, T_END, CFL = 128.0, 8.0, 0.08
DX_VALUES = (1.0, 0.5, 0.25)
RESONANCE, CARRIER, WIDTH = 0.12, 0.06, 8.0
REFINEMENT, REPEATS = 8, 5

def rhs(y, dx, eps, delta, w0):
    e, h, p, v = y
    return np.vstack((-(h-np.roll(h,1))/(dx*eps)-v/eps,
                      -(np.roll(e,-1)-e)/dx,
                      v, delta*w0*w0*e-w0*w0*p))

def rk4_step(y, dx, dt, eps, delta, w0):
    a=rhs(y,dx,eps,delta,w0)
    b=rhs(y+dt*a/2,dx,eps,delta,w0)
    c=rhs(y+dt*b/2,dx,eps,delta,w0)
    d=rhs(y+dt*c,dx,eps,delta,w0)
    return y+dt*(a+2*b+2*c+d)/6

def omega_step(y, dx, dt, eps, masks, props):
    e,h,p,v=y; half=dt/2
    e=e-(half/2)*(h-np.roll(h,1))/(dx*eps)
    h=h-half*(np.roll(e,-1)-e)/dx
    e=e-(half/2)*(h-np.roll(h,1))/(dx*eps)
    z=np.vstack((e,p,v)); zn=np.empty_like(z)
    for mask,prop in zip(masks,props):
        zn[:,mask]=prop@z[:,mask]
    e,p,v=zn
    e=e-(half/2)*(h-np.roll(h,1))/(dx*eps)
    h=h-half*(np.roll(e,-1)-e)/dx
    e=e-(half/2)*(h-np.roll(h,1))/(dx*eps)
    return np.vstack((e,h,p,v))

def modified_energy(y,dx,dt,eps,delta,w0):
    e,h,p,v=y; half=dt/2
    dm=(h-np.roll(h,1))/dx
    osc=np.zeros_like(e); m=delta>0
    osc[m]=p[m]**2/delta[m]+v[m]**2/(delta[m]*w0*w0)
    return .5*dx*np.sum(eps*e*e+osc+h*h-(half*half/4)*dm*dm/eps)

def run(dx):
    n=round(LENGTH/dx); x=np.arange(n)*dx
    # Left: vacuum. Right: Lorentz dielectric.
    eps=np.where(x<LENGTH/2,1.0,1.5)
    delta=np.where(x<LENGTH/2,0.0,2.5)
    masks=(x<LENGTH/2,x>=LENGTH/2)
    w0=2*np.pi*RESONANCE; dt=CFL*dx; steps=round(T_END/dt)
    e=np.exp(-((x-32.0)/WIDTH)**2)*np.cos(2*np.pi*CARRIER*(x-32.0))
    y0=np.vstack((e,e.copy(),np.zeros(n),np.zeros(n)))
    props=[]
    for ep,de in ((1.0,0.0),(1.5,2.5)):
        mat=np.array([[0.,0.,-1/ep],[0.,0.,1.],
                      [de*w0*w0,-w0*w0,0.]])
        props.append(la.expm(dt*mat))
    ot,rt=[],[]
    yo=yr=None
    for _ in range(REPEATS):
        z=y0.copy(); t=time.perf_counter()
        for _ in range(steps): z=omega_step(z,dx,dt,eps,masks,props)
        ot.append(time.perf_counter()-t); yo=z
        z=y0.copy(); t=time.perf_counter()
        for _ in range(steps): z=rk4_step(z,dx,dt,eps,delta,w0)
        rt.append(time.perf_counter()-t); yr=z
    ref=y0.copy()
    for _ in range(steps*REFINEMENT):
        ref=rk4_step(ref,dx,dt/REFINEMENT,eps,delta,w0)
    rel=lambda a,b: float(np.linalg.norm(a-b)/np.linalg.norm(b))
    e0=modified_energy(y0,dx,dt,eps,delta,w0)
    ef=modified_energy(yo,dx,dt,eps,delta,w0)
    om=float(np.median(ot)); rk=float(np.median(rt))
    return {"dx":dx,"dt":dt,"N":n,"steps":steps,
      "omega_error_vs_fine_RK4":rel(yo,ref),"rk4_error_vs_fine_RK4":rel(yr,ref),
      "omega_modified_energy_relative_drift":float((ef-e0)/e0),
      "omega_runtime_median_s":om,"rk4_runtime_median_s":rk,
      "omega_over_rk4_runtime":om/rk,"timing_repeats":REPEATS,
      "reference_substeps":steps*REFINEMENT}

def main():
    rows=[run(dx) for dx in DX_VALUES]
    with open("omega_light_017_heterogeneous_integrator.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for row in rows: print(row)
if __name__=="__main__": main()
