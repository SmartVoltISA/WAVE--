# Ω-LIGHT-015B — directional Poynting-flux interface diagnostic

**Date:** 2026-12-30  
**Status:** PARTIAL SUPPORT — not a confirmatory PASS.

## Scope

A follow-on numerical diagnostic was executed using an equivalent Python implementation of the Ω-LIGHT-015 local Maxwell-shear / exact local Lorentz split. The committed Ω-LIGHT-015 runner itself was not modified or executed as a new committed runner in this step. Results below must therefore be treated as an independently reproduced diagnostic, not as a CI or repository-runner result.

## Measurement

Both E and H were recorded at the left and right probes. H is staggered by half a spatial cell relative to E, so H was interpolated to the E-node using the average of adjacent magnetic samples before forming the time-domain flux S=E H.

The reflected flux was integrated in a ±30 time-unit window around the reflected characteristic peak at the left probe. The transmitted flux was integrated in a ±60 window around the transmitted peak at the right probe. The different windows are deliberate: a broad reflected window overlaps the incident pulse tail and corrupts the signed reflected-flux estimate. Transmission was de-embedded from the material probe to the interface using the monochromatic Lorentz attenuation factor at the carrier frequency.

The transmitted-side naive characteristic (E±H)/2 was not accepted as an independent check: it assumes the vacuum impedance and is not the correct directional decomposition in a dispersive material. A proper impedance-aware complex-frequency decomposition remains outstanding.

## Results

See `experiments/omega_light_015b_interface_flux_diagnostic.csv`.

For the lossless cases, refinement gives:
- R error: 0.028614 → 0.007703 → 0.003180.
- T error: 0.034094 → 0.004010 → 0.002628.
- Finest two grids meet the preregistered 0.01 continuum-Fresnel error threshold for both R and T.
- R+T is 0.994520, 1.003693, 1.005808; small finite-window / discretization deviations remain.

For damped cases:
- R error: 0.028588 → 0.007695 → 0.003174.
- De-embedded T error: 0.083679 → 0.026855 → 0.013870.
- Finest damped transmission does not meet the 0.01 threshold. The continuum monochromatic attenuation de-embedding is not yet sufficiently accurate for a finite-band pulse.

The modified-energy residual remains between approximately 2.5e-14 and 2.4e-13 in magnitude; normalized one-step residual is below 5e-16 in all six runs.

## Interpretation

The lossless pulse/interface result now has a substantially stronger independent flux measurement and shows second-order-like refinement toward the continuum Fresnel coefficients. The reflected flux estimate is stable under the narrow window; widening that window causes incident/reflected temporal overlap and must not be used.

This does not complete Ω-LIGHT-015B. The damped transmission criterion fails on the finest grid, and the pulse-frequency dependence of attenuation has not been de-embedded spectrally. The proper next step is complex demodulation of E and H at the transmitted probe, using the Lorentz impedance at the carrier, followed by a pulse-width and carrier-frequency sweep and a discrete-interface reference.

**Decision:** retain PARTIAL SUPPORT. No overall scattering PASS.
