# Ω-LIGHT-001 reproducibility and validity audit

**Date:** 2026-12-30  
**Repository:** SmartVoltISA/WAVE--  
**Status:** REPRODUCED NUMERICALLY; PHYSICAL VALIDATION NOT PASSED

## Reproduction

The committed `experiments/omega_light_001.py` was fetched from the repository and its numerical procedure was re-executed. The resulting summary values match the committed `experiments/omega_light_001_summary.csv` to the displayed precision:

| period_steps | incident E² | reflected E² | slab transmitted E² | vacuum transmitted E² | reflected/incident | slab/vacuum transmitted |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 11.9174393 | 3.6245439 | 1.9903870 | 11.9162211 | 0.3041378 | 0.1670317 |
| 24 | 16.1776361 | 2.4764801 | 11.4621635 | 16.1776361 | 0.1530805 | 0.7085191 |
| 40 | 25.6894927 | 3.1723438 | 20.3617899 | 25.6907977 | 0.1234880 | 0.7925713 |

This establishes numerical reproducibility of the current script's outputs, not physical validity of the observables.

## Validity limitations

1. The reported quantities are finite-window probe integrals of E². They are not time-integrated Poynting flux and cannot be identified with physical reflectance/transmittance.
2. The current first-order Mur boundary update must be independently checked against the standard time-level formula and a larger-domain control. The implementation uses stored adjacent-field values in a simplified recurrence; it is not yet validated as an absorbing boundary.
3. The reflection estimate is obtained by subtracting a vacuum trace from a material trace. This needs validation against directional field decomposition in a homogeneous vacuum region.
4. No grid-refinement study or analytic single-interface comparison has yet been passed.
5. A finite dielectric slab must be compared with its two-interface transfer-matrix prediction, not with the single-interface Fresnel coefficient.

## Analytic single-interface reference

For normal incidence from vacuum into a lossless, nonmagnetic dielectric with relative permittivity εr=4:

- n2 = sqrt(εr) = 2
- amplitude reflection coefficient r = (1-n2)/(1+n2) = -1/3
- power reflectance R = |r|² = 1/9 ≈ 0.111111
- power transmittance T = 1-R = 8/9 ≈ 0.888889

These values are the reference for a single interface only. A finite slab requires a transfer-matrix calculation at the specified frequency and thickness.

## Decision

**Ω-LIGHT-001: REPRODUCED, BUT NOT PHYSICALLY VALIDATED.** Retain its output as exploratory E² diagnostics only. Do not cite its ratios as energy reflection or transmission coefficients.

## Required correction before confirmatory Ω-LIGHT-002

- Verify and, if necessary, correct the Mur boundary update against its standard time-level expression.
- Record E and staggered H with explicit spatial/time interpolation.
- Estimate directional incident/reflected waves in vacuum and integrate signed Poynting flux.
- Validate a single interface against Fresnel R and T.
- Validate finite slabs against a transfer-matrix reference.
- Run the preregistered grid and domain refinement cases without tuning acceptance criteria after seeing results.
- Preserve source, raw traces, exact command, environment and failed runs.

No claim of Ω-LIGHT-002 success is made by this audit.
