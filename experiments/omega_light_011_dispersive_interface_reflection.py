#!/usr/bin/env python3
"""Ω-LIGHT-011: frequency-domain Lorentz half-space reflection test.

A point harmonic current excites a vacuum-to-Lorentz interface. The Lorentz
material continues through the right conductivity termination, avoiding a
second material/vacuum interface. Forward/backward phasors are decomposed at
a probe in vacuum. This is a frequency-domain interface test, not a pulse test.
"""
import csv
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

L=256.0; EPS=1.5; DE=2.5; FRES=0.12; SIG=0.12; LAYER=64.0
GAMMAS=(0.0,2*np.pi*0.025)
FREQUENCIES=(0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.10)
GRIDS=(256,512,1024,2048)

def eps_lorentz(f,gamma):
    w=2*np.pi*f; w0=2*np.pi*FRES
    return EPS+DE*w0*w0/(w0*w0-w*w-1j*gamma*w)

def fresnel_R(f,gamma):
    n=np.sqrt(eps_lorentz(f,gamma)+0j)
    if n.imag<0: n=-n
    return abs((1-n)/(1+n))**2

def build_operator(N,gamma,material=True):
    dx=L/N; m=N-1
    rows=[]; cols=[]; vals=[]
    for i in range(N):
        if i>0: rows.append(i); cols.append(i-1); vals.append(-1/dx)
        if i<m: rows.append(i); cols.append(i); vals.append(1/dx)
    D=sp.csr_matrix((vals,(rows,cols)),shape=(N,m))
    xE=np.arange(1,N)*dx; xH=(np.arange(N)+0.5)*dx
    active=np.where(xE>=0.35*L)[0] if material else np.array([],dtype=int)
    k=len(active); eps=np.ones(m); eps[active]=EPS
    deE=np.minimum(xE,L-xE); deH=np.minimum(xH,L-xH)
    sigmaE=np.where(deE<LAYER,SIG*((LAYER-deE)/LAYER)**3,0.0)
    sigmaH=np.where(deH<LAYER,SIG*((LAYER-deH)/LAYER)**3,0.0)
    w0=2*np.pi*FRES
    Aee=sp.diags(-sigmaE/eps); Aeh=sp.diags(1/eps)@D.T
    Aev=sp.csr_matrix((-np.ones(k)/eps[active],(active,np.arange(k))),shape=(m,k))
    Ahe=-D; Ahh=sp.diags(-sigmaH)
    App=sp.csr_matrix((k,k)); Apv=sp.eye(k,format='csr')
    Ave=sp.csr_matrix((DE*w0*w0*np.ones(k),(np.arange(k),active)),shape=(k,m))
    Avp=-w0*w0*sp.eye(k,format='csr'); Avv=-gamma*sp.eye(k,format='csr')
    A=sp.bmat([[Aee,Aeh,sp.csr_matrix((m,k)),Aev],
               [Ahe,Ahh,sp.csr_matrix((N,k)),sp.csr_matrix((N,k))],
               [sp.csr_matrix((k,m)),sp.csr_matrix((k,N)),App,Apv],
               [Ave,sp.csr_matrix((k,N)),Avp,Avv]],format='csc')
    return A,xE

def run_case(N,f,gamma,material):
    A,xE=build_operator(N,gamma,material)
    m=N-1; omega=2*np.pi*f
    M=(-1j*omega)*sp.eye(A.shape[0],format='csc')-A
    src=int(np.argmin(abs(xE-0.25*L)))
    probe=int(np.argmin(abs(xE-0.30*L)))
    b=np.zeros(A.shape[0],dtype=complex); b[src]=1.0
    state=spla.spsolve(M,b)
    E=state[:m]; H=state[m:m+N]
    Hprobe=0.5*(H[probe]+H[probe+1]); Eprobe=E[probe]
    forward=0.5*(Eprobe+Hprobe); backward=0.5*(Eprobe-Hprobe)
    R=float(abs(backward/forward)**2)
    reference=float(fresnel_R(f,gamma)) if material else 0.0
    return dict(N=N,dx=L/N,frequency=f,gamma=gamma,material=material,
        measured_reflection=R,continuum_fresnel_reflection=reference,
        abs_error=abs(R-reference),forward_amplitude=float(abs(forward)),
        backward_amplitude=float(abs(backward)),probe_x=float(xE[probe]))

def main():
    rows=[]
    for N in GRIDS:
        for gamma in GAMMAS:
            for f in FREQUENCIES:
                rows.append(run_case(N,f,gamma,False))
                rows.append(run_case(N,f,gamma,True))
    with open('omega_light_011_dispersive_interface_reflection.csv','w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for r in rows: print(r)
    material_rows=[r for r in rows if r['material']]
    vacuum_rows=[r for r in rows if not r['material']]
    for N in GRIDS:
        q=[r['abs_error'] for r in material_rows if r['N']==N]
        print('GRID_SUMMARY',N,max(q),float(np.mean(q)))
    print('VACUUM_MAX_REFLECTION',max(r['measured_reflection'] for r in vacuum_rows))
if __name__=='__main__': main()
