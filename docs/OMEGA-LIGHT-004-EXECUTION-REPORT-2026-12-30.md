# Ω-LIGHT-004 — Lorentz ADE-FDTD execution report

**Date:** 2026-12-30  
**Status:** PARTIAL SUPPORT — spectral convergence observed; independent energy closure and lossless control not passed.

## Implementation
A 1-D Yee FDTD solver was coupled to a centered Lorentz auxiliary differential equation:
Pⁿ⁺¹ = aPⁿ + bPⁿ⁻¹ + cEⁿ, with D = ε∞E + P.
The slab uses ε∞=1.5, Δε=2.5, resonance f₀=0.12 and damping frequency γ/(2π)=0.025. The slab thickness is 10 normalized length units. Directional E/H Fourier amplitudes are used to estimate R and T; the H half-step is phase-corrected to the E time grid.

Spatial steps: 0.5, 0.25, 0.125. Courant number: 0.25. Five spectral points: 0.08, 0.10, 0.12, 0.14, 0.16. Total: 15 damped spectral comparisons.

## Results
| Δx | Mean |R error| | Maximum |R error| | Mean |T error| | Maximum |T error| |
|---:|---:|---:|---:|---:|
| 0.5 | 0.06790 | 0.14430 | 0.001982 | 0.009757 |
| 0.25 | 0.02985 | 0.05426 | 0.000493 | 0.002416 |
| 0.125 | 0.01123 | 0.02417 | 0.000103 | 0.000503 |

Refinement reduces both mean and maximum spectral errors. On the finest grid, all five R/T points meet the preregistered 0.03 absolute-error threshold. The coarse grid does not.

## Damping diagnostic
The integrated Lorentz damping term was calculated from the positive quadratic loss density proportional to γ(Ṗ²)/(Δεω₀²). It was positive at all resolutions:
- Δx=0.5: 36.0681
- Δx=0.25: 39.5022
- Δx=0.125: 40.3560

The finest two values differ by about 2.1%. This is a material-loss diagnostic, not a complete global energy balance.

## Unresolved controls and limitations
1. The lossless γ=0 control was attempted but produced an invalid/unstable response near the driven resonance. It is not counted as passed and its output is excluded from the accepted spectral table.
2. A discrete global energy residual has not been established. Source work, outgoing boundary flux, field energy, oscillator stored energy and damping loss have not yet been combined in a verified staggered-time balance.
3. Mur boundaries remain approximate; PML comparison is outstanding.
4. The material parameters are illustrative, not measured parameters for a named real dielectric.

## Decision
**PARTIAL SUPPORT.** The damped Lorentz ADE-FDTD response converges toward the transfer-matrix reference as the grid is refined, and the finest grid meets the preregistered spectral error threshold. The complete preregistered validation is not passed because the lossless control and independent global energy accounting remain unresolved.

## Next work
Fix and isolate the lossless ADE stability/control case, derive a discrete energy identity for the exact Yee/ADE staggering, then test source work, boundary flux, field storage, polarization storage and damping loss together. Do not claim energy conservation from A=1−R−T alone.
