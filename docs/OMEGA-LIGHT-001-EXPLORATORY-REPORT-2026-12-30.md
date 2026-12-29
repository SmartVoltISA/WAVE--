# Ω-LIGHT-001 — 1-D Maxwell/Yee dielectric-slab test

**Date:** 2026-12-30  
**Status:** EXPLORATORY COMPUTATIONAL TEST; limited diagnostics, not a complete energy-balance validation  
**Model:** 1-D transverse electromagnetic field, normalized units c=ε₀=μ₀=1  
**Implementation:** `experiments/omega_light_001.py`

## Question

What happens to a finite wave pulse when it encounters a dielectric slab, and how do the measured reflected and transmitted probe signals vary with pulse period?

## Model and numerical setup

- One-dimensional Yee-style staggered update for transverse electric and magnetic field components.
- 1,000 spatial cells; Δx=1; Δt=0.5.
- Vacuum background; dielectric slab from cells 500 through 749 with relative permittivity εᵣ=4.
- Relative permeability μᵣ=1; conductivity σ=0 in this first test.
- Gaussian-modulated sinusoidal soft source at cell 100.
- Electric-field probes at cells 350 and 900.
- First-order Mur absorbing boundary approximation.
- 3 pulse periods: 16, 24 and 40 time steps.
- 3,000 time steps per run.
- For each period, a vacuum reference and a dielectric-slab run use identical source parameters.

## Measurements

The reflected trace is estimated by subtracting the vacuum-reference probe trace from the slab-run reflection-side probe trace. The reported values are finite-window integrals of E² at probes.

These are **probe diagnostics**, not yet a complete electromagnetic energy balance. In particular, they are not interchangeable with total reflected/transmitted energy fractions without careful Poynting-flux integration and window validation.

| Period (steps) | Reflected / incident probe E² | Slab-transmitted / vacuum probe E² |
|---:|---:|---:|
| 16 | 0.3041 | 0.1670 |
| 24 | 0.1531 | 0.7085 |
| 40 | 0.1235 | 0.7926 |

## Preliminary observation

The measured probe ratios vary substantially with pulse period. This is consistent with frequency-dependent interference and propagation through a finite dielectric slab, but this initial run does not isolate those mechanisms conclusively. The short-period transmitted window may miss delayed energy, and the first-order boundary condition and source/probe separation introduce finite-domain effects.

## What this establishes

Only that a simple 1-D Maxwell-style numerical model produces different reflected/transmitted probe responses for different pulse periods in the presence of a dielectric slab.

It does **not** establish a new physical law, a universal Ω relation, or any claim about matter formation or consciousness.

## Required next validation

1. Replace probe E² ratios with Poynting-flux integration at both probes.
2. Validate the solver against analytic Fresnel / transfer-matrix predictions for a single interface and finite slab.
3. Increase domain size and test boundary-condition sensitivity.
4. Refine Δt and Δx and demonstrate convergence.
5. Add conductivity as a separately controlled material parameter.
6. Save full time traces and verify energy accounting, including energy stored in the slab.

## Decision

**PARTIAL / EXPLORATORY ONLY.** The test is a useful first physical-model implementation, but its current measurements are not sufficient for a quantitative reflection/transmission claim.
