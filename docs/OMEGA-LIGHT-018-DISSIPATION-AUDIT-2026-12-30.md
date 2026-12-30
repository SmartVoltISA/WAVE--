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
- The modified magnetic energy uses the heterogeneous operator weighting at the electric nodes; it is not replaced by a homogeneous scalar-ε expression.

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
| 0.15708 | 0.100 | -1.39e-16 | 41.4353% |
| 0.15708 | 0.050 | -2.63e-15 | 41.4355% |
| 0.15708 | 0.025 | -6.38e-15 | 41.4355% |

For Δt=0.05, region 1 dissipates 0.000744526 and region 2 dissipates 0.000551338 in the model's normalized energy units. The total is 0.001295864, or about 41.4355% of the initial modified energy.

Quadrature convergence was checked at orders 8, 12, 24 and 48 for Δt=0.05. The regional losses agreed to the displayed precision.

## Interpretation

- The lossless control conserves the modified discrete energy to roundoff.
- With damping, the decrease in stored modified energy is accounted for by independently integrated Lorentz dissipation.
- The result is stable under the tested time-step refinement.
- This is a meaningful mechanism-level result: physical damping is separated from unexplained numerical energy loss for this discrete model.

## Limits

- Periodic 1-D model, two interfaces, no source and no open boundary.
- No pulse reflection/transmission measurement.
- No comparison with production Yee-ADE, RK4 or commercial solvers in this experiment.
- The damping integral is numerical quadrature, albeit independently converged at the tested orders.
- No claim about arbitrary materials, multiple poles, nonlinear response or 2-D/3-D geometries.

## Reproduction

Run:
python experiments/omega_light_018_dissipation_audit.py
