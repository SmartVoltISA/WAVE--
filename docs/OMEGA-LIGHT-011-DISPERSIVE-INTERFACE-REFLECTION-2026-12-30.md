# Ω-LIGHT-011 — dispersive interface reflection

**Date:** 2026-12-30  
**Status:** PARTIAL SUPPORT; GRID-CONVERGENT REFLECTION COMPARISON

## Question

Does the conductivity termination allow the implicit-midpoint Maxwell–Lorentz model to reproduce the continuum Fresnel reflection of a vacuum-to-Lorentz interface, without a significant return from the outer termination?

## Method

A frequency-domain harmonic-current solve was used. This is not a time-domain pulse experiment.

- Domain length L=256.
- Vacuum for x<0.35L; Lorentz medium for x≥0.35L, continuing through the right conductivity layer so there is no second material/vacuum interface.
- Cubic conductivity layers at both ends, physical thickness 64, σmax=0.12.
- Source at x≈0.25L; probe at x≈0.30L, in vacuum before the interface.
- Forward/backward phasors are decomposed using E+=(E+H)/2 and E−=(E−H)/2 at the vacuum probe; measured R=|E−/E+|².
- Eight frequencies: 0.03–0.10; γ=0 and γ=2π·0.025.
- Four grids: N=256,512,1024,2048. The same physical geometry is preserved.

The reference is the continuum Lorentz permittivity

ε(ω)=ε∞+Δεω₀²/(ω₀²−ω²−iγω),

and normal-incidence Fresnel reflection R=|(1−n)/(1+n)|² with n=√ε, choosing the passive branch.

A vacuum-only control was run for every grid, frequency and damping setting to measure the residual return from the conductivity termination.

## Results

There are 64 material-interface cases and 64 vacuum controls.

| N | dx | Mean absolute Fresnel error | Maximum absolute error |
|---:|---:|---:|---:|
| 256 | 1.00 | 0.08485 | 0.49816 |
| 512 | 0.50 | 0.01329 | 0.05211 |
| 1024 | 0.25 | 0.00364 | 0.01090 |
| 2048 | 0.125 | 0.00159 | 0.00422 |

At N=2048, the maximum vacuum-control reflection was 0.000467 (0.0467%). For the damped Lorentz material at N=2048, the maximum absolute Fresnel error was 0.00244; for the lossless material it was 0.00422.

The largest coarse-grid error occurs near the high-frequency side of the tested band, where the Lorentz response changes rapidly. Refinement reduces this error substantially. This is why the coarse N=256 results are not used as a pass claim.

## Interpretation

The measured interface reflection converges toward the continuum Fresnel reference as the spatial grid is refined. The vacuum controls show that the residual reflection from the conductivity termination is below 0.05% on the finest grid. The remaining interface discrepancy is therefore dominated by spatial discretization and material/interface representation, not by the far termination.

This supports the combined implicit-midpoint Maxwell–Lorentz plus conductivity model for the tested 1-D frequency-domain interface configurations.

## Limits

- This is a frequency-domain harmonic response, not a broadband pulse-scattering experiment.
- The reference is a continuum half-space Fresnel coefficient; the numerical model uses a finite grid and discrete interface.
- The tested frequencies stop at 0.10, below the exact undamped resonance f₀=0.12.
- No claim is made about resonance itself, arbitrary dispersion, 2-D/3-D, or the original explicit leapfrog Yee/ADE scheme.
- The frequency-domain linear solve is a model comparison; it does not replace an independent time-domain source-work/energy audit.
- Overall Ω-LIGHT-010 remains a PASS only for the discrete energy identity; this reflection branch is PARTIAL SUPPORT.

## Reproducibility

Runner: `experiments/omega_light_011_dispersive_interface_reflection.py`  
Compact summary and finest-grid measurements: `experiments/omega_light_011_dispersive_interface_reflection_summary.csv`  
The runner writes the full 128-row raw sweep when executed.
