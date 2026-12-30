#!/usr/bin/env python3
"""Ω-LIGHT-015B vacuum propagation and periodic-domain control.

The Maxwell propagation is the local nearest-neighbour shear split. The
initial right-going pulse is prepared using the Fourier eigenvectors of the
actual vacuum split. The reverse characteristic at a probe estimates spurious
backward content in a homogeneous vacuum control.
"""
import csv
import numpy as np

F0 = 0.06
SIGMA = 18.0
X0 = 80.0
PROBE = 220.0
T_END = 300.0
DX_VALUES = (1.0, 0.5, 0.25)
LENGTHS = (512.0, 1024.0)


def run_case(dx, length):
    dt = 0.1 * dx
    n = int(round(length / dx))
    x = np.arange(n) * dx
    h = dt / 2.0
    e = np.exp(-((x - X0) / SIGMA) ** 2) * np.cos(2.0 * np.pi * F0 * (x - X0))

    # Initialize the right-going eigenbranch of the exact discrete split.
    q = 2.0 * np.pi * np.fft.fftfreq(n)
    ratios = np.zeros(n, dtype=complex)
    for i, qi in enumerate(q):
        if abs(qi) < 1e-12:
            continue
        s = np.sin(qi / 2.0)
        a = np.array([[1.0, -1j * h * s / dx], [0.0, 1.0]], complex)
        b = np.array([[1.0, 0.0], [-2j * h * s / dx, 1.0]], complex)
        values, vectors = np.linalg.eig(a @ b @ a)
        candidates = [j for j, value in enumerate(values)
                      if np.angle(value) * np.sign(qi) < 0]
        j = candidates[0] if candidates else 0
        ratios[i] = vectors[1, j] / vectors[0, j] * np.exp(1j * qi / 2.0)
    magnetic = np.fft.ifft(np.fft.fft(e) * ratios).real

    probe = int(round(PROBE / dx))
    steps = int(round(T_END / dt))
    times = np.arange(1, steps + 1) * dt
    forward_char = np.empty(steps)
    backward_char = np.empty(steps)

    for k in range(steps):
        e = e - (h / 2.0) * (magnetic - np.roll(magnetic, 1)) / dx
        magnetic = magnetic - h * (np.roll(e, -1) - e) / dx
        e = e - (h / 2.0) * (magnetic - np.roll(magnetic, 1)) / dx
        magnetic = magnetic - h * (np.roll(e, -1) - e) / dx
        e = e - (h / 2.0) * (magnetic - np.roll(magnetic, 1)) / dx
        forward_char[k] = (e[probe] + magnetic[probe]) / 2.0
        backward_char[k] = (e[probe] - magnetic[probe]) / 2.0

    def carrier_amplitude(trace, lo, hi):
        mask = (times >= lo) & (times <= hi)
        center = (lo + hi) / 2.0
        window = np.exp(-0.5 * ((times[mask] - center) / 24.0) ** 2)
        return abs(np.sum(trace[mask] * window
                          * np.exp(2j * np.pi * F0 * times[mask])))

    incident = carrier_amplitude(forward_char, 100.0, 180.0)
    reverse_residual = carrier_amplitude(backward_char, 180.0, 280.0)
    return {
        "length": length, "dx": dx, "dt": dt, "N": n,
        "incident_forward_characteristic_amplitude": incident,
        "late_backward_characteristic_amplitude": reverse_residual,
        "spurious_backward_power_ratio": (reverse_residual / incident) ** 2,
        "observation_end": T_END,
    }


def main():
    rows = [run_case(dx, length) for length in LENGTHS for dx in DX_VALUES]
    with open("omega_light_015b_vacuum_controls.csv", "w", newline="",
              encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
