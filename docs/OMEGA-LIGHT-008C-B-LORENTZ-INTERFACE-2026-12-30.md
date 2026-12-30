# Ω-LIGHT-008C-B — open-domain Lorentz interface scattering

**Date:** 2026-12-30  
**Status:** PARTIAL SUPPORT — LOSSLESS AND DAMPED SINGLE-FREQUENCY INTERFACE DIAGNOSTICS AGREE WITH DISCRETE REFERENCE; BROADBAND AND FULL ENERGY AUDIT REMAIN OPEN

## Objective

Extend the vacuum absorber smoke test (008C-A) to a single interface between two Lorentz-dispersive media in an open 1-D domain. Check whether a Yee-staggered Maxwell solver with centered Lorentz ADE reproduces the discrete-frequency interface coefficients, including a lossy case.

## Numerical model

- 1-D staggered Yee grid; E and polarization P at electric nodes, H at magnetic half-nodes.
- Centered Lorentz ADE:
  P'' + γP' + ω0²P = Δε ω0² E.
- Left medium: ε∞=1.5, Δε=2.5.
- Right medium: ε∞=2.0, Δε=1.2.
- Resonance f0=0.12; carrier f=0.04.
- Damping cases: γ=0 and γ=0.01.
- Matched-conductivity sponge layers at both ends (100 physical length in base grid; 200 cells when dx=0.5). This is an absorbing sponge, **not a formally derived CPML**.
- Source at x=300; interface x=600; probes at x=480 and x=720.
- Directional spectral amplitudes are extracted in fixed windows around predicted pulse-arrival times.
- The reference uses the discrete ADE susceptibility and discrete Yee dispersion/impedance, so the numerical scheme is compared against its own discrete-frequency plane-wave interface solution.

For γ>0, the transmitted probe flux is de-embedded for attenuation from the left probe to the interface and from the interface to the right probe using the discrete complex wavenumbers. This correction is model-dependent and is not an independent validation of the attenuation law.

## Results

| Case | R measured | R discrete ref. | T de-embedded | T discrete ref. | |R−Rref| | |T−Tref| |
|---|---:|---:|---:|---:|---:|---:|
| γ=0, dx=1, dt=.25 | 0.004505 | 0.003484 | 0.998013 | 0.996516 | 0.001021 | 0.001497 |
| γ=.01, dx=1, dt=.25 | 0.002966 | 0.003484 | 0.997103 | 0.996517 | 0.000518 | 0.000586 |
| γ=0, dx=1, dt=.125 | 0.004500 | 0.003484 | 0.997856 | 0.996516 | 0.001016 | 0.001340 |
| γ=0, dx=.5, dt=.125 | 0.004102 | 0.003856 | 0.996672 | 0.996144 | 0.000247 | 0.000528 |
| γ=.01, dx=1, dt=.125 | 0.002965 | 0.003484 | 0.997085 | 0.996517 | 0.000519 | 0.000569 |

The lossy base-grid probe transmission before attenuation correction is about 0.7213; the model-based propagation correction factor is about 0.7234, giving de-embedded T≈0.9971. This illustrates why raw probe flux is not the interface transmission coefficient in an absorbing medium.

For the lossless grid refinement dx: 1 → 0.5, the absolute R error decreases from about 0.00102 to 0.000247, and T error from about 0.00150 to 0.000528. Halving dt at fixed dx changes the measured coefficients only slightly.

The de-embedded R+T values range from about 1.0001 to 1.0025. Small non-closure is consistent with finite pulse windows, finite bandwidth, and probe decomposition error; it is not treated as exact energy conservation.

## Decision

**PARTIAL SUPPORT.** The open-domain Lorentz ADE implementation produces single-frequency lossless and damped interface diagnostics close to the discrete-frequency reference for the tested cases. The lossy transmission requires model-based attenuation de-embedding. Grid refinement improves the lossless comparison.

This does **not** establish:
1. a broadband frequency-resolved R(f), T(f), A(f) validation;
2. an independently verified CPML or boundary reflection level inside the dispersive material;
3. a complete source-work + outgoing-flux + material-dissipation global energy balance;
4. general stability or correctness for arbitrary material profiles, frequencies, or incidence conditions.

## Next experiment

Ω-LIGHT-008C-C should sweep a preregistered frequency band and compare the measured complex scattering amplitudes with an independently evaluated continuum transfer-matrix solution. It should include pulse bandwidth controls, vacuum and homogeneous-medium controls, domain-size/absorber-thickness controls, and an explicit source-work and total-energy audit. Retain the model-based de-embedding as a diagnostic, but do not use it as the only evidence for lossy transmission.
