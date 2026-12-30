# Ω-LIGHT-008B — preregistration: heterogeneous Lorentz interface scattering

**Date:** 2026-12-30  
**Status:** PREREGISTERED — NOT EXECUTED

## Objective
Test whether the heterogeneous energy-compatible split reference reproduces reflected and transmitted pulse energy at a single interface between two Lorentz dispersive dielectrics.

## Model
- 1-D transverse electromagnetic fields, normalized c=ε0=μ0=1.
- Left medium: ε∞=1.5, Δε=2.5; right medium: ε∞=2.0, Δε=1.2.
- Lorentz resonance f0=0.12 in both media.
- Damping cases: γ=0 and γ=2π·0.025.
- Incident narrowband Gaussian pulse; carrier frequencies chosen away from the exact material pole.
- Use a long domain with absorbing layers or a validated outgoing-wave treatment; do not use periodic wraparound during the measurement window.
- Compare against frequency-resolved Lorentz transfer-matrix coefficients, not a single carrier-frequency value alone.

## Required measurements
1. Incident, reflected, and transmitted directional Poynting flux.
2. Material dissipation integrated from γV²/(Δεω0²).
3. Global balance including source work and outgoing flux.
4. Frequency-resolved R(f), T(f), A(f), and pulse-integrated energy fractions.
5. Grid and time-step refinement.
6. Vacuum/no-interface control and domain-size control.

## Acceptance
- Lossless frequency-resolved R+T agrees with 1 within 0.02 on accepted frequencies.
- Finest-grid R(f), T(f) errors against transfer-matrix references ≤0.03.
- Damped balance residual ≤0.02 of incident energy after source work, outgoing flux and material loss are included.
- No negative material dissipation.
- Preserve all failed runs and numerical deviations.

## Scope
This is a numerical solver validation for the stated 1-D model, not a claim of a new physical law or a universal Ω mechanism.
