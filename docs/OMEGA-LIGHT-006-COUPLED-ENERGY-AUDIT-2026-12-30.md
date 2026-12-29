# Ω-LIGHT-006 — discrete energy audit on a staggered Yee grid

**Date:** 2026-12-30  
**Status:** PASS FOR THE IMPLICIT-MIDPOINT STAGGERED REFERENCE SCHEME; NOT YET A PASS FOR THE EXPLICIT LEAPFROG ADE SOLVER.

## Scope and important distinction
This experiment uses Yee spatial staggering: E and Lorentz variables P,V are on electric nodes; H is on interleaved magnetic edges. Time is advanced with the implicit midpoint rule. It is an energy-compatible reference scheme, not the conventional explicit leapfrog Yee/ADE update used in the earlier Ω-LIGHT-004 runner. This distinction is intentional and must remain visible.

Periodic boundaries are used, so net boundary flux is zero. There is no source after initialisation. The test isolates energy exchange and damping in the coupled field-medium system.

## Semi-discrete equations
Let G map electric-node values to magnetic-edge differences:
(GE)_i = (E_{i+1}−E_i)/Δx, with periodic indexing. The adjoint Gᵀ is used in the electric update:
ε∞ Ė = GᵀH − V
Ḣ = −GE
Ṗ = V
V̇ = Δε ω₀²E − ω₀²P − γV.

The midpoint update evaluates every right-hand-side term at the average of the old and new state. This preserves the adjoint cancellation between electric and magnetic field exchange.

## Energy
U = (Δx/2) Σ[ ε∞E² + H² + P²/Δε + V²/(Δεω₀²) ].
The discrete midpoint identity is:
Uⁿ⁺¹ − Uⁿ = −Δt Δx Σ[ γ(Vⁿ⁺¹ᐟ²)²/(Δεω₀²) ].
For γ=0, energy is conserved. For γ>0, the decrease equals cumulative Lorentz damping loss.

## Design
- ε∞=1.5, Δε=2.5, f₀=0.12.
- γ=0 and γ=2π·0.025.
- Periodic Yee spatial grids: N=32,64,128.
- Δx=4,2,1 and Δt=0.2,0.1,0.05 respectively.
- Duration 100 normalized time units.
- Six runs, deterministic initial fields and polarization.
- Sparse linear solve of the implicit midpoint step.

## Results
| N | Δx | γ | Initial U | Final U | Damping loss | Relative residual |
|---:|---:|---:|---:|---:|---:|---:|
| 32 | 4 | 0 | 0.0053748264 | 0.0053748264 | 0 | 2.40e−14 |
| 32 | 4 | 0.15708 | 0.0053748264 | 0.0022901454 | 0.0030846810 | 2.47e−14 |
| 64 | 2 | 0 | 0.0053748264 | 0.0053748264 | 0 | −8.83e−14 |
| 64 | 2 | 0.15708 | 0.0053748264 | 0.0022896783 | 0.0030851482 | 3.49e−14 |
| 128 | 1 | 0 | 0.0053748264 | 0.0053748264 | 0 | −3.18e−14 |
| 128 | 1 | 0.15708 | 0.0053748264 | 0.0022895568 | 0.0030852696 | 9.52e−15 |

Maximum per-step absolute residual across all runs: 2.80e−18. Global relative residual magnitude: at most 8.83e−14.

## Decision
**PASS for the implicit-midpoint staggered reference scheme.** The coupled field + oscillator energy identity closes to floating-point precision in all six cases, with and without damping.

## What this does not establish
- It does not establish exact energy conservation for the conventional explicit leapfrog Yee/ADE scheme in Ω-LIGHT-004.
- It does not test open boundaries, PML/Mur, source injection, a spatially localized slab, or frequency-domain R/T.
- It is a numerical identity check for this discretization, not experimental validation of real material parameters or a new Ω physical law.

## Next step
Derive the modified discrete energy for the actual leapfrog Yee/ADE recurrence, or change that solver to an energy-compatible coupling and re-run the full open-boundary slab tests. Keep both variants and compare them; do not silently replace the original solver.
