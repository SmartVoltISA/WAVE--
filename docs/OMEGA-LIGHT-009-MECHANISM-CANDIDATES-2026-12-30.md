# Ω-LIGHT-009 — candidate mechanisms for material coupling and absorption

**Date:** 2026-12-30  
**Status:** EXPLORATORY CANDIDATE; CN ABSORBER IMPROVES THE RESIDUAL BUT DOES NOT CLOSE IT

## Why this experiment exists

Ω-LIGHT-008C-E isolated two distinct balance defects:

1. The explicit centered Lorentz ADE recurrence is driven by E^n, while the Maxwell field update exchanges polarization work at an electric midpoint. The resulting defect is algebraic and matches the measured material-only residual.
2. The split sponge damps both adjacent magnetic time levels. Reusing those damped values breaks the temporal relation used by the candidate leapfrog energy.

The purpose here is to identify a better absorber mechanism without hiding its remaining energy defect. Material coupling is compared against the already verified energy-compatible Ω-LIGHT-006 implicit-midpoint reference.

## Mechanism A — energy-compatible Lorentz coupling

Ω-LIGHT-006 provides a concrete mechanism, not merely a numerical patch: advance the coupled Maxwell–Lorentz state with implicit midpoint. The field and material variables use the same temporal midpoint, so their exchange terms cancel in the discrete energy identity. The stored energy is a positive quadratic form and the only remaining change is the explicitly accounted Lorentz damping term.

Ω-LIGHT-006 previously closed this identity to approximately 1e-14 relative scale in its six tested periodic homogeneous cases. Ω-LIGHT-007D independently provides a second energy-compatible reference through symmetric exact Maxwell/Lorentz splitting, also for periodic homogeneous cases.

**Limitation:** neither reference is the conventional explicit leapfrog Yee/ADE recurrence used in Ω-LIGHT-004. This identifies a reliable reference mechanism, but does not yet produce a drop-in explicit ADE replacement. Next we must derive a staggered explicit coupling whose polarization work has exactly the same temporal pairing as the Maxwell update, or retain the midpoint solver as the trusted reference.

## Mechanism B — Crank–Nicolson conductivity absorber

The old sponge applies an ad hoc split damping factor to E and to both adjacent H time levels. The candidate tested here instead puts conductivity directly into each staggered Maxwell update using a centered (Crank–Nicolson) damping factor:

- E update: (1 + σE Δt/2) E^(n+1) = (1 − σE Δt/2) E^n + Δt curl(H^(n+1/2)).
- H update: (1 + σH Δt/2) H^(n+3/2) = (1 − σH Δt/2) H^(n+1/2) − Δt curl(E^(n+1)).

The measured conductivity loss uses midpoint field values:
Δt Δx Σ[σE (E_mid)^2 + σH (H_mid)^2].

This is a better-aligned dissipative mechanism than multiplying both old and new magnetic levels by the same sponge factor. However, the candidate staggered energy plus this midpoint loss still has a nonzero residual. It is therefore a candidate improvement, not a proven exact energy identity.

## Results

Open 1-D vacuum Yee grid, N=2000, dx=1, initial Gaussian pulse, cubic conductivity profile in 400-cell layers at both ends, σmax=0.12, total time 1450. Only dt was refined.

| dt | Relative global residual | Absolute residual |
|---:|---:|---:|
| 0.5 | 2.00748e-4 | 6.28874e-7 |
| 0.25 | 1.00599e-4 | 3.15144e-7 |
| 0.125 | 5.03280e-5 | 1.57660e-7 |
| 0.0625 | 2.51675e-5 | 7.88413e-8 |

At dt=0.25, the relative residual is 0.01006%, versus 0.09545% for the earlier split-sponge isolated test: about 9.5 times smaller under these tested conditions. Halving dt approximately halves the accumulated residual. This is evidence of convergence, but not closure; the residual remains systematic.

## Interpretation and decision

- **Lorentz coupling:** implicit midpoint is the current energy-compatible reference mechanism. Keep it as the oracle while developing any explicit/staggered replacement.
- **Absorber:** centered conductivity damping is a promising replacement for the old split sponge. It materially reduces the measured balance residual, but does not eliminate it.
- Do not label either the new absorber or the combined open-domain scheme PASS.
- The current residual should be decomposed further into exact discrete boundary flux, conductivity work, and time-staggering terms. In particular, derive the exact one-step identity for the CN conductivity update instead of assuming the continuum midpoint loss is its exact discrete sink.

## Reproducibility

Runner: `experiments/omega_light_009_mechanism_candidates.py`  
Results: `experiments/omega_light_009_cn_sponge_candidates.csv`

This was an exploratory candidate comparison, not a preregistered Ω-Stand confirmation. A preregistered follow-up must define the exact discrete energy, boundary-flux term, conductivity-loss term, grid/time refinement criteria, and negative controls before any PASS decision.
