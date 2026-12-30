# Ω-LIGHT-012 — explicit coupling candidates

**Date:** 2026-12-30  
**Status:** STRANG SPLIT ENERGY IDENTITY VERIFIED IN TESTED PERIODIC HOMOGENEOUS MODEL; LOCAL EXPLICIT YEE/ADE NOT YET ACHIEVED

## 1. Question

Can we replace the globally implicit midpoint reference with an explicit-in-the-global-state mechanism while retaining an auditable energy balance and good propagation accuracy?

Three candidates were compared on the same periodic homogeneous 1-D Maxwell–Lorentz system: centered ADE leapfrog, explicit midpoint/predictor-corrector RK2, and symmetric Strang splitting.

## 2. Split mechanism

Write the semidiscrete system as A=A_M+A_L.

Maxwell subflow:
- ε∞ E_dot = GᵀH
- H_dot = −GE
- P_dot=V_dot=0

Local Lorentz subflow:
- ε∞ E_dot = −V
- P_dot = V
- V_dot = Δεω₀²E − ω₀²P − γV
- H_dot=0

The proposed step is

xⁿ⁺¹ = exp(Δt A_M/2) exp(Δt A_L) exp(Δt A_M/2) xⁿ.

The Maxwell subflow is advanced exactly in Fourier space for the periodic homogeneous grid. The local Lorentz subflow is advanced by a 3×3 matrix exponential independently at each spatial node. There is no global implicit solve.

For γ=0, both subflows are Hamiltonian and the symmetric composition is symplectic. For γ>0, the Lorentz subflow is dissipative and its physical loss is independently integrated as

L_L = ∫₀^Δt Δx Σ γ V(t)²/(Δεω₀²) dt,

using 8-point Gauss–Legendre quadrature along the exact local subflow. The energy balance is not defined by subtracting the final energy from the initial energy; the damping integral is computed separately.

## 3. Test design

- N=64, Δx=1, periodic boundary.
- ε∞=1.5, Δε=2.5, f₀=0.12.
- γ=0 and γ=2π·0.025.
- Δt=0.1, 0.05, 0.025.
- Total time 100.
- Same deterministic initial E,H,P,V for all candidates.
- Centered ADE uses the Ω-LIGHT-007C recurrence and candidate staggered energy.
- Predictor-corrector uses explicit RK2 on the full semidiscrete ODE and midpoint quadrature for Lorentz damping.
- Modal state error is measured for Fourier mode m=1 against the exact semidiscrete matrix exponential at T=100.

## 4. Energy results

### Strang split

Maximum relative global balance residual over all six cases: 8.74×10⁻¹³. Maximum one-step residual: 3.04×10⁻¹⁸. The Lorentz damping integral is zero in the lossless cases and accounts for approximately 59.725% of initial energy in the damped cases.

### Comparison

| γ | Δt | Strang residual | RK2 residual | Centered ADE residual |
|---:|---:|---:|---:|---:|
| 0 | 0.10 | 1.19e−13 | +3.394e−2 | −1.236e−2 |
| 0 | 0.05 | 2.50e−13 | +4.136e−3 | −6.792e−3 |
| 0 | 0.025 | 8.74e−13 | +5.153e−4 | −3.500e−3 |
| 0.15708 | 0.10 | 6.83e−14 | −5.628e−5 | −3.230e−4 |
| 0.15708 | 0.05 | 1.93e−13 | −2.783e−4 | −1.606e−4 |
| 0.15708 | 0.025 | 5.78e−13 | −1.025e−4 | −8.008e−5 |

The centered-ADE residual agrees with the independently accumulated algebraic coupling defect to roundoff. The predictor-corrector residual is not a stable energy identity and exhibits cancellation in damped runs.

## 5. Propagation accuracy

For Fourier mode m=1, relative state error against the exact semidiscrete evolution at T=100:

| γ | Δt | RK2 state error | Strang state error |
|---:|---:|---:|---:|
| 0 | 0.10 | 2.397e−1 | 1.376e−4 |
| 0 | 0.05 | 5.951e−2 | 3.441e−5 |
| 0 | 0.025 | 1.486e−2 | 8.601e−6 |
| 0.15708 | 0.10 | 1.479e−4 | 7.239e−5 |
| 0.15708 | 0.05 | 3.770e−5 | 1.809e−5 |
| 0.15708 | 0.025 | 9.459e−6 | 4.523e−6 |

The Strang state error decreases by approximately four when Δt is halved, consistent with second-order convergence. In the lossless case RK2 has substantial phase/state error and artificial energy growth.

## 6. Decision

**Candidate selected for further development: symmetric Maxwell–Lorentz Strang split.**

It gives a separately auditable energy identity and substantially better modal propagation accuracy than explicit RK2 in the tested lossless case. It avoids a global implicit solve.

**Important limitation:** this is not yet a local explicit Yee/ADE method. The Maxwell subflow uses a Fourier/spectral propagator, which is globally coupled through the transform and relies on periodic homogeneous ε∞. The local Lorentz exponential is nodewise. Spatially heterogeneous ε∞, open boundaries, conductivity layers, and dispersive-interface scattering have not yet been tested with this split.

The next step is to replace the spectral Maxwell subflow with a local staggered finite-difference symplectic update, derive its modified discrete energy, and verify whether the local Lorentz split can preserve a compatible balance. Do not label Ω-LIGHT-012 a general explicit Yee/ADE PASS.

## 7. Reproducibility

Runner: `experiments/omega_light_012_explicit_candidates.py`  
Results: `experiments/omega_light_012_explicit_candidates.csv`
