# Ω-LIGHT-003 — Lorentz dielectric spectral baseline

**Date:** 2026-12-30  
**Status:** EXPLORATORY ANALYTIC BASELINE — NOT A TIME-DOMAIN VALIDATION

## Purpose
Explore how a dispersive, lossy dielectric slab changes reflection, transmission and inferred absorption with frequency and thickness. This is a frequency-domain transfer-matrix calculation, not an FDTD/ADE simulation.

## Model
Normalized units: c = ε₀ = μ₀ = 1; vacuum on both sides; normal incidence.
The slab permittivity follows a single Lorentz oscillator:
ε(ω) = ε∞ + Δε ω₀² / (ω₀² − ω² − iγω),
with ε∞=1.5, Δε=2.5, f₀=0.12 and damping frequency γ/(2π)=0.025.
Frequencies: 80 evenly spaced points from 0.025 to 0.22. Slab thicknesses: 5, 10 and 20 normalized length units. Total: 240 cases.

## Results
| Thickness | R min–max | T min–max | A min–max | Max closure error |
|---:|---:|---:|---:|---:|
| 5 | 0.00538–0.55402 | 1.59e-9–0.79255 | 0.03520–0.84365 | 1.11e-16 |
| 10 | 0.00205–0.55402 | 3.38e-18–0.89035 | 0.10761–0.93142 | 1.11e-16 |
| 20 | 0.00730–0.55402 | 1.53e-35–0.79344 | 0.19649–0.96153 | 1.11e-16 |

A lossless control (γ=0, thickness 10) produced max |A| = 8.88e-16 over the sweep.

## Critical interpretation
- The complex permittivity produces frequency-dependent refractive index and attenuation in this model.
- Transmission can become extremely small near strongly attenuating/resonant regions.
- The lossless control gives A numerically zero.
- **Important limitation:** A was defined as 1−R−T. Therefore R+T+A=1 is an identity of the post-processing definition, not an independent energy-conservation test. The nonnegative A values are consistent with a passive material for the tested parameter set, but do not independently validate a time-domain energy balance.
- These are model calculations, not measured material data. The Lorentz parameters are illustrative and must not be attributed to a real material.

## Decision
**EXPLORATORY BASELINE ESTABLISHED.** This supports the internal consistency of the frequency-domain slab calculation only. It does not validate an ADE-FDTD solver or establish a new Ω physical law.

## Next step
Ω-LIGHT-004 should preregister and implement a time-domain Lorentz ADE-FDTD model. It must compare Fourier-domain R/T against this baseline, test a lossless control, and independently track field energy plus material polarization/dissipation. Do not use the identity A=1−R−T as the sole energy-balance proof.
