# Ω-LIGHT-017 — heterogeneous two-material integrator pilot

**Date:** 2026-12-30  
**Status:** PARTIAL / PILOT. The heterogeneous energy-compatible split is numerically stable in the tested lossless periodic cases. No production superiority claim.

## Question

Does the Ω local Maxwell-shear + exact local Lorentz split retain its discrete energy property when ε∞ and Lorentz strength change across a material interface, and how does it compare with RK4 on the same semi-discrete equations?

## Setup

- 1-D periodic domain, length 128.
- Left half: vacuum, ε∞=1, Δε=0.
- Right half: Lorentz dielectric, ε∞=1.5, Δε=2.5.
- Resonance frequency 0.12; damping γ=0.
- Initial localized Gaussian-carrier pulse centered at x=32; carrier 0.06, width 8.
- Final time 8.
- dx ∈ {1, 0.5, 0.25}; dt=0.08 dx.
- Ω: local nearest-neighbour Maxwell shear split plus exact local Lorentz matrix exponential.
- Baseline: classical RK4 applied to exactly the same semi-discrete heterogeneous equations.
- Reference: RK4 with 8× smaller time step.
- Runtime: median of five repetitions in the same Python environment.

This is a periodic two-material pilot. It is not an open-boundary scattering experiment and does not compare against a production Yee-ADE implementation.

## Results

| dx | Ω error vs fine RK4 | RK4 error vs fine RK4 | Ω modified-energy drift | Ω/RK4 runtime |
|---:|---:|---:|---:|---:|
| 1.00 | 5.0e-5 | 8.16e-8 | 1.75e-16 | 1.235 |
| 0.50 | 1.4e-5 | 5.43e-9 | -5.26e-16 | 0.668 |
| 0.25 | 4.0e-6 | 3.45e-10 | 8.77e-16 | 0.662 |

## Interpretation

1. The Ω modified-energy drift remains at floating-point scale in all three heterogeneous cases.
2. Ω error decreases under refinement, but RK4 is substantially more accurate against the fine-step reference at the same dt.
3. Runtime is mixed: Ω is slower on the coarsest grid and about 1.5× faster on the two finer grids in this Python benchmark. Timing is implementation- and environment-dependent.
4. The test shows that the split energy property survives this particular material step in a periodic domain. It does not validate reflection/transmission coefficients, attenuation, absorbing boundaries, or broadband response.

## Practical meaning

The result strengthens the case for Ω as an energy-audited integration strategy for heterogeneous media. It does not yet show that Ω is a better general-purpose electromagnetic solver. Its possible niche is controlled long-duration simulation and detection of numerical energy defects.

## Next required tests

- Add damping and independently account for Lorentz dissipation.
- Measure reflected/transmitted directional Poynting flux and compare with discrete and continuum references.
- Replace periodic boundaries with a validated absorber.
- Compare against a correctly staggered Yee-ADE baseline.
- Benchmark larger domains, memory, compiled implementations, and broader pulse spectra.

No universal physical claim is made.
