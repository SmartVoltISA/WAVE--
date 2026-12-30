# Ω-LIGHT-020 — bounded local split and sponge audit
Date: 2026-12-30
Status: PARTIAL SUPPORT

## Question
Can the local nearest-neighbour Maxwell shear split, exact local Lorentz flow, and a finite graded conductivity sponge be combined on a bounded 1-D domain while retaining a closed discrete energy/dissipation balance? How much boundary return remains?

## Model and method
- 1-D bounded grid: 256 electric nodes and 257 magnetic edge values; PEC electric boundary values are represented by the incidence operator.
- Material: vacuum control, and a Lorentz region at x=100..160 with ε∞=1.5, Δε=2.5, f0=0.12, γ=2π·0.025.
- Initial Gaussian-modulated pulse: carrier f=0.04, width 9, center x=65.
- Local Maxwell step: symmetric nearest-neighbour shear update; local Lorentz variables use the exact 3×3 matrix exponential.
- Sponge: electric-field damping split symmetrically around the Maxwell/Lorentz step; cubic graded conductivity, σmax=0.12, thickness 0, 30, or 50 cells.
- Time steps: 0.1 and 0.05; final time 300.
- Lorentz dissipation is independently integrated with 8-point Gauss-Legendre quadrature. Sponge dissipation is measured as the exact decrease of the discrete modified energy at each damping substep.
- Directional probe-flux diagnostic at x≈180; incident window [90,180], return window [180,300].

## Discrete energy
For h=dt/2 and incidence matrix B, the tested modified energy is
U = 1/2 [ Eᵀ diag(ε∞) E + Hᵀ(I − h²/4 B diag(1/ε∞) Bᵀ)H
          + Σ(P²/Δε + V²/(Δε ω0²)) ].
The energy balance is U_final + W_sponge + W_Lorentz − U_initial = residual.

## Results
- 12 runs: two media configurations × three sponge thicknesses × two time steps.
- Maximum absolute relative global balance residual: 4.52×10⁻¹⁴.
- Vacuum returned/incident directional-flux ratio:
  - hard PEC (0 cells): 0.99815 (99.815%);
  - 30-cell sponge: 0.15181 (15.181%);
  - 50-cell sponge: 0.04446 (4.446%).
- The 0.1 and 0.05 time-step results are nearly unchanged for these diagnostics.
- In Lorentz runs, the material absorbs a substantial part of the pulse. Their returned-flux ratios are therefore not a clean boundary-reflection coefficient and must not be compared directly with the vacuum controls.

## Interpretation
The bounded local split and the chosen energy/dissipation accounting are internally consistent in these 12 tested configurations. The sponge substantially reduces the PEC return, but the vacuum reflection remains too high for a strong absorber claim. A thicker or better-matched profile and frequency/angle (here 1-D) sweeps are still required.

## Limitations
This is a 1-D source-free-after-initialization numerical model with an approximate sponge-terminated PEC boundary. It is not a true radiation boundary, CPML, conventional Yee/ADE leapfrog solver, broadband validation, or a general Maxwell result. The finite-window flux ratio is a diagnostic, not a complete scattering coefficient.

## Next test
Tune the sponge strength/profile and thickness against the vacuum control first; preregister a target reflection threshold before adding the Lorentz interface back into the boundary test.
