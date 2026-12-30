# Ω-LIGHT-018 — heterogeneous Lorentz dissipation audit

**Date:** 2026-12-30  
**Status:** PASS limited to the tested periodic 1-D split energy/dissipation identity.

## Question

Can the Ω local Maxwell-shear + exact local Lorentz flow distinguish reversible field/material energy from irreversible Lorentz damping in a heterogeneous medium?

## Model

- Periodic 1-D grid, N=64, Δx=1, final time T=20.
- Two equal material regions: (ε∞, Δε)=(1.5, 2.5) and (2.0, 1.2).
- Lorentz resonance f0=0.12.
- Damping γ=0 and γ=2π·0.025.
- Time steps Δt=0.1, 0.05, 0.025.
- Symmetric local Maxwell shear split and exact local 3×3 Lorentz matrix exponential.
- Damping work integrated along each exact local material subflow with 24-point Gauss–Legendre quadrature.
- A zero-field control was also run.
- The modified magnetic energy uses the heterogeneous operator weighting at the electric nodes.

## Energy identity

For the tested discrete split:
U_final + W_Lorentz = U_initial,
where W_Lorentz is the time integral of γ V²/(Δε ω0²), summed over material nodes and multiplied by Δx.

## Results

| γ | Δt | Relative global residual | Dissipated initial energy |
|---:|---:|---:|---:|
| 0 | 0.100 | 2.63e-15 | 0% |
| 0 | 0.050 | -4.16e-15 | 0% |
| 0 | 0.025 | -6.10e-15 | 0% |
| 0.15708 | 0.100 | 0 | 41.4353% |
| 0.15708 | 0.050 | -2.36e-15 | 41.4355% |
| 0.15708 | 0.025 | -6.66e-15 | 41.4355% |
| zero field | 0.050 | 0 | 0% |

For Δt=0.05, region 1 dissipates 0.000744526 and region 2 dissipates 0.000551338 in normalized energy units. Total dissipation is 0.001295864, or 41.4355% of initial modified energy.

Quadrature convergence was checked at orders 8, 12, 24 and 48 for Δt=0.05. Regional losses agreed to the displayed precision.

## Interpretation

- The lossless control conserves modified discrete energy to roundoff.
- With damping, the decrease in stored modified energy is accounted for by independently integrated Lorentz dissipation.
- The result is stable under tested time-step refinement.
- This separates modeled physical damping from unexplained numerical energy loss for this discrete model.

## Limits

- Periodic 1-D model, two interfaces, no source and no open boundary.
- No pulse reflection/transmission measurement.
- No comparison with production Yee-ADE, RK4 or commercial solvers in this experiment.
- Damping integral is numerical quadrature, independently converged at tested orders.
- No claim about arbitrary materials, multiple poles, nonlinear response or 2-D/3-D geometries.

## Reproduction

Run:
python experiments/omega_light_018_dissipation_audit.py
