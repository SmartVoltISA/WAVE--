#!/usr/bin/env python3
"""Ω-LIGHT-008C-B: open-domain Lorentz ADE interface scattering.

A 1-D staggered Yee grid with centered Lorentz ADE and matched-conductivity
sponge layers. The sponge is an absorber, not a formally derived CPML.
Directional spectral amplitudes are extracted at fixed probes and compared
against the discrete-frequency interface impedance of the same ADE/Yee scheme.
For lossy runs, propagation attenuation between probes and interface is
analytically de-embedded using the discrete complex wavenumber.
"""
import csv
import numpy as np

def material(eps_inf, delta_eps, f, gamma, dt, dx, f0=0.12):
    w0, w = 2*np.pi*f0, 2*np.pi*f
    chi = delta_eps*w0*w0 / (
        w0*w0 - 4*np.sin(w*dt/2)**2/dt**2
        - 1j*gamma*np.sin(w*dt)/dt
    )
    eps = eps_inf + chi
    k = 2/dx*np.arcsin(np.sin(w*dt/2)*dx/dt*np.sqrt(eps))
    z = 1/(np.sqrt(eps)*np.cos(k*dx/2))
    return eps, k, z

def run_case(gamma=0.0, dx=1.0, dt=0.25, N=1400, thickness=100.0,
             T_end=3000.0, frequency=0.04, pulse_width=60.0,
             sigma_max=0.12, interface=600.0, source_x=300.0,
             probe_left=480.0, probe_right=720.0):
    x = np.arange(N)*dx
    eps_inf = np.where(x < interface, 1.5, 2.0)
    delta_eps = np.where(x < interface, 2.5, 1.2)
    E = np.zeros(N); H = np.zeros(N-1)
    P = np.zeros(N); Pm = np.zeros(N)
    sigma_e = np.zeros(N); sigma_h = np.zeros(N-1)
    cells = thickness/dx
    for i in range(N):
        d = min(i, N-1-i)
        if d < cells:
            sigma_e[i] = sigma_max*((cells-d)/cells)**3
    for i in range(N-1):
        d = min(i+0.5, N-1-(i+0.5))
        if d < cells:
            sigma_h[i] = sigma_max*((cells-d)/cells)**3
    w0 = 2*np.pi*0.12
    a = (1-gamma*dt/2)/(1+gamma*dt/2)
    b = delta_eps*w0*w0*dt*dt/(1+gamma*dt/2)
    c = (2-w0*w0*dt*dt)/(1+gamma*dt/2)
    damp_e = np.exp(-sigma_e*dt/2)
    damp_h = np.exp(-sigma_h*dt)
    source = round(source_x/dx)
    left = round(probe_left/dx)
    right = round(probe_right/dx)
    steps = round(T_end/dt)
    trace = np.zeros((steps, 5))
    omega = 2*np.pi*frequency
    for n in range(steps):
        t = n*dt
        H -= dt/dx*(E[1:]-E[:-1])
        E *= damp_e; P *= damp_e; Pm *= damp_e
        D = eps_inf*E + P
        D[1:-1] -= dt/dx*(H[1:]-H[:-1])
        D[source] += dt*0.02*np.exp(-0.5*((t-100.0)/pulse_width)**2)*np.cos(omega*(t-100.0))
        Pn = c*P - a*Pm + b*E
        E = (D-Pn)/eps_inf
        Pm, P = P, Pn
        E *= damp_e; P *= damp_e; Pm *= damp_e
        H *= damp_h
        trace[n] = (t+dt, E[left], 0.5*(H[left-1]+H[left]),
                    E[right], 0.5*(H[right-1]+H[right]))
    time = trace[:, 0]
    _, kL, zL = material(1.5, 2.5, frequency, gamma, dt, dx)
    _, kR, zR = material(2.0, 1.2, frequency, gamma, dt, dx)
    def group_velocity(ei, de):
        h = 1e-5
        kp = material(ei, de, frequency+h, gamma, dt, dx)[1].real
        km = material(ei, de, frequency-h, gamma, dt, dx)[1].real
        return 2*np.pi/((kp-km)/(2*h))
    vgL, vgR = group_velocity(1.5, 2.5), group_velocity(2.0, 1.2)
    t_inc = 100.0 + (probe_left-source_x)/vgL
    t_ref_time = 100.0 + (2*(interface-source_x)-(probe_left-source_x))/vgL
    t_trans = 100.0 + (interface-source_x)/vgL + (probe_right-interface)/vgR
    def spectrum(column, center):
        mask = (time >= center-220.0) & (time <= center+220.0)
        return np.sum(trace[mask, column]*np.exp(-2j*np.pi*frequency*time[mask]))
    Ei, Hi = spectrum(1, t_inc), spectrum(2, t_inc)
    Er, Hr = spectrum(1, t_ref_time), spectrum(2, t_ref_time)
    Et, Ht = spectrum(3, t_trans), spectrum(4, t_trans)
    F_inc = 0.5*(Ei+zL*Hi)
    B_ref = 0.5*(Er-zL*Hr)
    F_trans = 0.5*(Et+zR*Ht)
    YL, YR = np.real(1/zL), np.real(1/zR)
    R_meas = abs(B_ref)**2*YL/(abs(F_inc)**2*YL)
    T_probe = abs(F_trans)**2*YR/(abs(F_inc)**2*YL)
    dL, dR = interface-probe_left, probe_right-interface
    attenuation_power = np.exp(-2*(kL.imag*dL+kR.imag*dR))
    T_deembedded = T_probe/attenuation_power
    r_ref = (zR-zL)/(zR+zL)
    t_amp_ref = 2*zR/(zR+zL)
    R_ref = abs(r_ref)**2
    T_ref = abs(t_amp_ref)**2*YR/YL
    return {
        "gamma": gamma, "N": N, "dx": dx, "dt": dt,
        "T_end": T_end, "absorber_thickness": thickness,
        "sigma_max": sigma_max, "frequency": frequency,
        "R_measured": R_meas, "T_probe_un_deembedded": T_probe,
        "T_deembedded": T_deembedded, "R_reference_discrete": R_ref,
        "T_reference_discrete": T_ref, "R_abs_error": abs(R_meas-R_ref),
        "T_abs_error": abs(T_deembedded-T_ref),
        "R_plus_T_deembedded": R_meas+T_deembedded,
        "attenuation_power_probe_to_interface": attenuation_power,
        "k_left_imag": kL.imag, "k_right_imag": kR.imag,
        "incident_center": t_inc, "reflected_center": t_ref_time,
        "transmitted_center": t_trans
    }

def continuum_reference(frequency, gamma):
    """Continuum Lorentz/Fresnel reference, independent of Yee dispersion."""
    w0, w = 2*np.pi*0.12, 2*np.pi*frequency
    eps_l = 1.5 + 2.5*w0*w0/(w0*w0-w*w-1j*gamma*w)
    eps_r = 2.0 + 1.2*w0*w0/(w0*w0-w*w-1j*gamma*w)
    z_l, z_r = 1/np.sqrt(eps_l), 1/np.sqrt(eps_r)
    r = (z_r-z_l)/(z_r+z_l)
    t = 2*z_r/(z_r+z_l)
    R = abs(r)**2
    T = np.real(1/z_r)/np.real(1/z_l)*abs(t)**2
    return float(R), float(T)

def main():
    rows = []
    frequencies = [0.025, 0.030, 0.035, 0.040, 0.045, 0.050, 0.055, 0.060]
    for gamma in (0.0, 0.01):
        for frequency in frequencies:
            row = run_case(gamma=gamma, frequency=frequency, T_end=3000.0)
            R_cont, T_cont = continuum_reference(frequency, gamma)
            row["R_reference_continuum"] = R_cont
            row["T_reference_continuum"] = T_cont
            row["R_abs_error_continuum"] = abs(row["R_measured"]-R_cont)
            row["T_abs_error_continuum"] = abs(row["T_deembedded"]-T_cont)
            row["A_interface_diagnostic"] = 1.0-row["R_measured"]-row["T_deembedded"]
            rows.append(row)
    with open("omega_light_008c_c_spectral_sweep.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(row)

if __name__ == "__main__":
    main()
