# Ω-LIGHT-007 — preregistration: compare explicit leapfrog ADE with energy-compatible midpoint reference

**Date:** 2026-12-30  
**Status:** PREREGISTERED — NOT EXECUTED

## Objective
Determine whether the explicit leapfrog Yee/ADE solver used in Ω-LIGHT-004 satisfies a discrete energy law, and whether a compatible modification can retain spectral accuracy while closing the energy balance.

## Fixed comparison
- Reference: Ω-LIGHT-006 staggered spatial grid with implicit midpoint time integration.
- Candidate: explicit leapfrog Yee/ADE recurrence from Ω-LIGHT-004, retained unchanged as baseline.
- Material: ε∞=1.5, Δε=2.5, f₀=0.12; γ=0 and γ=2π·0.025.
- Periodic no-source tests first; open-boundary slab/source tests only after periodic identities are understood.
- Grid refinements: Δx=1,0.5,0.25 with Courant values selected to satisfy stability and recorded before execution.

## Required measurements
- Field energy on the actual Yee staggering.
- Oscillator storage using the correct ADE time levels.
- Damping loss using the scheme-consistent midpoint velocity.
- Source work and boundary Poynting flux for open-domain tests.
- Per-step and cumulative global residual.
- Spectral R/T against the Lorentz transfer-matrix baseline.

## Acceptance
- Derive the exact or modified discrete energy identity from the implemented recurrence before running.
- Lossless periodic control: relative energy drift ≤1e−8 over the fixed run.
- Damped periodic control: relative global energy residual ≤1e−8.
- Open-boundary residual ≤0.03 of injected energy after source work and outgoing flux are included.
- Finest-grid spectral R/T absolute errors ≤0.03 at accepted frequencies.
- Preserve all failed runs and deviations.

## Decision
PASS only if periodic energy and open-boundary/spectral criteria pass. PARTIAL SUPPORT if periodic identity passes but open-boundary or spectral tests remain. NOT SUPPORTED if energy drift, negative damping, or nonconvergence persists.

## Scope
This test validates only the specified numerical schemes and configurations. It is not a claim of a universal Ω law.


## Execution note — 2026-12-30
A limited periodic Fourier-mode amplification diagnostic was committed separately. It found no growing eigenmode for the single tested mode m=1 across the six registered grid/damping combinations. This does **not** satisfy the required energy-identity derivation or periodic energy acceptance criteria. The preregistered comparison remains INCOMPLETE; no PASS is claimed. See `docs/OMEGA-LIGHT-007-EXECUTION-NOTE-2026-12-30.md` and `experiments/omega_light_007_amplification.csv`.
