#!/usr/bin/env python3
"""Ω-LIGHT-008C-E: isolated source, Lorentz material, and sponge diagnostics.

This is a diagnostic decomposition, not a full global-energy PASS. The source
control uses a lossless periodic vacuum Yee update. The material control
reproduces the explicit centered Lorentz ADE recurrence and its candidate
staggered energy. The sponge control applies the current split damping to a
vacuum pulse and audits the same candidate staggered energy.
"""
import csv
import numpy as np

def energy_vacuum(e, hm, hp, dx):
    return 0.5 * dx * (np.sum(e*e) + np.sum(hp*hm))

def source_only(N=256, dx=1.0, dt=0.25, T=300.0,
                frequency=0.04, pulse_width=30.0, source_x=80,
                amplitude=0.02):
    E = np.zeros(N); Hm = np.zeros(N); Hp = np.zeros(N)
    U0 = energy_vacuum(E, Hm, Hp, dx)
    source_work = 0.0
    for n in range(round(T/dt)):
        t = n*dt
        q = dt*amplitude*np.exp(-0.5*((t-50.0)/pulse_width)**2) * np.cos(2*np.pi*frequency*(t-50.0))
        Dnext = E + (dt/dx)*(np.roll(Hp, 1)-Hp)
        Dnext[source_x] += q
        Enext = Dnext
        source_work += dx*q*0.5*(E[source_x]+Enext[source_x])
        Hnext = Hp-(dt/dx)*(np.roll(Enext, -1)-Enext)
        E, Hm, Hp = Enext, Hp, Hnext
    Ufinal = energy_vacuum(E, Hm, Hp, dx)
    residual = Ufinal-U0-source_work
    return dict(test="source_only_vacuum_periodic", gamma=0.0, dx=dx, dt=dt,
                U_initial=U0, U_final=Ufinal, source_work=source_work,
                material_loss=0.0, sponge_loss=0.0,
                balance_residual=residual,
                relative_residual=residual/max(abs(source_work), 1e-30),
                coupling_defect=0.0, max_step_identity_error=0.0)

def material_only(N=64, dx=1.0, dt=0.25, gamma=0.0, T=100.0):
    epsinf, de, f0 = 1.5, 2.5, 0.12
    w0 = 2*np.pi*f0
    x = np.arange(N)*dx; length = N*dx
    E = 0.01*np.sin(2*np.pi*x/length)+0.003*np.sin(6*np.pi*x/length)
    Hm = 0.002*np.cos(4*np.pi*(x+0.5*dx)/length)
    P = 0.001*np.sin(2*np.pi*x/length); Pm = P.copy()
    Hp = Hm-(dt/dx)*(np.roll(E, -1)-E)
    den = 1+gamma*dt/2
    a = (2-(w0*dt)**2)/den
    b = -(1-gamma*dt/2)/den
    c = de*w0*w0*dt*dt/den
    def oscillator(p1, p0):
        v = (p1-p0)/dt
        return 0.5*dx*np.sum(v*v/(de*w0*w0)+p1*p0/de)
    def field(e, hp, hm):
        return 0.5*dx*np.sum(epsinf*e*e)+0.5*dx*np.sum(hp*hm)
    U0 = field(E, Hp, Hm)+oscillator(P, Pm)
    loss = defect_total = 0.0
    max_identity_error = 0.0
    for _ in range(round(T/dt)):
        D = epsinf*E+P
        Dnext = D+(dt/dx)*(np.roll(Hp, 1)-Hp)
        Pnext = a*P+b*Pm+c*E
        Enext = (Dnext-Pnext)/epsinf
        Hnext = Hp-(dt/dx)*(np.roll(Enext, -1)-Enext)
        vmid = (Pnext-Pm)/(2*dt)
        step_loss = gamma*dx*dt*np.sum(vmid*vmid/(de*w0*w0))
        Uold = field(E, Hp, Hm)+oscillator(P, Pm)
        Unew = field(Enext, Hnext, Hp)+oscillator(Pnext, P)
        step_residual = Unew-Uold+step_loss
        defect = dx*np.sum(-0.5*(Enext+E)*(Pnext-P)+0.5*E*(Pnext-Pm))
        max_identity_error = max(max_identity_error, abs(step_residual-defect))
        loss += step_loss; defect_total += defect
        E, Pm, P = Enext, P, Pnext
        Hm, Hp = Hp, Hnext
    Ufinal = field(E, Hp, Hm)+oscillator(P, Pm)
    residual = Ufinal+loss-U0
    return dict(test="material_only_periodic_explicit_ADE", gamma=gamma,
                dx=dx, dt=dt, U_initial=U0, U_final=Ufinal,
                source_work=0.0, material_loss=loss, sponge_loss=0.0,
                balance_residual=residual,
                relative_residual=residual/max(abs(U0), 1e-30),
                coupling_defect=defect_total,
                max_step_identity_error=max_identity_error)

def sponge_only(N=2000, center=400.0, dx=1.0, dt=0.25, T=1450.0,
                thickness=400.0, sigma_max=0.12, use_sponge=True):
    x = np.arange(N)*dx
    E = 0.01*np.exp(-((x-center)/25.0)**2)
    Hp = 0.5*(E[:-1]+E[1:]); Hm = Hp.copy()
    sigma_e = np.zeros(N); sigma_h = np.zeros(N-1)
    if use_sponge:
        cells = thickness/dx
        for i in range(N):
            d = min(i, N-1-i)
            if d < cells: sigma_e[i] = sigma_max*((cells-d)/cells)**3
        for i in range(N-1):
            d = min(i+0.5, N-1-(i+0.5))
            if d < cells: sigma_h[i] = sigma_max*((cells-d)/cells)**3
    de = np.exp(-sigma_e*dt/2); dh = np.exp(-sigma_h*dt/2)
    U0 = energy_vacuum(E, Hm, Hp, dx)
    sponge_loss = 0.0
    for _ in range(round(T/dt)):
        Dnext = E.copy()
        Dnext[1:-1] += (dt/dx)*(Hp[:-1]-Hp[1:])
        Enext = Dnext.copy(); Enext[0] = 0.0; Enext[-1] = 0.0
        Hnext = Hp-(dt/dx)*(Enext[1:]-Enext[:-1])
        Upre = energy_vacuum(Enext, Hp, Hnext, dx)
        Epost = Enext*de
        Hnext_post = Hnext*dh
        Hprev_post = Hp*dh
        Upost = energy_vacuum(Epost, Hprev_post, Hnext_post, dx)
        sponge_loss += Upre-Upost
        E, Hm, Hp = Epost, Hprev_post, Hnext_post
    Ufinal = energy_vacuum(E, Hm, Hp, dx)
    residual = Ufinal+sponge_loss-U0
    return dict(test="sponge_only_vacuum_open", gamma=0.0, dx=dx, dt=dt,
                U_initial=U0, U_final=Ufinal, source_work=0.0,
                material_loss=0.0, sponge_loss=sponge_loss,
                balance_residual=residual,
                relative_residual=residual/max(abs(U0), 1e-30),
                coupling_defect=0.0, max_step_identity_error=0.0)

def main():
    rows = [
        source_only(),
        material_only(gamma=0.0),
        material_only(gamma=0.01),
        sponge_only(use_sponge=True),
        sponge_only(use_sponge=False),
    ]
    with open("omega_light_008c_e_isolated_diagnostics.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    for row in rows: print(row)

if __name__ == "__main__":
    main()
