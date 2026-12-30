# Ω-LIGHT-010 — preregistration: coupled Maxwell–Lorentz conductivity absorber

**Date:** 2026-12-30  
**Status:** PREREGISTERED; NOT YET EXECUTED  
**Parent evidence:** Ω-LIGHT-006, Ω-LIGHT-008C-E, Ω-LIGHT-009

## 1. Question

Can a single time-discrete Maxwell–Lorentz system include both Lorentz material damping and a spatial conductivity absorber while preserving an exact, independently auditable discrete energy balance?

This experiment is intended to combine the two mechanisms separately identified in Ω-LIGHT-009. It is not intended to claim that the conventional explicit Ω-LIGHT-004 ADE recurrence has been repaired.

## 2. Primary hypothesis

**H1:** A coupled implicit-midpoint Maxwell–Lorentz update with electric and magnetic conductivity terms will satisfy the discrete energy identity

ΔU + L_Lorentz + L_σ = boundary work/flux

to solver tolerance, where

U = 1/2 ∫ [ε∞ E² + H² + P²/Δε + V²/(Δε ω₀²)] dx,

L_Lorentz = Δt ∫ γ V_mid²/(Δε ω₀²) dx,

L_σ = Δt ∫ [σE E_mid² + σH H_mid²] dx.

The exact spatially discrete form and boundary term must be derived from the implemented incidence/curl operators before the first run. The equation above is the continuum-form target, not a substitute for the discrete derivation.

## 3. Null hypothesis

**H0:** The proposed coupled update does not close the independently computed energy balance to the preregistered numerical tolerance, or its apparent closure depends on a compensating/unaccounted boundary or damping term.

## 4. Numerical design

- 1-D staggered electric/magnetic grid.
- Maxwell–Lorentz state variables E, H, P, V.
- Implicit midpoint time integration for the coupled state.
- Spatially heterogeneous Lorentz material in the central region.
- Conductivity absorber layers near both outer boundaries.
- Fixed material parameters: ε∞=1.5, Δε=2.5, f₀=0.12 in the material; γ values 0 and 2π·0.025.
- Conductivity profile: cubic ramp, σmax=0.12; layer thicknesses tested at 80 and 160 cells.
- Pulse initial condition; no external source after initialization.
- Grid sizes: N=128, 256, 512.
- Time steps: choose stable values and repeat with dt, dt/2. At least two refinements must be run.
- All parameter values, matrix operators, boundary conditions and initialization must be frozen in the runner before execution.

## 5. Required controls

1. **Vacuum/no absorber:** no material, σE=σH=0. Confirms conservative Maxwell spatial operator.
2. **Vacuum/absorber:** material off, conductivity on. Isolates absorber dissipation.
3. **Lorentz/no absorber:** material on, conductivity off. Isolates Lorentz damping.
4. **Lorentz + absorber:** combined target.
5. **Zero-damping control:** γ=0 and σE=σH=0. Confirms no artificial dissipation.
6. **Zero-field negative control:** all initial fields and polarization states zero. Must remain zero to solver tolerance.

At least one independent implementation or matrix-level identity check must verify the energy quadratic form and damping operators.

## 6. Metrics

For each run record:

- initial and final stored energy;
- cumulative Lorentz damping;
- cumulative electric and magnetic conductivity loss;
- integrated boundary flux/work;
- absolute and relative global energy residual;
- maximum absolute one-step residual;
- minimum eigenvalue of the discrete energy matrix (positive-definiteness check);
- solver residual and condition diagnostics;
- pulse amplitude reaching the outer boundary and reflected-energy diagnostic.

Do not infer physical reflection coefficients from a strongly attenuated probe without a separately justified de-embedding method.

## 7. Acceptance criteria

- Derived one-step identity must match the measured one-step residual within 1e-11 relative scale or a documented floating-point/linear-solver bound.
- Global relative energy residual must be ≤1e-10 for every tested configuration, or be explained by a separately measured boundary flux with the same tolerance.
- The discrete energy matrix must be positive definite for every tested configuration.
- Damping losses must be nonnegative in every tested run.
- Zero-field control must remain at solver tolerance.
- Refinement must not reveal a systematic unexplained residual.

A failed criterion means FAIL or PARTIAL; no threshold adjustment after seeing results.

## 8. Decision rule

- **PASS:** all required controls and acceptance criteria pass.
- **PARTIAL:** some mechanisms pass but one or more controls/criteria remain unresolved.
- **FAIL:** the derived identity is contradicted, energy positivity fails, or unexplained residual exceeds tolerance.
- **NOT RUN:** before execution.

No result may be described as a pass until the runner is executed and the raw CSV and report are committed and read back.

## 9. Scope limits

Even a PASS establishes only the tested 1-D discretization and parameter domain. It does not validate 2-D/3-D propagation, a full CPML, broadband interface coefficients, arbitrary dispersive materials, or the conventional explicit leapfrog ADE implementation.

## 10. Freeze rule

This preregistration must be committed before the Ω-LIGHT-010 runner is executed. Any subsequent changes to equations, parameters, metrics or tolerances require a versioned deviation note and a new preregistration.
