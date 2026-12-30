# Ω-LIGHT-008C — preregistration: open-domain dispersive interface scattering

**Date:** 2026-12-30  
**Status:** PREREGISTERED — NOT EXECUTED

## Objective
Replace the periodic pulse test with a true open-domain Lorentz-dispersive interface solver and validate both lossless and damped scattering.

## Required design
- 1-D Yee-staggered Maxwell grid with a documented PML or independently validated absorbing boundary.
- Lorentz ADE/material update with a derived discrete energy/dissipation account.
- Incident source work measured explicitly.
- Probe placement and material attenuation correction fixed before execution.
- Frequency-resolved directional Poynting flux, using complex dispersive impedance and time-stagger correction.
- Compare with frequency-resolved Fresnel/transfer-matrix reference.

## Acceptance
- Lossless R/T errors ≤0.03 on accepted frequencies and R+T closure ≤0.02.
- Damped energy residual ≤0.02 of injected energy after source work, outgoing flux and Lorentz dissipation are included.
- Damped R(f), T(f) errors ≤0.03 where the incident spectrum is sufficiently above the noise floor.
- Vacuum and domain-size controls pass.
- All deviations and failed runs retained.

## Scope
This validates only the specified 1-D numerical implementation. It is not a new physical law or a general Ω theory claim.
