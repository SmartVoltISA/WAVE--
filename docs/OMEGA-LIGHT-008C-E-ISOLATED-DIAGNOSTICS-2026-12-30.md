# Ω-LIGHT-008C-E — isolated energy-mechanism diagnostics

**Date:** 2026-12-30  
**Status:** DIAGNOSTIC DECOMPOSITION; SOURCE CONTROL CLOSES, ADE COUPLING AND SPONGE HISTORY DO NOT

## Purpose

Separate the three candidate contributors to the global energy residual: source injection, Lorentz material coupling, and sponge absorption. Each is tested in isolation so that a small combined residual cannot conceal compensating errors.

## Results

| Isolated test | Relative balance residual | Finding |
|---|---:|---|
| Vacuum + source, periodic | +4.90e-16 | Closes to floating-point precision |
| Lorentz ADE, γ=0, periodic | +1.68954e-3 | Residual equals derived ADE coupling defect |
| Lorentz ADE, γ=0.01, periodic | +2.99413e-3 | Residual equals derived ADE coupling defect |
| Vacuum + sponge, open | −9.54532e-4 | Sponge/history treatment introduces a residual |
| Vacuum, no sponge control | +2.08e-15 | Closes to floating-point precision |

### 1. Source injection

The source-only periodic vacuum control has source work 0.005307143548383085 and final stored energy 0.0053071435483830875. The residual is 2.60e-18 (relative 4.90e-16). The source-work pairing used in this control is therefore internally consistent for this vacuum Yee update.

This does not prove that the source work term used in the heterogeneous Lorentz run is universally correct; it isolates and clears the vacuum source-injection mechanism.

### 2. Lorentz material coupling

For the explicit centered ADE recurrence, the candidate field-plus-oscillator energy residual is 4.53878e-6 in the lossless case and 8.04343e-6 for γ=0.01. In both runs, the accumulated residual agrees with the independently accumulated algebraic coupling defect to approximately 1e-18 maximum per-step identity error.

This is strong evidence that the material-side remainder is the already identified time-level mismatch between the field-polarization work and the ADE drive. It is not floating-point noise and must not be relabeled as physical damping.

### 3. Sponge-only control

With the sponge enabled, the residual is −2.99022e-6 (−0.09545% of initial energy). With the sponge disabled, the same vacuum pulse closes to 6.51e-18 (2.08e-15 relative).

The current sponge multiplies both adjacent magnetic time levels by a spatially varying damping factor. That operation does not preserve the temporal relation assumed by the candidate leapfrog staggered energy. The difference is therefore a discrete sponge/history coupling defect, not evidence of energy creation or an unmodeled material loss.

The measured sponge decrement is computed from the before/after candidate energy at each damping application. The residual appears in subsequent leapfrog evolution after the damped magnetic history is reused. A more energy-compatible absorber or a derived correction is needed before treating this sponge as an independently closed energy sink.

## Decision

- Source-only vacuum injection: **PASS for this isolated control**.
- Explicit Lorentz ADE energy closure: **FAIL for the current candidate energy**, with the defect identified algebraically.
- Current sponge energy closure: **FAIL for the current staggered-energy accounting**.
- Combined Ω-LIGHT-008C-D residual cannot be interpreted as one generic numerical error. At least two independent mechanisms contribute: ADE temporal coupling and sponge magnetic-history damping.

Overall 008C-E status: **PARTIAL / ROOT CAUSES PARTIALLY ISOLATED**.

## Next step

1. Derive and implement an energy-compatible Lorentz coupling (compare against the implicit-midpoint Ω-LIGHT-006 reference).
2. Replace the ad hoc sponge with an absorber whose discrete energy loss is derived for the staggered time levels, or use a validated PML formulation with an explicit auxiliary-state energy account.
3. Re-run the source-only, material-only, sponge-only controls, then repeat the combined open-domain balance.
4. Only after all isolated controls close should a combined energy-balance PASS be considered.
