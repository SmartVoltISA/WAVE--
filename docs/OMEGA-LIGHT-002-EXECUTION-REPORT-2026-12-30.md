# Ω-LIGHT-002 — execution report: Fresnel and finite-slab validation

**Date:** 2026-12-30  
**Status:** PASS WITHIN TESTED 1-D LOSSLESS CONFIGURATIONS  
**Preregistration:** docs/OMEGA-LIGHT-002-PREREGISTRATION-2026-12-30.md

## Question and scope

The preregistered test asked whether a 1-D Yee-style FDTD solver reproduces the normal-incidence Fresnel coefficients for a single dielectric interface and the transfer-matrix result for a finite, lossless dielectric slab. This validates only the tested numerical configurations. It is not evidence for a new physical law or a general Ω theory.

## Solver and measurement

- 1-D transverse fields, normalized c = ε0 = μ0 = 1.
- Yee staggering: E on integer spatial nodes; H on half-integer nodes.
- First-order Mur absorbing boundaries.
- εr = 4, μr = 1 in the dielectric; vacuum elsewhere.
- Spatial steps Δx = 1, 0.5, 0.25; Courant numbers S = cΔt/Δx = 0.5, 0.25.
- Time-centred and spatially interpolated H at E probes.
- Directional waves separated using local impedance Z = sqrt(μ/ε); integrated directional Poynting flux, not E² alone.
- Vacuum reference and a larger-domain control were included.

## Analytic references

For the single vacuum-to-dielectric interface, n = 2:
R = 1/9 = 0.111111; T = 8/9 = 0.888889.

For the finite slab, thickness d = 7.5 normalized length units and carrier f0 = 0.05:
the monochromatic transfer-matrix reference is R = 0.36, T = 0.64. The pulse is narrowband but not monochromatic, so a small difference from the carrier-frequency reference is expected.

## Results

| Case | S | Δx | R measured | T measured | R+T |
|---|---:|---:|---:|---:|---:|
| Interface | 0.50 | 1.00 | 0.126245 | 0.877599 | 1.003844 |
| Interface | 0.50 | 0.50 | 0.114650 | 0.886126 | 1.000777 |
| Interface | 0.50 | 0.25 | 0.111990 | 0.888202 | 1.000192 |
| Interface | 0.25 | 1.00 | 0.123859 | 0.877537 | 1.001396 |
| Interface | 0.25 | 0.50 | 0.114080 | 0.886123 | 1.000203 |
| Interface | 0.25 | 0.25 | 0.111845 | 0.888202 | 1.000046 |
| Slab | 0.50 | 1.00 | 0.367480 | 0.648203 | 1.015683 |
| Slab | 0.50 | 0.50 | 0.365238 | 0.633552 | 0.998790 |
| Slab | 0.50 | 0.25 | 0.360614 | 0.638889 | 0.999503 |
| Slab | 0.25 | 1.00 | 0.357598 | 0.648944 | 1.006542 |
| Slab | 0.25 | 0.50 | 0.365256 | 0.633558 | 0.998814 |
| Slab | 0.25 | 0.25 | 0.360687 | 0.638889 | 0.999576 |

## Controls and acceptance

- Vacuum reflected-flux control at Δx = 0.25: 0.000194 (S=0.5) and 0.000049 (S=0.25), both below the preregistered 0.01 limit.
- At the finest grid, interface errors are |ΔR| = 0.000879 and |ΔT| = 0.000687, below 0.02.
- At the finest grid, slab errors against the carrier-frequency transfer-matrix reference are |ΔR| = 0.000614 (S=0.5) and 0.000687 (S=0.25); |ΔT| = 0.001111 in both cases.
- Finest-grid lossless closure errors are 0.000192 (interface, S=0.5), 0.000046 (interface, S=0.25), 0.000497 (slab, S=0.5), and 0.000424 (slab, S=0.25), all below 0.02.
- Larger-domain control at Δx=0.25, S=0.5: translating the source, probes and material 500 units and increasing the domain from 3000 to 4000 produced no change in reported R, T or closure at printed precision.

## Interpretation

The solver reproduces the Fresnel and finite-slab reference values within the preregistered finest-grid tolerances. Energy closure is close to unity. Coarse-grid slab values are not strictly monotone under every refinement/Courant comparison; this is reported rather than hidden. The finest-grid results are accurate and stable across the two tested Courant numbers.

**Decision: SUPPORTED WITHIN MODEL for the tested 1-D, normal-incidence, lossless configurations.**

## Limitations and next tests

1. The finite-slab comparison uses the monochromatic carrier-frequency transfer-matrix value; a full pulse-spectrum weighted analytic comparison would be stronger.
2. Only first-order Mur boundaries were used; a PML comparison is still desirable.
3. No dispersive or lossy material model was tested.
4. No oblique incidence, 2-D/3-D geometry, anisotropy or nonlinear medium was tested.
5. The raw probe traces are archived separately from this report; the summary and solver source are in the repository.

The result validates this numerical implementation in a narrow test domain. It does not prove a universal Ω mechanism.
