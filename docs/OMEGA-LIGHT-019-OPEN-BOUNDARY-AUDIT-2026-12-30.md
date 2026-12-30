# Ω-LIGHT-019 — open-boundary sponge and heterogeneous Lorentz audit

**Date:** 2026-12-30  
**Status:** PARTIAL PASS — discrete energy closure and reduced boundary return demonstrated for the tested 1-D configuration.

## Objective

Test whether the implicit-midpoint Maxwell–Lorentz energy audit can separate Lorentz material damping from conductivity-sponge absorption while measuring residual reflected pulse flux at an approximate open boundary.

## Model and protocol

- 1-D domain L=256, N=256, Δx=1, final time 320.
- Initial Gaussian-modulated pulse centered at x=50, carrier f=0.04, envelope width 9.
- Material occupies 0.35L–0.65L with ε∞=1.5, Δε=2.5, Lorentz resonance f0=0.12.
- Damping γ=2π·0.025; a lossless material control is included.
- Conductivity sponge uses a cubic ramp with σmax=0.12 and thickness 30 or 50.
- Outer electric boundaries are PEC. The graded conductivity sponge is therefore an approximate open boundary, not a mathematically exact radiation boundary or CPML.
- Implicit midpoint advances the coupled Maxwell–Lorentz system.
- Directional probe flux uses E at the probe and H interpolated to the electric location; incident and returning windows are fixed at t=130–210 and t=210–320.

## Results

### Vacuum termination control

| Termination | Reflected / incident flux |
|---|---:|
| Hard PEC | 100.045% |
| Sponge thickness 30 | 2.6555% |
| Sponge thickness 50 | 0.2359% |

The thicker sponge reduced the measured return by about 91.1% relative to the 30-unit sponge and by about 99.76% relative to the hard-PEC return.

### Dispersive material + sponge

| Sponge thickness | Δt=0.1 | Δt=0.05 |
|---:|---:|---:|
| 30 | 0.05173% | 0.05145% |
| 50 | 0.001278% | 0.001268% |
| Hard PEC | 9.2277% | 9.2721% |

These are reflected-to-incident directional-flux ratios at the probe after the wave has crossed the lossy material. They are not material-interface Fresnel coefficients. The lossy material strongly attenuates the pulse before it reaches the probe.

### Energy audit

Across all 14 runs:
- Maximum absolute relative global energy residual: approximately 1.15×10⁻¹².
- Maximum one-step absolute residual: approximately 6.63×10⁻¹⁹.
- Lorentz damping and sponge conductivity losses were separately accumulated.
- Lossless material control had zero Lorentz dissipation and nonzero sponge dissipation.
- Vacuum hard-PEC control returned essentially all incident pulse flux.

For the damped material plus 50-unit sponge at Δt=0.05:
- initial energy: 6.07669×10⁻⁴;
- final stored energy: 1.33041×10⁻⁵;
- Lorentz dissipation: 3.78624×10⁻⁴;
- sponge dissipation: 2.15741×10⁻⁴;
- relative energy residual: 1.88×10⁻¹³.

## Interpretation

The discrete balance distinguishes Lorentz material loss from sponge absorption to near floating-point precision in this implicit-midpoint model. The conductivity sponge substantially suppresses the return from the outer PEC boundary. Increasing layer thickness from 30 to 50 improves the measured reflection by more than an order of magnitude.

## Limits and deviations

- This is a sponge-terminated PEC domain, not a true open boundary or CPML.
- The probe flux is a finite-window directional Poynting proxy; no independent frequency-domain de-embedding was performed.
- The lossy material attenuates the pulse before the probe, so measured return ratios are termination diagnostics, not interface scattering coefficients.
- Only one spatial resolution was tested; Δt was halved to check temporal stability.
- No production Yee-ADE comparison, multidimensional test, or broadband/frequency sweep is claimed.
- The runner is the exact script executed in the Python environment for the reported CSV.

## Decision

**PASS limited to the tested discrete energy audit and sponge-reflection reduction. Overall open-boundary validation remains PARTIAL.**

## Reproduction

Run:
python experiments/omega_light_019_open_boundary_audit.py
