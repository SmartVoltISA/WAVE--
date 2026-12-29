#!/usr/bin/env python3
"""OMEGA-LIGHT-002: 1-D Yee-FDTD validation against Fresnel and slab theory."""
import csv
import json
import numpy as np

L = 3000.0
XSRC, XLEFT, XRIGHT = 1000.0, 1250.0, 1800.0
F0 = 0.05
DXS = (1.0, 0.5, 0.25)
COURANTS = (0.5, 0.25)

def simulate(eps_profile, dx, courant, sigma_t=80.0, t0=500.0, t_end=2400.0, offset=0.0, domain_length=L):
    ncell = int(round(domain_length / dx)) + 1
    dt = courant * dx
    x = np.arange(ncell) * dx
    eps = np.ones(ncell) * eps_profile if np.isscalar(eps_profile) else eps_profile(x)
    e = np.zeros(ncell)
    h = np.zeros(ncell - 1)
    h_prev = h.copy()
    source = int(round((XSRC + offset) / dx))
    left = int(round((XLEFT + offset) / dx))
    right = int(round((XRIGHT + offset) / dx))
    steps = int(round(t_end / dt))
    traces = np.zeros((steps, 4))
    mur = (courant - 1.0) / (courant + 1.0)

    for k in range(steps):
        h -= dt / dx * (e[1:] - e[:-1])
        old_e0, old_e1 = e[0], e[1]
        old_en, old_enm1 = e[-1], e[-2]
        e[1:-1] -= (dt / dx) / eps[1:-1] * (h[1:] - h[:-1])
        e[0] = old_e1 + mur * (e[1] - old_e0)
        e[-1] = old_enm1 + mur * (e[-2] - old_en)
        time = (k + 1) * dt
        source_value = np.exp(-0.5 * ((time - t0) / sigma_t) ** 2) * np.sin(2.0 * np.pi * F0 * (time - t0))
        e[source] += source_value
        h_centered = 0.5 * (h_prev + h)
        traces[k] = (e[left], 0.5 * (h_centered[left - 1] + h_centered[left]),
                     e[right], 0.5 * (h_centered[right - 1] + h_centered[right]))
        h_prev = h.copy()

    times = np.arange(1, steps + 1) * dt
    return times, traces

def integrate_directional_flux(times, e, h, start, stop, impedance=1.0, direction="forward"):
    amplitude = 0.5 * (e + impedance * h) if direction == "forward" else 0.5 * (e - impedance * h)
    mask = (times >= start) & (times <= stop)
    return float(np.trapezoid(amplitude[mask] ** 2 / impedance, times[mask]))

def measure_interface(dx, courant, keep_trace=False, offset=0.0, domain_length=L):
    interface_eps = lambda x: np.where(x >= 1400.0 + offset, 4.0, 1.0)
    tv, vac = simulate(1.0, dx, courant, offset=offset, domain_length=domain_length)
    ti, mat = simulate(interface_eps, dx, courant, offset=offset, domain_length=domain_length)
    incident = integrate_directional_flux(tv, vac[:,0], vac[:,1], 450, 1050)
    reflected = integrate_directional_flux(ti, mat[:,0], mat[:,1], 750, 1400, direction="backward")
    transmitted = integrate_directional_flux(ti, mat[:,2], mat[:,3], 1100, 2100, impedance=0.5)
    vacuum_reflected = integrate_directional_flux(tv, vac[:,0], vac[:,1], 750, 1400, direction="backward")
    row = {"case":"single_interface","dx":dx,"courant":courant,"R_measured":reflected/incident,
           "T_measured":transmitted/incident,"closure":(reflected+transmitted)/incident,
           "vacuum_R_control":vacuum_reflected/incident,"R_analytic":1/9,"T_analytic":8/9}
    return row, (tv,vac,ti,mat) if keep_trace else None

def measure_slab(dx, courant, keep_trace=False, offset=0.0, domain_length=L):
    thickness = 7.5
    slab_eps = lambda x: np.where((x >= 1400.0+offset) & (x < 1400.0+offset+thickness), 4.0, 1.0)
    tv, vac = simulate(1.0, dx, courant, sigma_t=200.0, offset=offset, domain_length=domain_length)
    ts, slab = simulate(slab_eps, dx, courant, sigma_t=200.0, offset=offset, domain_length=domain_length)
    incident = integrate_directional_flux(tv, vac[:,0], vac[:,1], 100, 1450)
    reflected = integrate_directional_flux(ts, slab[:,0], slab[:,1], 400, 1900, direction="backward")
    transmitted = integrate_directional_flux(ts, slab[:,2], slab[:,3], 600, 2400)
    n = 2.0
    r01 = (1.0-n)/(1.0+n)
    delta = 2.0*np.pi*F0*n*thickness
    r_power = (4*r01**2*np.sin(delta)**2)/((1-r01**2)**2+4*r01**2*np.sin(delta)**2)
    row = {"case":"finite_slab","dx":dx,"courant":courant,"R_measured":reflected/incident,
           "T_measured":transmitted/incident,"closure":(reflected+transmitted)/incident,
           "vacuum_R_control":"","R_analytic":r_power,"T_analytic":1-r_power}
    return row, (tv,vac,ts,slab) if keep_trace else None

def main():
    rows, finest_traces = [], []
    for courant in COURANTS:
        for dx in DXS:
            row, traces = measure_interface(dx,courant,keep_trace=(dx==0.25)); rows.append(row)
            if traces: finest_traces.append(("interface",courant,traces))
            row, traces = measure_slab(dx,courant,keep_trace=(dx==0.25)); rows.append(row)
            if traces: finest_traces.append(("slab",courant,traces))
    with open("omega_light_002_summary.csv","w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    with open("omega_light_002_finest_raw_traces.csv","w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f); writer.writerow(["case","courant","run","time","E_left","H_left","E_right","H_right"])
        for case,courant,traces in finest_traces:
            for run_name,(times,values) in zip(("vacuum_reference","material"),(traces[0:2],traces[2:4])):
                for time,vals in zip(times[::8],values[::8]):
                    writer.writerow([case,courant,run_name,f"{time:.8g}",*[f"{v:.10g}" for v in vals]])
    domain_rows=[]
    for kind,fn in (("single_interface",measure_interface),("finite_slab",measure_slab)):
        base=next(r for r in rows if r["case"]==kind and r["dx"]==0.25 and r["courant"]==0.5)
        shifted=fn(0.25,0.5,offset=500.0,domain_length=4000.0)[0]
        domain_rows.append({"case":kind,"baseline_R":base["R_measured"],"larger_domain_R":shifted["R_measured"],
          "delta_R":shifted["R_measured"]-base["R_measured"],"baseline_T":base["T_measured"],
          "larger_domain_T":shifted["T_measured"],"delta_T":shifted["T_measured"]-base["T_measured"],
          "baseline_closure":base["closure"],"larger_domain_closure":shifted["closure"]})
    with open("omega_light_002_domain_control.json","w",encoding="utf-8") as f: json.dump(domain_rows,f,indent=2)
    print(json.dumps({"grid_results":rows,"domain_control":domain_rows},indent=2))

if __name__=="__main__":
    main()
