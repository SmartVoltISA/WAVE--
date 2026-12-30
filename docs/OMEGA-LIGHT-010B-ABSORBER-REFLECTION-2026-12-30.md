# Ω-LIGHT-010B — CN absorber reflection diagnostic

**Date:** 2026-12-30  
**Status:** VACUUM ABSORBER REFLECTION REDUCED; NOT A DISPERSIVE-INTERFACE VALIDATION

## Method

A vacuum-only 1-D implicit-midpoint Maxwell system was used to isolate reflection from the conductivity layer. The electric probe is at x≈0.65L, outside both tested absorber layers. The incident directional flux was integrated over t∈[40,75]; the returning negative flux was integrated over t∈(75,180]. At the probe, H is interpolated to the E node and the signed 1-D flux diagnostic is S=E·H.

Controls:
- hard PEC termination, no conductivity layer;
- cubic conductivity layer, physical thickness 20;
- cubic conductivity layer, physical thickness 40.

N=128,256,512; for each N, Δt=0.25Δx and 0.125Δx. The pulse and time windows were held fixed in physical units.

## Results

The reflection ratio is integrated returning flux divided by incident flux.

| N | Δt | No absorber | Layer 20 | Layer 40 |
|---:|---:|---:|---:|---:|
| 128 | 0.25 | 1.0000 | 0.08996 | 0.008056 |
| 128 | 0.125 | 1.0000 | 0.08996 | 0.008056 |
| 256 | 0.125 | 1.0000 | 0.09053 | 0.008185 |
| 256 | 0.0625 | 1.0000 | 0.09053 | 0.008185 |
| 512 | 0.0625 | 1.0000 | 0.09067 | 0.008219 |
| 512 | 0.03125 | 1.0000 | 0.09067 | 0.008219 |

The hard PEC control returns essentially all incident pulse flux. The 20-unit conductive layer reduces the measured return to about 9.1%; the 40-unit layer reduces it to about 0.82%. The ratios are stable under the tested time-step refinement.

## Interpretation

The conductivity layer is demonstrably better than a hard PEC termination for this vacuum pulse and probe/time-window definition. A thicker layer reduces reflection further. This is a finite-band, finite-window 1-D vacuum diagnostic; it is not a CPML, and it does not quantify reflection from a dispersive Lorentz interface or prove broadband matching.

Combined with Ω-LIGHT-010, the evidence now supports:
- exact discrete energy accounting for the tested implicit-midpoint Maxwell–Lorentz plus conductivity model;
- reduced vacuum pulse reflection from the CN conductivity termination.

Overall scope remains limited to the tested 1-D model. Explicit leapfrog ADE, dispersive-interface reflection, broadband matching, and 2-D/3-D behavior remain open.

## Reproducibility

Runner: `experiments/omega_light_010b_absorber_reflection.py`  
Results: `experiments/omega_light_010b_absorber_reflection.csv`
