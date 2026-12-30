# Ω-LIGHT-009 — candidate mechanisms for material coupling and absorption

**Date:** 2026-12-30  
**Status:** EXACT VACUUM CN-ABSORBER IDENTITY VERIFIED IN FOUR TESTED TIME STEPS; LORENTZ COUPLING REFERENCE RETAINED

## Why this experiment exists

Ω-LIGHT-008C-E isolated two defects:

1. Explicit centered Lorentz ADE is driven by E^n, while the Maxwell field update exchanges polarization work at an electric midpoint.
2. The split sponge damps both adjacent magnetic time levels and breaks the leapfrog history relation used by the candidate energy.

This stage identifies mechanisms rather than hiding the residual with a fitted correction.

## Mechanism A — energy-compatible Lorentz coupling

Ω-LIGHT-006 provides a concrete reference: advance the coupled Maxwell–Lorentz state with implicit midpoint. Field and material variables use the same temporal midpoint, so their exchange terms cancel in the discrete energy identity. The positive quadratic stored energy changes only by the explicitly accounted Lorentz damping term.

Ω-LIGHT-006 previously closed this identity to approximately 1e-14 relative scale in six tested periodic homogeneous cases. Ω-LIGHT-007D independently provides an energy-compatible symmetric exact split reference in tested periodic homogeneous cases.

**Limitation:** neither is the conventional explicit leapfrog Yee/ADE recurrence from Ω-LIGHT-004. We have a trusted reference mechanism, but not yet a drop-in explicit ADE replacement. The next material task is to derive a staggered explicit coupling with exactly matching polarization-work pairing, then compare it against Ω-LIGHT-006.

## Mechanism B — Crank–Nicolson conductivity absorber

The candidate absorber places conductivity directly into the staggered Maxwell updates:

- Electric update: (1 + σE Δt/2) E^(n+1) = (1 − σE Δt/2) E^n + Δt curl(H^(n+1/2)).
- Magnetic update: (1 + σH Δt/2) H^(n+3/2) = (1 − σH Δt/2) H^(n+1/2) − Δt curl(E^(n+1)).

The crucial result is that the magnetic dissipation term must be derived from the actual three-level staggered energy. For

U^n = 1/2 Δx [||E^n||² + <H^(n+1/2), H^(n−1/2)>],

the exact one-step conductivity loss is

L^n = Δt Δx Σ σE [(E^(n+1)+E^n)/2]²
      + (Δt Δx/4) Σ σH H^(n+1/2)
        [H^(n+3/2) + 2H^(n+1/2) + H^(n−1/2)].

The second term is not the usual continuum-looking σH times the square of the adjacent-half-step average. It comes from multiplying the two consecutive magnetic update equations by the shared middle magnetic state and adding them. This is the time-staggered accounting required by the chosen energy.

A second required detail is initialization. H^(−1/2) must be consistent with E^0 and H^(+1/2) under the first damped magnetic update:

H^(−1/2) = [(1+σH Δt/2)H^(+1/2) + Δt curl(E^0)] / (1−σH Δt/2),

with curl sign following the implemented 1-D convention. Setting H^(−1/2)=H^(+1/2) creates a one-step startup defect.

## Results

Open 1-D vacuum Yee grid, N=2000, dx=1, initial Gaussian pulse, cubic conductivity profile in 400-cell layers at both ends, σmax=0.12, total time 1450. Four time steps were tested.

| dt | Relative global residual | Maximum one-step residual |
|---:|---:|---:|
| 0.5 | +3.32e-15 | 1.23e-18 |
| 0.25 | +6.92e-16 | 1.30e-18 |
| 0.125 | +7.20e-15 | 1.47e-18 |
| 0.0625 | +3.74e-15 | 1.40e-18 |

The global balance closes at floating-point precision in all four tested cases. This replaces the earlier candidate result in which the continuum-style magnetic midpoint loss and inconsistent initial magnetic history left a residual of about 0.01% at dt=0.25.

## Interpretation and decision

- **CN conductivity absorber:** the exact staggered energy identity is now derived and numerically verified for the tested 1-D open vacuum configuration, with fixed-E outer boundaries and the specified conductivity profile.
- **Old split sponge:** remains rejected for this energy accounting; its simultaneous damping of adjacent H history levels is not the same update.
- **Lorentz coupling:** implicit midpoint remains the energy-compatible material reference. The absorber result has not yet been combined with Lorentz ADE.
- The magnetic loss expression is an exact algebraic balance term for this scheme. Its positivity should be checked for the full parameter/state domain before making a broad passivity claim.
- This exploratory run is not a preregistered Ω-Stand confirmation. Do not call the combined dispersive open-domain solver PASS yet.

## Next experiment

Preregister a combined Maxwell–Lorentz plus CN-conductivity test. Required controls: vacuum with absorber, periodic Lorentz material without absorber, heterogeneous Lorentz material with absorber, zero-conductivity control, and a source-work control. The preregistration must fix the exact energy, exact magnetic history term, Lorentz damping term, boundary flux, tolerances, and refinement criteria before execution.

## Reproducibility

Runner: `experiments/omega_light_009_mechanism_candidates.py`  
Results: `experiments/omega_light_009_cn_sponge_candidates.csv`
