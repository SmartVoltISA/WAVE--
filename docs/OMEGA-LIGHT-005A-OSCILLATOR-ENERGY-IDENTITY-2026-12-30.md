# Ω-LIGHT-005A — discrete Lorentz oscillator energy identity

**Date:** 2026-12-30  
**Status:** PASS — MATERIAL OSCILLATOR SUBSYSTEM ONLY

## Scope
This is an isolated numerical test of the centered Lorentz ADE recurrence. It does not yet include the spatial Yee Maxwell field, source work in the complete domain, or boundary Poynting flux. It is therefore not a global electromagnetic energy-balance pass.

## Discrete recurrence
(P[n+1] − 2P[n] + P[n−1])/dt²
+ γ(P[n+1] − P[n−1])/(2dt)
+ ω₀² P[n] = Δε ω₀² E[n].

Define the staggered oscillator storage:
U[n+1/2] = (P[n+1]−P[n])²/(2 dt² Δε ω₀²) + P[n+1]P[n]/(2Δε).

Define Pdot[n] = (P[n+1]−P[n−1])/(2dt). Multiplying the recurrence by Pdot[n]dt/(Δεω₀²) gives the exact discrete identity:
U[n+1/2] − U[n−1/2]
= E[n] Pdot[n] dt − γ Pdot[n]² dt/(Δεω₀²).

Thus the centered ADE update has an exact stepwise exchange identity with this staggered storage definition. The cross-term P[n+1]P[n] is essential; replacing it with a naive same-time P²/2Δε expression does not give this exact identity.

## Numerical test
DT=0.03125, ω₀=2π·0.12, Δε=2.5, 20,000 steps, Gaussian-modulated 0.10-frequency drive. Two cases: γ=0 and γ=2π·0.025.

| γ | Final oscillator storage | Damping loss | Field-to-oscillator work | Relative balance residual |
|---:|---:|---:|---:|---:|
| 0 | 7.185104807330 | 0 | 7.185104807333 | 4.56e−13 |
| 0.1570796 | 2.55e−36 | 36.014131137726 | 36.014131137726 | 9.08e−15 |

Maximum absolute per-step residuals:
- γ=0: 3.24e−13
- γ=0.1570796: 1.85e−13

## Interpretation
The oscillator subsystem identity is numerically satisfied to floating-point precision in both lossless and damped cases. For γ=0, oscillator energy remains stored after the pulse. For γ>0, the oscillator energy is dissipated and the final stored energy approaches zero.

## Limits
This does not yet prove global Maxwell-plus-material energy conservation. The next step must couple the staggered oscillator identity to the discrete Yee field identity and include source injection and boundary flux. The spatial coupling must use consistent E/P time levels and a compatible discrete Poynting flux.
