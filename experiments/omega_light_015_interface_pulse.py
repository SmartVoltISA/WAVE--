#!/usr/bin/env python3
"""Ω-LIGHT-015 exploratory pulse/interface diagnostic.

Local nearest-neighbour Maxwell shear split + exact local Lorentz flow.
Finite-window carrier projections are exploratory scattering estimators, not
a replacement for a full directional-flux and spectral de-embedding audit.
"""
import csv
import numpy as np
import scipy.linalg as la
import scipy.signal as signal

LENGTH, INTERFACE = 512.0, 256.0
X0, X_LEFT, X_RIGHT = 80.0, 220.0, 260.0
F0, F_RESONANCE, SIGMA, T_END = 0.06, 0.12, 18.0, 300.0
DX_VALUES = (1.0, 0.5, 0.25)
GAMMAS = (0.0, 2.0 * np.pi * 0.005)

def run_case(dx, gamma):
    dt = 0.1 * dx
    ncell = int(round(LENGTH / dx))
    x = np.arange(ncell) * dx
    eps = np.where(x < INTERFACE, 1.0, 1.5)
    delta_eps = np.where(x < INTERFACE, 0.0, 2.5)
    w, w0, h = 2.0 * np.pi * F0, 2.0 * np.pi * F_RESONANCE, dt / 2.0
    E = np.exp(-((x - X0) / SIGMA) ** 2) * np.cos(w * (x - X0))

    # Right-going eigenvector initialization for the actual local Maxwell split.
    q = 2.0 * np.pi * np.fft.fftfreq(ncell)
    ratios = np.zeros(ncell, dtype=complex)
    for i, qi in enumerate(q):
        if abs(qi) < 1e-12:
            continue
        s = np.sin(qi / 2.0)
        A = np.array([[1.0, -1j * h * s / dx], [0.0, 1.0]], complex)
        B = np.array([[1.0, 0.0], [-2j * h * s / dx, 1.0]], complex)
        values, vectors = np.linalg.eig(A @ B @ A)
        candidates = [j for j, value in enumerate(values)
                      if np.angle(value) * np.sign(qi) < 0]
        j = candidates[0] if candidates else 0
        ratios[i] = vectors[1, j] / vectors[0, j] * np.exp(1j * qi / 2.0)
    H = np.fft.ifft(np.fft.fft(E) * ratios).real
    P, V = np.zeros(ncell), np.zeros(ncell)

    def energy(e, magnetic, p, v):
        gt_h = (np.roll(magnetic, 1) - magnetic) / dx
        oscillator = np.where(
            delta_eps > 0.0,
            p * p / np.maximum(delta_eps, 1e-30)
            + v * v / (np.maximum(delta_eps, 1e-30) * w0 * w0), 0.0)
        return 0.5 * dx * (
            np.sum(eps * e * e) + np.sum(oscillator)
            + np.sum(magnetic * magnetic - (h * h / 4.0) * gt_h * gt_h / eps))

    matrices = [
        np.array([[0.0, 0.0, -1.0 / ep], [0.0, 0.0, 1.0],
                  [de * w0 * w0, -w0 * w0, -gamma]])
        for ep, de in ((1.0, 0.0), (1.5, 2.5))]
    propagators = [la.expm(dt * m) for m in matrices]
    nodes, weights = np.polynomial.legendre.leggauss(12)
    qprops = [[la.expm(dt * (node + 1.0) * m / 2.0) for m in matrices]
              for node in nodes]
    vacuum, material = x < INTERFACE, x >= INTERFACE
    steps = int(round(T_END / dt))
    times = np.arange(1, steps + 1) * dt
    left_e, right_e = np.empty(steps), np.empty(steps)
    il, ir = int(round(X_LEFT / dx)), int(round(X_RIGHT / dx))
    initial_energy, damping_loss, max_step = energy(E, H, P, V), 0.0, 0.0

    for step in range(steps):
        old_energy = energy(E, H, P, V)
        # M(dt/2): local E half-shear, H full-shear, E half-shear.
        E = E - (h / 2.0) * (H - np.roll(H, 1)) / (dx * eps)
        H = H - h * (np.roll(E, -1) - E) / dx
        E = E - (h / 2.0) * (H - np.roll(H, 1)) / (dx * eps)
        old_state = np.vstack((E, P, V))
        new_state = np.empty_like(old_state)
        new_state[:, vacuum] = propagators[0] @ old_state[:, vacuum]
        new_state[:, material] = propagators[1] @ old_state[:, material]
        E, P, V = new_state
        step_loss = 0.0
        if gamma:
            for qi, weight in enumerate(weights):
                vq = (qprops[qi][1] @ old_state[:, material])[2]
                step_loss += (dt * weight / 2.0 * dx
                              * np.sum(gamma * vq * vq / (2.5 * w0 * w0)))
        damping_loss += step_loss
        E = E - (h / 2.0) * (H - np.roll(H, 1)) / (dx * eps)
        H = H - h * (np.roll(E, -1) - E) / dx
        E = E - (h / 2.0) * (H - np.roll(H, 1)) / (dx * eps)
        max_step = max(max_step, abs(energy(E, H, P, V) - old_energy + step_loss))
        left_e[step], right_e[step] = E[il], E[ir]

    final_energy = energy(E, H, P, V)
    def peak(trace, lo, hi):
        mask = (times >= lo) & (times <= hi)
        return times[mask][np.argmax(np.abs(signal.hilbert(trace[mask])))]
    ti, tr, tt = peak(left_e, 20.0, 180.0), peak(left_e, 180.0, 320.0), peak(right_e, 100.0, 320.0)
    def amplitude(trace, center):
        win = np.exp(-0.5 * ((times - center) / 24.0) ** 2)
        return abs(np.sum(trace * win * np.exp(1j * w * times)))
    ai, ar, at = amplitude(left_e, ti), amplitude(left_e, tr), amplitude(right_e, tt)

    eps_complex = 1.5 + 2.5 * w0 * w0 / (w0 * w0 - w * w - 1j * gamma * w)
    index = np.sqrt(eps_complex)
    fresnel_r, fresnel_t = (1.0 - index) / (1.0 + index), 2.0 / (1.0 + index)
    r_ref, t_ref = abs(fresnel_r) ** 2, index.real * abs(fresnel_t) ** 2
    r_meas = (ar / ai) ** 2
    t_meas = ((at / ai) ** 2 * index.real
              * np.exp(2.0 * w * index.imag * (X_RIGHT - INTERFACE)))
    return {
        "dx": dx, "dt": dt, "gamma": gamma, "N": ncell,
        "incident_peak_time": ti, "reflected_peak_time": tr, "transmitted_peak_time": tt,
        "R_measured_carrier_window": r_meas, "T_measured_carrier_window_deembedded": t_meas,
        "R_fresnel_reference": r_ref, "T_fresnel_reference": t_ref,
        "R_absolute_error": abs(r_meas - r_ref), "T_absolute_error": abs(t_meas - t_ref),
        "initial_modified_energy": initial_energy, "final_modified_energy": final_energy,
        "Lorentz_damping_loss": damping_loss,
        "relative_global_energy_residual": (final_energy + damping_loss - initial_energy) / initial_energy,
        "max_absolute_one_step_energy_residual": max_step,
        "damping_loss_fraction": damping_loss / initial_energy, "R_plus_T_measured": r_meas + t_meas,
    }

def main():
    rows = [run_case(dx, gamma) for gamma in GAMMAS for dx in DX_VALUES]
    with open("omega_light_015_interface_pulse.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(row)

if __name__ == "__main__":
    main()
