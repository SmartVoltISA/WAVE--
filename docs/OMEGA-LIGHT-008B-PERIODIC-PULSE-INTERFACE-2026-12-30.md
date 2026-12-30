# Ω-LIGHT-008B — periodic pulse/interface diagnostic

**Date:** 2026-12-30  
**Status:** PARTIAL — ENERGY BALANCE VERIFIED; LOSSLESS PROBE FLUX CLOSES; DAMPED INTERFACE R/T NOT VALIDATED

## Model and method
A source-free, initially right-going narrowband pulse is initialized in the left Lorentz medium. A periodic 1-D staggered grid contains material A (ε∞=1.5, Δε=2.5) for x<96 and material B (ε∞=2.0, Δε=1.2) for x≥96. Since the domain is periodic there is a second interface at the wrap boundary; the run is limited to a window before a return from that remote interface contaminates the probes.

N=256, Δx=1, Δt=0.125, T=350, carrier f=0.07, Lorentz resonance f0=0.12. The Maxwell subflow is advanced with a dense matrix exponential; each local material subflow uses a 3×3 matrix exponential. The material energy decrement during each exact local substep is accumulated as damping loss.

## Results
Both damping configurations close the global energy balance to floating-point precision:
- γ=0: relative residual −2.6654×10⁻¹³ (CSV value; absolute residual −1.1978×10⁻¹⁵).
- γ=2π·0.025: relative residual approximately −1.3×10⁻¹⁴; approximately 99.9926% of the initial energy has been dissipated by T=350.

For the lossless run, finite-window directional probe-flux diagnostics give R≈0.00929, T≈0.98860 and R+T≈0.99789. The monochromatic Lorentz-interface reference at f=0.07 is R≈0.00660, T≈0.99340. Absolute differences are approximately 0.0027 and 0.0048, within the provisional 0.03 diagnostic tolerance. These are pulse-window estimates, not a fully frequency-resolved scattering validation.

For the damped run, the pulse is strongly attenuated before reaching the probe region. Its probe R/T ratios are therefore **not** valid interface coefficients and are not compared with Fresnel theory. The global energy accounting remains valid.

## Limitations
1. The domain is periodic, with a second interface; it is not an open single-interface geometry.
2. The lossless directional flux split uses carrier-frequency impedance with a centered-H interpolation correction. Full frequency-dependent de-embedding is still needed.
3. The damped case is too strongly absorbing for the current probe placement and finite-window R/T extraction.
4. No source-work term is needed here because the pulse is initialized and no source is applied after t=0.
5. The Maxwell step is a dense global exponential, not a scalable local FDTD/PML implementation.

## Decision
**PARTIAL.** The heterogeneous split reference preserves global energy accounting in both lossless and damped runs. The lossless pulse probe diagnostics are consistent with the interface reference within the provisional tolerance. The damped interface R/T test is not validated. Do not claim a completed open-boundary Fresnel or lossy-scattering pass.

## Next work
Move to a true open-domain solver (PML or a validated outgoing-wave boundary), initialize/drive the incident pulse consistently, and perform frequency-resolved directional-flux extraction with material attenuation accounted between source and probes. Then repeat the damped interface comparison.
