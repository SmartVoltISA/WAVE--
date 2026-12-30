#!/usr/bin/env python3
"""Ω-LIGHT-008C-A: 1-D matched-conductivity absorbing-layer vacuum test.

This validates the open-boundary absorber only. It is not yet the
Lorentz-dispersive interface scattering experiment specified in 008C.
"""
import csv
import math
import numpy as np


def run_case(N=800, dx=1.0, dt=0.5, thickness=80.0, sigma_max=0.12,
             T=1300.0):
    x = np.arange(N) * dx
    E = np.zeros(N, dtype=float)       # electric nodes
    H = np.zeros(N - 1, dtype=float)   # magnetic half-nodes
    sig_e = np.zeros(N, dtype=float)
    sig_h = np.zeros(N - 1, dtype=float)

    # Matched electric/magnetic conductivity: sigma_e/epsilon = sigma_m/mu.
    # Cubic ramp reduces the conductivity jump at the inner absorber edge.
    if thickness > 0 and sigma_max > 0:
        cells = thickness / dx
        for i in range(N):
            d = min(i, N - 1 - i)
            if d < cells:
                sig_e[i] = sigma_max * ((cells - d) / cells) ** 3
        for i in range(N - 1):
            d = min(i + 0.5, N - 1 - (i + 0.5))
            if d < cells:
                sig_h[i] = sigma_max * ((cells - d) / cells) ** 3

    damp_e = np.exp(-sig_e * dt / 2.0)
    damp_h = np.exp(-sig_h * dt / 2.0)
    source_x, probe_x = 250.0, 350.0
    source, probe = round(source_x / dx), round(probe_x / dx)
    t0, pulse_width, frequency, amplitude = 100.0, 22.0, 0.04, 0.025
    omega = 2.0 * math.pi * frequency
    steps = round(T / dt)
    trace = np.zeros((steps, 3), dtype=float)

    for n in range(steps):
        t = n * dt
        # Symmetric split damping around the conservative Yee update.
        E *= damp_e
        H *= damp_h
        current = amplitude * math.exp(-0.5 * ((t - t0) / pulse_width) ** 2) \\
                  * math.cos(omega * (t - t0))
        E[source] += dt * current
        H -= (dt / dx) * (E[1:] - E[:-1])
        E[1:-1] -= (dt / dx) * (H[1:] - H[:-1])
        E *= damp_e
        H *= damp_h
        h_probe = 0.5 * (H[probe - 1] + H[probe])
        trace[n] = (t + dt, E[probe], h_probe)

    t = trace[:, 0]
    forward = 0.5 * (trace[:, 1] + trace[:, 2])
    backward = 0.5 * (trace[:, 1] - trace[:, 2])

    def integrate(a, b, values):
        mask = (t >= a) & (t <= b)
        return float(np.trapezoid(values[mask] ** 2, t[mask]))

    incident = integrate(120.0, 350.0, forward)
    if thickness > 0 and sigma_max > 0:
        absorber_inner_edge = (N - 1) * dx - thickness
    else:
        absorber_inner_edge = (N - 1) * dx
    return_center = (t0 + (probe_x - source_x)
                     + (absorber_inner_edge - source_x)
                     + (absorber_inner_edge - probe_x))
    reflected = integrate(return_center - 100.0, return_center + 100.0,
                          backward)
    return {
        "N": N, "dx": dx, "dt": dt, "absorber_thickness": thickness,
        "sigma_max": sigma_max, "frequency": frequency,
        "incident_probe_flux": incident,
        "reflected_probe_flux": reflected,
        "reflection_ratio_R_diagnostic": reflected / incident,
        "reflection_window_center": return_center,
        "final_max_abs_E": float(np.max(np.abs(E))),
        "final_max_abs_H": float(np.max(np.abs(H))),
    }


def main():
    cases = [
        run_case(thickness=0.0, sigma_max=0.0),  # hard-boundary control
        run_case(thickness=40.0, sigma_max=0.06),
        run_case(thickness=40.0, sigma_max=0.12),
        run_case(thickness=80.0, sigma_max=0.06),
        run_case(thickness=80.0, sigma_max=0.12),
        run_case(thickness=120.0, sigma_max=0.06),
        run_case(thickness=120.0, sigma_max=0.12),
        run_case(N=1000, thickness=80.0, sigma_max=0.12, T=1500.0),
        run_case(dt=0.25, thickness=80.0, sigma_max=0.12, T=1300.0),
    ]
    with open("omega_light_008c_absorber_validation.csv", "w", newline="",
              encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(cases[0]))
        writer.writeheader()
        writer.writerows(cases)
    for row in cases:
        print(row)


if __name__ == "__main__":
    main()
