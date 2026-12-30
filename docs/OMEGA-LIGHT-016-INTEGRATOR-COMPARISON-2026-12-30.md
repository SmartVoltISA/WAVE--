# Ω-LIGHT-016 — controlled integrator comparison

**Date:** 2026-12-30  
**Status:** PARTIAL — useful numerical trade-off observed; no production superiority claim.

## Question

Does the Ω symmetric split provide a practical advantage over a conventional high-order time integrator when both solve the same spatially discretized Maxwell–Lorentz equations?

## Fair-comparison design

- Same periodic 1-D homogeneous Lorentz medium, spatial operators, initial state and final time.
- Parameters: domain 128; mode number 4; ε∞=1.5; Δε=2.5; resonance frequency 0.12; γ=0; final time 10.
- Grid spacings: 1, 0.5, 0.25; dt=0.1 dx.
- Ω method: symmetric local Maxwell shear split plus exact local Lorentz matrix exponential.
- Baseline: classical RK4 applied to the same semi-discrete ODE.
- Reference: RK4 with 16 times smaller step.
- Runtime: median of three runs on the same execution environment. These timings are environment-specific.
- Ω energy: the modified discrete energy derived for this split, not the unmodified continuum energy.

This is a controlled integrator comparison, **not** a comparison against a production Yee-ADE code, not an interface/scattering test, and not an open-boundary test.

## Results

| dx | Ω relative error | RK4 relative error | Ω modified-energy drift | Ω/RK4 runtime |
|---:|---:|---:|---:|---:|
| 1.00 | 3.50e-5 | 2.48e-5 | 4.44e-16 | 0.487 |
| 0.50 | 8.75e-6 | 1.55e-6 | -2.07e-15 | 0.655 |
| 0.25 | 2.19e-6 | 9.70e-8 | -2.96e-16 | 0.524 |

## Interpretation

1. The Ω split preserves its derived modified energy to floating-point precision in all three tested cases.
2. Against the fine-step RK4 reference, Ω error decreases by about a factor of four with each grid refinement, consistent with second-order temporal behavior in this test.
3. RK4 is more accurate at the same dt on all three grids (roughly 1.4×, 5.6× and 22.6× lower error, respectively).
4. Ω runtime is about 1.5–2.0 times faster in this small benchmark. The speed result is provisional: small arrays, Python overhead and only three timing repetitions make it unsuitable for general performance claims.
5. No memory advantage was measured.

## Practical conclusion

The tested Ω split offers a real but narrow trade-off: a highly controlled modified-energy invariant and lower runtime than RK4, in exchange for lower accuracy at the same time step. This can be useful in long-running simulations where energy drift is a dominant concern, but it has not yet shown better accuracy or a clear advantage over optimized FDTD/Yee-ADE solvers.

## What remains

- Compare against a correctly staggered Yee-ADE baseline, not only RK4.
- Add heterogeneous interfaces and lossy materials.
- Independently validate reflection/transmission using directional flux.
- Add open-boundary absorber tests.
- Benchmark larger grids, repeated trials, memory, and compiled implementations.
- Test broadband pulses and more than one Lorentz pole.

No universal physical claim is made.
