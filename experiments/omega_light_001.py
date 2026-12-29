#!/usr/bin/env python3
"""Ω-LIGHT-001: exploratory 1-D Maxwell/Yee FDTD dielectric-slab test.

Normalized units: c=epsilon0=mu0=1. A 1-D transverse field is advanced
with a staggered Yee-style update. First-order Mur absorbing boundaries are
used. The observable ratios are finite-window probe E^2 integrals, not a
complete Poynting-flux energy balance. This is a deliberately limited test.
"""
import csv
import numpy as np

N = 1000
DT = 0.5
DX = 1.0
STEPS = 3000
SOURCE = 100
REFLECTION_PROBE = 350
TRANSMISSION_PROBE = 900
PERIODS = (16, 24, 40)
WINDOWS = {
    "incident": (400, 800),
    "reflected": (950, 1450),
    "transmitted_slab": (1950, 2600),
    "transmitted_vacuum": (1450, 2000),
}


def run(eps_r, period):
    e = np.zeros(N)
    h = np.zeros(N)
    sigma = np.zeros(N)
    ca = (1 - sigma * DT / (2 * eps_r)) / (1 + sigma * DT / (2 * eps_r))
    cb = (DT / DX / eps_r) / (1 + sigma * DT / (2 * eps_r))
    mur = (DT - DX) / (DT + DX)
    old_left = 0.0
    old_right = 0.0
    ref = np.zeros(STEPS)
    trans = np.zeros(STEPS)

    for step in range(STEPS):
        h[:-1] -= DT / DX * (e[1:] - e[:-1])
        e[1:] = ca[1:] * e[1:] - cb[1:] * (h[1:] - h[:-1])
        e[0] = old_left + mur * (e[1] - old_left)
        old_left = e[1]
        e[-1] = old_right + mur * (e[-2] - old_right)
        old_right = e[-2]

        pulse = np.exp(-((step - 60) / period) ** 2) * np.sin(
            2 * np.pi * (step - 60) / period
        )
        e[SOURCE] += pulse
        ref[step] = e[REFLECTION_PROBE]
        trans[step] = e[TRANSMISSION_PROBE]
    return ref, trans


def integral_square(signal, window):
    start, end = window
    return float(np.sum(signal[start:end] ** 2))


def main():
    vacuum = np.ones(N)
    slab = np.ones(N)
    slab[500:750] = 4.0
    rows = []

    for period in PERIODS:
        incident_trace, vacuum_trans_trace = run(vacuum, period)
        slab_ref_trace, slab_trans_trace = run(slab, period)
        reflected_trace = slab_ref_trace - incident_trace

        incident = integral_square(incident_trace, WINDOWS["incident"])
        reflected = integral_square(reflected_trace, WINDOWS["reflected"])
        transmitted = integral_square(
            slab_trans_trace, WINDOWS["transmitted_slab"]
        )
        vacuum_transmitted = integral_square(
            vacuum_trans_trace, WINDOWS["transmitted_vacuum"]
        )
        rows.append({
            "period_steps": period,
            "incident_probe_E2_integral": incident,
            "reflected_probe_E2_integral": reflected,
            "slab_transmitted_probe_E2_integral": transmitted,
            "vacuum_transmitted_probe_E2_integral": vacuum_transmitted,
            "reflected_to_incident_E2_ratio": reflected / incident,
            "slab_to_vacuum_transmitted_E2_ratio": transmitted / vacuum_transmitted,
        })

    with open("omega_light_001_summary.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
