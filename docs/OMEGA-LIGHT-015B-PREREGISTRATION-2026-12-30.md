# Ω-LIGHT-015B — preregistration for confirmatory interface scattering

**Date:** 2026-12-30  
**Purpose:** resolve the finite-window scattering-estimator bias found in Ω-LIGHT-015.

## Hypothesis

The local heterogeneous Maxwell–Lorentz split converges to the continuum Fresnel reflection/transmission coefficients when the incident spectrum is narrow enough, probe propagation is correctly de-embedded, and numerical/interface bias is independently bounded.

## Null hypothesis

The apparent Fresnel agreement in Ω-LIGHT-015 is explained by finite-window projection bias, discrete interface impedance, or periodic-boundary contamination; refinement does not produce stable convergence to the continuum coefficients.

## Required controls

1. Homogeneous vacuum propagation control with the same pulse, grid, probes, and time windows.
2. Larger-domain control that moves the periodic wrap interface beyond the full observation window.
3. Two or more pulse widths at fixed carrier, and at least three carrier frequencies.
4. Independent estimates from directional Poynting flux and complex-frequency demodulation.
5. A discrete-frequency reference for the exact local split, in addition to continuum Fresnel.

## Metrics and provisional acceptance criteria

- Modified-energy residual: |relative residual| ≤ 1e-10.
- One-step energy residual: ≤ 1e-11 in absolute normalized energy units.
- Reflection and transmission errors against continuum Fresnel: each ≤ 0.01 on the finest two grids, with a decreasing or statistically stable refinement trend.
- Directional-flux and demodulated estimates must agree within 0.01.
- Vacuum-control spurious reflection ≤ 0.001.
- No PASS if periodic wrap contamination or de-embedding uncertainty is not bounded.

## Fixed physical parameters

Initial baseline: ε∞=1.5, Δε=2.5, f_res=0.12, vacuum incidence, γ∈{0, 2π·0.005}. The next run may add carrier frequencies, but must declare them before execution.

## Status

This preregistration is written after the Ω-LIGHT-015 exploratory pilot and is prospective for Ω-LIGHT-015B only. It does not retroactively preregister Ω-LIGHT-015.
