# Ω-LIGHT-007 — execution note: explicit ADE amplification diagnostic

**Date:** 2026-12-30  
**Status:** INCOMPLETE — diagnostic only; preregistered energy comparison not passed.

## Why this is not a full execution
The preregistration requires an exact or modified discrete energy identity to be derived before the periodic energy run. That derivation has not yet been completed. Rather than label an energy test as valid without a scheme-consistent stored-energy functional, this commit records a narrower Fourier-mode amplification diagnostic and preserves the outstanding requirement.

## Implemented recurrence
The diagnostic linearizes the explicit update used by Ω-LIGHT-004 on a periodic homogeneous grid. The state is
`[E^n, H^{n-1/2}, P^n, P^{n-1}]`, with `D^n=ε∞E^n+P^n`. It uses the Ω-LIGHT-004 centered Lorentz ADE coefficients and Yee spatial difference/adjoint pair. For each fixed Fourier mode, it constructs the 4×4 amplification matrix and calculates its eigenvalues.

## Fixed test parameters
- ε∞=1.5, Δε=2.5, f₀=0.12.
- Courant number S=0.25.
- Fourier mode m=1.
- N=32,64,128 with Δx=2,1,0.5 respectively; Δt=SΔx.
- γ=0 and γ=2π·0.025.
- Six cases total.

## Results
The largest eigenvalue moduli were:

| N | Δx | γ | max |λ| |
|---:|---:|---:|---:|
| 32 | 2.0 | 0 | 1.0000000000000002 |
| 32 | 2.0 | 0.1570796 | 0.9998962539769265 |
| 64 | 1.0 | 0 | 1.0000000000000013 |
| 64 | 1.0 | 0.1570796 | 0.9999480003842137 |
| 128 | 0.5 | 0 | 1.0000000000000013 |
| 128 | 0.5 | 0.1570796 | 0.9999739841774477 |

For this one Fourier mode and these parameter values, the lossless eigenvalues lie on the unit circle to floating-point precision; the damped eigenvalues have modulus below one. This is a bounded-mode stability indication, not proof of stability for all modes, grids, or parameter values.

## Decision
- **Limited finding:** no growing eigenmode was observed in the six tested single-mode cases.
- **Not established:** exact discrete energy conservation/dissipation for the explicit ADE recurrence; global energy closure; all-mode stability; open-boundary source/flux balance; spectral R/T comparison.
- **Preregistered acceptance:** NOT EVALUATED. Ω-LIGHT-007 remains incomplete and must not be marked PASS.

## Next required work
Derive the exact scheme-consistent discrete energy for the explicit recurrence, including the staggered H term and ADE oscillator storage/cross terms. Then test the identity over multiple Fourier modes and full periodic time histories. Only after that proceed to source work, boundary Poynting flux, and the slab R/T comparison.
