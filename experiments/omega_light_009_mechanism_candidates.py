#!/usr/bin/env python3
"""Ω-LIGHT-009: exact staggered energy accounting for a CN conductivity absorber.

The Lorentz coupling reference remains Ω-LIGHT-006 implicit midpoint.
For the open vacuum absorber, this runner uses the exact magnetic dissipation
term implied by the three-level staggered energy and initializes H^{−1/2}
consistently with E^0 and H^{+1/2}. This is an exploratory identity audit,
not a preregistered Ω-Stand confirmation.
"""
import csv
import numpy as np


def cn_sponge(dt, dx=1.0, total_time=1450.0, n_cells=2000,
              pulse_center=400.0, layer_thickness=400.0,
              sigma_max=0.12):
    x = np.arange(n_cells) * dx
    E = 0.01 * np.exp(-((x-pulse_center)/25.0)**2)
    H_plus = 0.5 * (E[:-1] + E[1:])
    sigma_e = np.zeros(n_cells)
    sigma_h = np.zeros(n_cells-1)
    layer_cells = layer_thickness / dx
    for i in range(n_cells):
        distance = min(i, n_cells-1-i)
        if distance < layer_cells:
            sigma_e[i] = sigma_max * ((layer_cells-distance)/layer_cells)**3
    for i in range(n_cells-1):
        distance = min(i+0.5, n_cells-1-(i+0.5))
        if distance < layer_cells:
            sigma_h[i] = sigma_max * ((layer_cells-distance)/layer_cells)**3

    # Enforce the first damped leapfrog H update exactly:
    # (1+σdt/2)H^{+1/2} - (1-σdt/2)H^{-1/2} = -dt curl(E^0).
    H_minus = ((1.0 + sigma_h*dt/2.0)*H_plus
               + dt/dx*(E[1:]-E[:-1])) / (1.0 - sigma_h*dt/2.0)

    def energy(e, hm, hp):
        return 0.5 * dx * (np.sum(e*e) + np.sum(hp*hm))

    initial = energy(E, H_minus, H_plus)
    cumulative_loss = 0.0
    max_step_residual = 0.0
    steps = round(total_time/dt)
    for _ in range(steps):
        old_energy = energy(E, H_minus, H_plus)
        ae = (1.0-sigma_e*dt/2.0)/(1.0+sigma_e*dt/2.0)
        be = dt/(1.0+sigma_e*dt/2.0)
        E_next = E.copy()
        E_next[1:-1] = (ae[1:-1]*E[1:-1]
                         + be[1:-1]/dx*(H_plus[:-1]-H_plus[1:]))
        E_next[0] = E_next[-1] = 0.0
        ah = (1.0-sigma_h*dt/2.0)/(1.0+sigma_h*dt/2.0)
        bh = dt/(1.0+sigma_h*dt/2.0)
        H_next = ah*H_plus - bh/dx*(E_next[1:]-E_next[:-1])

        # Exact magnetic sink for U^n = 1/2(||E^n||² + <H^{n+1/2},H^{n-1/2}>):
        # dt/4 <σH H^{n+1/2}, H^{n+3/2}+2H^{n+1/2}+H^{n-1/2}>.
        loss_e = dx*dt*np.sum(sigma_e*((E+E_next)/2.0)**2)
        loss_h = (dx*dt/4.0)*np.sum(
            sigma_h*H_plus*(H_next+2.0*H_plus+H_minus))
        step_loss = loss_e + loss_h
        new_energy = energy(E_next, H_plus, H_next)
        step_residual = new_energy-old_energy+step_loss
        max_step_residual = max(max_step_residual, abs(step_residual))
        cumulative_loss += step_loss
        E, H_minus, H_plus = E_next, H_plus, H_next
    final = energy(E, H_minus, H_plus)
    residual = final+cumulative_loss-initial
    return {
        "mechanism": "CN_conductivity_sponge_exact_staggered_accounting",
        "dx": dx, "dt": dt, "steps": steps,
        "initial_energy": initial, "final_energy": final,
        "conductivity_loss": cumulative_loss,
        "balance_residual": residual,
        "relative_balance_residual": residual/initial,
        "max_abs_step_residual": max_step_residual,
    }


def main():
    rows = [cn_sponge(dt) for dt in (0.5, 0.25, 0.125, 0.0625)]
    with open("omega_light_009_cn_sponge_candidates.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
