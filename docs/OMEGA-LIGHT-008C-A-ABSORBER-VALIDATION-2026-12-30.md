# Ω-LIGHT-008C-A — open-boundary absorber vacuum validation

**Date:** 2026-12-30  
**Status:** PARTIAL PASS — absorber reflection reduced; dispersive interface not yet tested

## Objective

Validate a one-dimensional open-boundary treatment before introducing Lorentz dispersion and an interface. This stage tests the absorber in vacuum only. It does not claim a full PML implementation or a completed Ω-LIGHT-008C scattering result.

## Method

A 1-D staggered Yee vacuum grid was run with a Gaussian-modulated source at x=250 and a directional-flux probe at x=350. Electric and magnetic fields use matched conductivity profiles (σe/ε = σm/μ) with a cubic spatial ramp. The damping is applied symmetrically around the conservative Yee update using exact exponential factors for the damping substeps.

This is a matched-conductivity absorbing layer (often described as a 1-D PML-equivalent construction in the continuum limit), not a convolutional PML (CPML). The finite-grid reflection measured here is the relevant practical diagnostic.

The incident and returning backward-wave probe fluxes were integrated in separated time windows. The diagnostic R is a finite-window pulse ratio, not a frequency-resolved reflection spectrum.

## Results

| Configuration | Thickness | σmax | R diagnostic |
|---|---:|---:|---:|
| Hard-boundary control | 0 | 0 | 0.68875 |
| Absorber | 40 | 0.06 | 0.08939 |
| Absorber | 40 | 0.12 | 0.007981 |
| Absorber | 80 | 0.06 | 0.007884 |
| Absorber | 80 | 0.12 | 0.00006306 |
| Absorber | 120 | 0.06 | 0.000000761 |
| Absorber | 120 | 0.12 | 0.000000000557 |

Two controls were also run for the 80-cell, σmax=0.12 case:
- Domain-size control, N=1000: R diagnostic = 2.079×10⁻⁵.
- Time-step control, dt=0.25 instead of 0.5: R diagnostic = 6.189×10⁻⁵, compared with 6.306×10⁻⁵ at dt=0.5.

The time-step result is close (about 1.9% relative difference). The domain-size result remains small but differs by roughly a factor of three, so finite-window/domain sensitivity is not considered fully resolved.

## Decision

**PASS for the narrow absorber smoke test only:** the matched-conductivity layer strongly suppresses the returning pulse compared with the hard-boundary control. The 80-cell, σmax=0.12 configuration is a useful candidate for the next stage.

**Not validated:** broadband absorption, oblique incidence, dispersive material inside the absorber, frequency-resolved R(f), Lorentz-interface R/T/A, and a complete source-work plus field-energy plus dissipation balance.

No global energy-conservation claim is made here. The next stage must add an independent energy audit and a vacuum-reference spectral de-embedding procedure before interpreting material-interface coefficients.

## Next experiment

Proceed to Ω-LIGHT-008C-B:
1. freeze the candidate absorber configuration and source/probe geometry;
2. verify its reflection across the usable source spectrum, not only at f=0.04;
3. add a homogeneous Lorentz medium without an interface and validate propagation/attenuation against the frequency-domain reference;
4. only then introduce the material interface and compare frequency-resolved R(f), T(f), and A(f) with transfer-matrix predictions;
5. account separately for source work, outgoing flux, absorber loss, and Lorentz material dissipation.
