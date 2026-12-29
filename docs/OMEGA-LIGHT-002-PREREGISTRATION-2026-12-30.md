# Ω-LIGHT-002 — Maxwell solver validation against Fresnel and slab transfer matrix

**Date:** 2026-12-30  
**Status:** PREREGISTERED — NOT EXECUTED

## Question
Does the 1-D time-domain solver reproduce analytically predicted reflection and transmission for a dielectric interface and finite dielectric slab, within a predeclared tolerance, and converge under grid refinement?

## Hypothesis
As spatial and temporal resolution are refined, numerically estimated reflected and transmitted energy fractions converge toward analytic Fresnel and transfer-matrix values.

## Cases
1. Vacuum propagation control: εᵣ=1 everywhere; expected reflection zero apart from numerical/boundary error.
2. Single dielectric interface: vacuum to εᵣ=4, μᵣ=1; normal-incidence power reflectance R=1/9 and transmittance T=8/9.
3. Finite lossless slab: εᵣ=4, μᵣ=1, thicknesses 10, 20 and 40 cells; compare with exact transfer-matrix prediction at each frequency.
4. Lossy slab only after lossless cases pass; compare against complex-permittivity transfer-matrix solution.

## Numerical design
- 1-D transverse electromagnetic Yee scheme; normalized c=ε₀=μ₀=1.
- Spatial resolutions Δx=1, 0.5, 0.25.
- Courant numbers S=cΔt/Δx ∈ {0.5, 0.25}, always S≤1.
- At least five carrier periods with a sufficiently narrow Gaussian envelope.
- Keep physical geometry and probe positions fixed while refining the grid.
- Identical source waveform and geometry in vacuum reference and material runs.
- Absorbing boundaries documented; repeat selected cases with a larger domain.
- Estimate power using time-integrated 1-D Poynting flux Sₓ=EᵧH_z, with signs and probe orientation explicitly defined.
- Separate incident and reflected pulses in time; if they overlap, use validated directional decomposition rather than incomparable signal subtraction.

## Analytic references
For a single nonmagnetic interface at normal incidence:
- n₂=√εᵣ
- r=(1−n₂)/(1+n₂)
- R=|r|²
- T=1−R for lossless media

For a finite slab, calculate the transfer-matrix prediction using the same εᵣ, μᵣ, thickness and central frequency. Do not substitute the single-interface formula for the two-interface slab.

## Metrics and acceptance
- Absolute error in R and T.
- Lossless energy closure error |1−R−T|.
- Difference between successive grid refinements.
- Sensitivity to domain size and boundary implementation.
- Runtime and stability.

Targets:
- Vacuum reflected fraction <0.01.
- Single-interface absolute error in R and T ≤0.02 on finest grid.
- Lossless slab energy closure error ≤0.02 on finest grid.
- Refinement should reduce error; non-monotone results must be reported.

## Controls
Vacuum reference, analytic single interface, finite-slab transfer matrix, grid-refinement and domain-size controls. No conductivity in lossless validation cases.

## Decision
- SUPPORTED WITHIN MODEL: all principal lossless cases meet tolerances and converge.
- PARTIAL SUPPORT: some cases pass but boundary, bandwidth or refinement effects remain.
- NOT SUPPORTED: principal cases fail analytic comparison or fail to converge.
- INCONCLUSIVE: unstable or invalid runs prevent comparison.

## Scope
Passing validates a numerical solver for the tested 1-D Maxwell configurations only. It does not validate a new physical theory or broader Ω hypothesis.

## Reproducibility
Commit source, analytic reference calculations, exact command, environment, raw traces, derived flux integrals, aggregate results and test logs. Preserve failed runs and corrections.
