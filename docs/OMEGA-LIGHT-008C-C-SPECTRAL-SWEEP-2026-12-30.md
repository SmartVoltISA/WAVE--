# Ω-LIGHT-008C-C — frequency sweep of open-domain Lorentz interface

**Date:** 2026-12-30  
**Status:** PARTIAL SUPPORT — 16 SINGLE-FREQUENCY RUNS; LOW/MID-BAND AGREEMENT; HIGH-END WINDOW ERROR GROWS; NO INDEPENDENT GLOBAL ENERGY AUDIT

## Scope

Eight frequencies (0.025–0.060) were tested separately for each of two damping values (γ=0 and γ=0.01). This is a set of narrowband pulse runs, not a single broadband pulse FFT. Each run uses the 1-D staggered Yee/Lorentz-ADE solver and matched-conductivity sponge boundaries from 008C-B.

The comparison is made against an independently evaluated **continuum Lorentz/Fresnel** interface reference, not only the discrete Yee reference. For lossy runs, transmitted probe amplitude is de-embedded using the continuum/discrete complex propagation attenuation model reported by the solver. This correction remains model-dependent.

## Observed trend

Across the sweep:
- R absolute error versus continuum Fresnel remains below 0.0035 in all 16 runs.
- T absolute error is small at low and middle frequencies; the largest reported values occur at the high end: approximately 0.0124 for γ=0 and 0.0136 for γ=0.01 at f=0.060.
- The lossy raw transmitted probe signal falls strongly with frequency because the propagation attenuation between probe and interface increases. De-embedding is essential, but is not an independent test of that attenuation model.
- The diagnostic 1−R−T is not identically zero. It includes finite pulse-window and directional-decomposition errors and must not be interpreted as physical absorption at an ideal interface.

## Numerical acceptance

The provisional coefficient-error tolerance of 0.03 is met for all tested frequencies and both damping settings. This is a limited coefficient-comparison result, not a global energy-balance PASS. The high-frequency end is visibly less accurate and should be treated as a warning region rather than evidence of uniform precision.

## Limitations

1. Frequencies are sampled at eight points; no continuous spectral response is established.
2. Each frequency is a separate narrowband run; no broadband pulse-spectrum reconstruction is performed.
3. The sponge is matched-conductivity damping, not a formally derived CPML.
4. The lossy transmission correction is model-dependent.
5. No independent global balance including source work, outgoing flux, and Lorentz dissipation has been completed.
6. The solver is 1-D, normal incidence, with one planar interface and the specified Lorentz parameters only.

## Decision

**PARTIAL SUPPORT.** The open-domain Yee/ADE implementation tracks the continuum Fresnel reference within the provisional 0.03 coefficient tolerance over the tested frequency/damping grid. Accuracy degrades toward f=0.060. This does not close the full validation program.

## Next step — Ω-LIGHT-008C-D

Freeze the tested configuration and add an independent global energy ledger: injected source work, stored field plus oscillator energy, outgoing flux, sponge-layer removal, and Lorentz damping. Also add a vacuum-reference pulse and a homogeneous-medium propagation control. Keep all unsuccessful runs and compare at least one finer temporal and spatial grid at the high-frequency edge.
