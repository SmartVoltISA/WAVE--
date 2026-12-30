#!/usr/bin/env python3
"""Ω-LIGHT-016: controlled integrator comparison on a periodic homogeneous Lorentz medium.

Compares the Ω symmetric Maxwell-shear/Lorentz-exact split with classical
fourth-order Runge-Kutta (RK4) on the identical semi-discrete spatial system.
A fine-step RK4 trajectory is the numerical reference. This is an integrator
benchmark, not a comparison with a production Yee-ADE implementation.
"""
import csv, time
import numpy as np
import scipy.linalg as la

LENGTH = 128.0
MODE = 4
EPS_INF = 1.5
DELTA_EPS = 2.5
F_RESONANCE = 0.12
GAMMA = 0.0
DX_VALUES = (1.0, 0.5, 0.25)
CFL = 0.1
T_END = 10.0
REFINEMENT = 16

def rhs(y, dx, eps, delta, w0, gamma):
    e, magnetic, p, v = y
    return np.vstack((
        -(magnetic - np.roll(magnetic, 1)) / (dx * eps) - v / eps,
        -(np.roll(e, -1) - e) / dx,
        v,
        delta * w0*w0 * e - w0*w0 * p - gamma*v
    ))

def omega_step(y, dx, dt, eps, propagator):
    e, magnetic, p, v = y
    h = dt / 2.0
    e = e - (h/2.0) * (magnetic - np.roll(magnetic, 1)) / (dx*eps)
    magnetic = magnetic - h * (np.roll(e, -1) - e) / dx
    e = e - (h/2.0) * (magnetic - np.roll(magnetic, 1)) / (dx*eps)
    e, p, v = propagator @ np.vstack((e, p, v))
    e = e - (h/2.0) * (magnetic - np.roll(magnetic, 1)) / (dx*eps)
    magnetic = magnetic - h * (np.roll(e, -1) - e) / dx
    e = e - (h/2.0) * (magnetic - np.roll(magnetic, 1)) / (dx*eps)
    return np.vstack((e, magnetic, p, v))

def rk4_step(y, dx, dt, eps, delta, w0, gamma):
    a = rhs(y, dx, eps, delta, w0, gamma)
    b = rhs(y + dt*a/2, dx, eps, delta, w0, gamma)
    c = rhs(y + dt*b/2, dx, eps, delta, w0, gamma)
    d = rhs(y + dt*c, dx, eps, delta, w0, gamma)
    return y + dt*(a + 2*b + 2*c + d)/6

def modified_energy(y, dx, dt, eps, delta, w0):
    e, magnetic, p, v = y
    h = dt/2.0
    gt_h = (np.roll(magnetic, 1) - magnetic) / dx
    return 0.5*dx*np.sum(
        eps*e*e + p*p/delta + v*v/(delta*w0*w0)
        + magnetic*magnetic - (h*h/(4.0*eps))*gt_h*gt_h
    )

def run(dx):
    n = round(LENGTH/dx)
    dt = CFL*dx
    steps = round(T_END/dt)
    x = np.arange(n)*dx
    k = 2*np.pi*MODE/LENGTH
    w0 = 2*np.pi*F_RESONANCE
    y0 = np.vstack((np.sin(k*x), np.zeros(n), np.zeros(n), np.zeros(n)))
    matrix = np.array([[0, 0, -1/EPS_INF],
                       [0, 0, 1],
                       [DELTA_EPS*w0*w0, -w0*w0, -GAMMA]], dtype=float)
    propagator = la.expm(dt*matrix)
    omega_times, rk_times = [], []
    omega_result = rk_result = None
    for _ in range(3):
        y = y0.copy()
        t0 = time.perf_counter()
        for _ in range(steps):
            y = omega_step(y, dx, dt, EPS_INF, propagator)
        omega_times.append(time.perf_counter()-t0)
        omega_result = y
        y = y0.copy()
        t0 = time.perf_counter()
        for _ in range(steps):
            y = rk4_step(y, dx, dt, EPS_INF, DELTA_EPS, w0, GAMMA)
        rk_times.append(time.perf_counter()-t0)
        rk_result = y
    ref = y0.copy()
    for _ in range(steps*REFINEMENT):
        ref = rk4_step(ref, dx, dt/REFINEMENT, EPS_INF,
                       DELTA_EPS, w0, GAMMA)
    rel = lambda a,b: float(np.linalg.norm(a-b)/np.linalg.norm(b))
    e0 = modified_energy(y0, dx, dt, EPS_INF, DELTA_EPS, w0)
    ef = modified_energy(omega_result, dx, dt, EPS_INF, DELTA_EPS, w0)
    return {
        "dx": dx, "dt": dt, "N": n, "steps": steps,
        "omega_relative_error_vs_fine_RK4": rel(omega_result, ref),
        "rk4_relative_error_vs_fine_RK4": rel(rk_result, ref),
        "omega_modified_energy_relative_drift": float((ef-e0)/e0),
        "omega_runtime_median_s": float(np.median(omega_times)),
        "rk4_runtime_median_s": float(np.median(rk_times)),
        "omega_over_rk4_runtime": float(np.median(omega_times)/np.median(rk_times)),
        "reference_substeps": steps*REFINEMENT
    }

def main():
    rows = [run(dx) for dx in DX_VALUES]
    with open("omega_light_016_integrator_comparison.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    for row in rows:
        print(row)

if __name__ == "__main__":
    main()
